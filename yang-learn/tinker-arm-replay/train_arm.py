"""Tinker FREE-tier REBALANCED RULE+REPLAY arm: LoRA continuation of the v98
candidate on the rebalanced data built by
skill-tranche/build_rebalanced.py (see REBALANCED_MANIFEST.json
in this package, EXPERIMENT_PLAN.md and board #298 in
skill-tranche/).

Launched Dec 7, 2026 under Avinash's standing rule (substantial
data + a bench that holds up -> publish on Muse's judgment;
this arm is the prepared next experiment in that flow), on
Codex board #298's design. Design:

  * Seed: the v98 candidate final checkpoint
    (SEED_CHECKPOINT_PATH below), weights only, fresh optimizer,
    via the cookbook's load_checkpoint_path -- the continuation
    mechanism verified in skill-tranche/CONTINUATION_CHECK.md.
    A supervisor resume (TINKER_RESUME_PATH) overrides the seed.
  * Data: train_arm_replay_chat.jsonl -- 2,432 records, 76 steps at batch 32, 1 epoch.
    The completed rule arm's 360 rule records and 120-record
    dialect-teaching block are kept intact in identical slots;
    its non-target filler is replaced by TRAIN-only plain-legacy
    typed_edit replay (the full eligible 656-record pool,
    repeated under token matching; supervised tokens matched
    to the rule arm's 236,556 exactly). See
    REBALANCED_MANIFEST.json for the supply-constraint
    rationale.
  * Model: the FREE Tinker tier only,
    thinkingmachines/Inkling-2-Mini:peft:65536:free
    ($0 train / $0 sample, 64K context, rate-limited). There is
    NO paid fallback anywhere in this script: if the free ID is
    rejected, the run stops. The $10 account balance must not
    be consumed.
  * LoRA rank 32, LR = cookbook get_lr for the free ID
    (5.4e-4), linear schedule, max_length 4096 -- the recipe of
    the v71/v98 runs. Checkpoints every 250 steps (this run has
    76 steps, so only the final checkpoint is expected), async
    saves, 30-day TTL. Prune watcher identical to the candidate
    run's (Avinash, Dec 5, 2026): after every 10 periodics,
    delete older, keep newest 2; final never pruned.
  * Supervision: systemd unit + supervise_arm.sh (flock, resume
    from newest checkpoint, exit permanently on final) and a
    goal-owned 15-minute recovery cron running
    ensure_service.sh.

Prereqs: same venv as tinker-smoke/ (tinker + tinker-cookbook),
credential via run_arm.py (TINKER_CREDENTIAL_CMD surrogate
route).
"""
from __future__ import annotations

import asyncio
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

FREE_MODEL_ID = "thinkingmachines/Inkling-2-Mini:peft:65536:free"
BASE_MODEL_NAME = "thinkingmachines/Inkling-2-Mini"

DATA_FILE = HERE / "train_arm_replay_chat.jsonl"
LOG_PATH = HERE / "tinker-arm-replay-logs"

BATCH_SIZE = 32
NUM_EPOCHS = 1
LORA_RANK = 32
MAX_LENGTH = 4096
SAVE_EVERY = 250
CHECKPOINT_TTL_SECONDS = 30 * 24 * 3600  # 30 days, not the 7d default

# The arm seed: v98 candidate final checkpoint (weights only,
# fresh optimizer via load_checkpoint_path). Both arms use it.
SEED_CHECKPOINT_PATH = ("tinker://29f59deb-6e95-588d-8a6a-e3de7c0d8b58"
                        ":train:0/weights/final")

# Prune policy (Avinash, Dec 5, 2026): after every PRUNE_EVERY
# periodic checkpoints of this run are saved, delete the older
# ones, keeping the newest PRUNE_KEEP. The final checkpoint is
# never pruned. State persists in the logs dir so a resumed
# launch continues the same schedule.
PRUNE_EVERY = 10
PRUNE_KEEP = 2
PRUNE_POLL_SECONDS = 60


def _prune_log(msg: str) -> None:
    line = f"[prune] {msg}"
    print(line, flush=True)
    try:
        with open(LOG_PATH / "prune.log", "a") as f:
            f.write(line + "\n")
    except Exception:
        pass


def _prune_check(client, state: dict) -> None:
    """One prune pass over the run's checkpoints.jsonl."""
    import json as _json

    ckpt_file = LOG_PATH / "checkpoints.jsonl"
    if not ckpt_file.exists():
        return
    entries = []
    for line in ckpt_file.read_text().splitlines():
        line = line.strip()
        if line:
            entries.append(_json.loads(line))
    periodics = [e for e in entries if e.get("name") != "final"]
    if len(periodics) < state["next_prune_at"]:
        return
    victims = periodics[:-PRUNE_KEEP] if PRUNE_KEEP else periodics
    deleted = set(state["deleted"])
    for e in victims:
        for key in ("state_path", "sampler_path"):
            p = e.get(key)
            if not p or p in deleted or p.endswith("/final"):
                continue
            client.delete_checkpoint_from_tinker_path(p).result()
            deleted.add(p)
            _prune_log(f"deleted periodic checkpoint {p} "
                       f"({len(periodics)} saved, keeping newest "
                       f"{PRUNE_KEEP})")
    state["deleted"] = sorted(deleted)
    state["next_prune_at"] += PRUNE_EVERY
    (LOG_PATH / "prune_state.json").write_text(
        _json_dumps(state))


def _json_dumps(obj) -> str:
    import json as _json

    return _json.dumps(obj, indent=2) + "\n"


def _prune_watcher(stop_event) -> None:
    """Background thread: enforce the prune policy during training.

    Never raises -- a prune failure must not kill training; it is
    logged and retried on the next poll.
    """
    import json as _json
    import time as _time

    state_file = LOG_PATH / "prune_state.json"
    state = {"next_prune_at": PRUNE_EVERY, "deleted": []}
    if state_file.exists():
        try:
            state = _json.loads(state_file.read_text())
        except Exception as e:
            _prune_log(f"prune_state.json unreadable ({e}); "
                       f"starting fresh")
    try:
        from tinker import RestClient

        client = RestClient()
    except Exception as e:
        _prune_log(f"RestClient unavailable ({e!r}); pruning "
                   f"disabled for this launch")
        return
    _prune_log(f"watcher up: prune every {PRUNE_EVERY} periodic "
               f"checkpoints, keep newest {PRUNE_KEEP}, "
               f"next prune at {state['next_prune_at']}")
    while not stop_event.is_set():
        try:
            _prune_check(client, state)
        except Exception as e:
            _prune_log(f"prune pass failed ({e!r}); will retry")
        stop_event.wait(PRUNE_POLL_SECONDS)
    try:
        _prune_check(client, state)
    except Exception as e:
        _prune_log(f"final prune pass failed ({e!r})")


def _get_lr(model_name: str) -> float:
    from tinker_cookbook.hyperparam_utils import get_lr
    for name in (model_name, BASE_MODEL_NAME):
        try:
            lr = get_lr(name)
            print(f"learning_rate: get_lr({name!r}) = {lr}")
            return lr
        except Exception as e:
            print(f"get_lr({name!r}) failed: {e}")
    print("learning_rate: falling back to 1e-4")
    return 1e-4


def main() -> int:
    if not os.environ.get("TINKER_API_KEY") and not os.environ.get(
            "TINKER_CREDENTIAL_CMD"):
        print("No Tinker credential route set -- run via "
              "run_candidate.py.", file=sys.stderr)
        return 2
    if not DATA_FILE.exists():
        print(f"{DATA_FILE} missing -- run skill-tranche/build_arms.py "
              f"first", file=sys.stderr)
        return 2

    from tinker_cookbook import model_info
    from tinker_cookbook.renderers import TrainOnWhat
    from tinker_cookbook.supervised import train
    from tinker_cookbook.supervised.data import FromConversationFileBuilder
    from tinker_cookbook.supervised.types import (
        ChatDatasetBuilderCommonConfig,
    )

    try:
        renderer_name = model_info.get_recommended_renderer_name(
            FREE_MODEL_ID)
        tokenizer_model = FREE_MODEL_ID
    except Exception as e:
        print(f"renderer lookup for free ID failed ({e}); "
              f"falling back to {BASE_MODEL_NAME}")
        renderer_name = model_info.get_recommended_renderer_name(
            BASE_MODEL_NAME)
        tokenizer_model = BASE_MODEL_NAME
    print(f"renderer: {renderer_name} (tokenizer model: {tokenizer_model})")

    common_config = ChatDatasetBuilderCommonConfig(
        model_name_for_tokenizer=tokenizer_model,
        renderer_name=renderer_name,
        max_length=MAX_LENGTH,
        batch_size=BATCH_SIZE,
        train_on_what=TrainOnWhat.ALL_ASSISTANT_MESSAGES,
    )
    dataset_builder = FromConversationFileBuilder(
        file_path=str(DATA_FILE),
        common_config=common_config,
        test_size=0,  # cookbook 0.7.2: count, not the old test_fraction
    )

    resume_path = os.environ.get("TINKER_RESUME_PATH") or None
    if resume_path:
        print(f"RESUME: load_checkpoint_path = {resume_path}")
    else:
        # Arm design (EXPERIMENT_PLAN.md #286): every fresh launch
        # seeds from the v98 candidate final checkpoint, weights
        # only, fresh optimizer. There is no from-base start.
        resume_path = SEED_CHECKPOINT_PATH
        print(f"SEED: load_checkpoint_path = {resume_path}")

    config = train.Config(
        log_path=str(LOG_PATH),
        model_name=FREE_MODEL_ID,
        recipe_name="netconfig_yanglearn_arm_replay",
        dataset_builder=dataset_builder,
        learning_rate=_get_lr(FREE_MODEL_ID),
        lr_schedule="linear",
        num_epochs=NUM_EPOCHS,
        lora_rank=LORA_RANK,
        save_every=SAVE_EVERY,
        eval_every=0,
        ttl_seconds=CHECKPOINT_TTL_SECONDS,
        async_periodic_saves=True,
        load_checkpoint_path=resume_path,
    )
    print(f"model: {config.model_name}  epochs: {NUM_EPOCHS}  "
          f"batch: {BATCH_SIZE}  lora_rank: {LORA_RANK}  "
          f"save_every: {SAVE_EVERY}")
    print("starting train.main -- free tier is rate-limited, so "
          "throttling pauses are expected, not an error")
    import threading

    LOG_PATH.mkdir(parents=True, exist_ok=True)
    stop_event = threading.Event()
    watcher = threading.Thread(target=_prune_watcher,
                               args=(stop_event,), daemon=True,
                               name="checkpoint-prune-watcher")
    watcher.start()
    try:
        asyncio.run(train.main(config))
    finally:
        stop_event.set()
        watcher.join(timeout=30)
    print("done. Checkpoints + metrics under:", LOG_PATH)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
