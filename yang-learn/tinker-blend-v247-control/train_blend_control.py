#!/usr/bin/env python3
"""Tinker FREE-tier run: v247 blend arm A (control: clean v71 baseline-eligible): LoRA SFT of Inkling 2
Mini on the final corrected blend_control snapshot (195,635 records,
corpus through blend_control -- all 24 interface types at full
IV/SR/TE/RS depth; the last single-level interface list type
with arbitrable ground was completed at blend_control).

Launched Dec 13, 2026 at Avinash's direct word in chat
("Publish the damn model so I can start testing it"). Launch
via run_blend_control.py.

Design (identical to the verified v143 full-corpus run in
../tinker-v143/, only the data differs):
  * Dataset: train_blend_control_chat.jsonl ({"messages": [...]}) via
    FromConversationFileBuilder, loss on assistant messages
    only. Built by build_blend_control_data.py from the frozen corrected
    snapshot (sha256 asserted at build time). NATURAL MIXTURE
    AS-IS: no rebalancing, no added skill-tranche or replay
    data, no exclusions beyond the 7 EXCLUSION_LEDGER records
    already removed upstream -- the Dec 7 replay arm proved
    engineered mixes break the output dialect.
  * Model: the FREE Tinker tier only,
    thinkingmachines/Inkling-2-Mini:peft:65536:free
    ($0 train / $0 sample, 64K context, rate-limited). There is
    NO paid fallback anywhere in this script: if the free ID is
    rejected, the run stops. The $10 account balance must not
    be consumed.
  * LoRA rank 32, batch 32, 1 epoch = 6,113 steps
    (195,635 / 32, floor -- the cookbook's remainder handling,
    the same as the v143 run's 141,884 -> 4,433; the 27-record
    partial batch is dropped by the dataset builder).
  * LR: cookbook get_lr for the free ID (5.4e-4 in the v71 and
    v98 runs), linear schedule.
  * max_length 4096 (v71 measurement: sample p99 rendered ~600
    tokens, max ~1,100; context is 64K).
  * Checkpoints every 250 steps, async saves so saving never
    blocks training, 30-day TTL on periodic checkpoints. Final
    checkpoint is kept indefinitely.
  * Checkpoint prune policy (Avinash, Dec 5, 2026): a
    background watcher prunes THIS run's periodic checkpoints
    during training, keeping the newest 2 (the resume points);
    the final checkpoint is never pruned. CADENCE: carried
    over from the v143 run -- PRUNE_EVERY=1 (the trigger the
    Dec 7, 2026 storage preflight calibrated for a tight
    pool); live periodics peak at 3 pairs. The keep rule
    itself (newest 2, final never pruned) is unchanged. This
    run's own storage preflight is in PREFLIGHT.md.
  * Resume: set TINKER_RESUME_PATH to a checkpoint's state_path
    (tinker://.../weights/step-N) and relaunch;
    load_checkpoint_path picks it up. The dataset order is
    seed-fixed (seed 20261213), so a resumed run sees the same
    data.

Prereqs: same venv as tinker-smoke/ (tinker + tinker-cookbook),
credential via run_blend_control.py (TINKER_CREDENTIAL_CMD surrogate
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

DATA_FILE = HERE / "train_blend_control_chat.jsonl"
LOG_PATH = HERE / "tinker-blend-v247-control-logs"

BATCH_SIZE = 32
NUM_EPOCHS = 1
LORA_RANK = 32
MAX_LENGTH = 4096
SAVE_EVERY = 250
CHECKPOINT_TTL_SECONDS = 30 * 24 * 3600  # 30 days, not the 7d default

# Prune policy (Avinash, Dec 5, 2026): periodic checkpoints of
# this run are pruned down to the newest PRUNE_KEEP during
# training; the final checkpoint is never pruned. PRUNE_EVERY=1
# is this run's pool-headroom adaptation (see header + PREFLIGHT.md).
PRUNE_EVERY = 1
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
              "run_blend_control.py.", file=sys.stderr)
        return 2
    if not DATA_FILE.exists():
        print(f"{DATA_FILE} missing -- run build_blend_control_data.py "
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

    config = train.Config(
        log_path=str(LOG_PATH),
        model_name=FREE_MODEL_ID,
        recipe_name="netconfig_yanglearn_tinker_blend_v247_control",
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
