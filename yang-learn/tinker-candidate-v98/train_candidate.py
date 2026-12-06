#!/usr/bin/env python3
"""Tinker FREE-tier CANDIDATE run (v98 snapshot): LoRA SFT of
Inkling 2 Mini on the cleaned yang-learn candidate snapshot
(118,325 records, corpus through v98).

Launched Dec 5, 2026 at Avinash's word in chat ("Launch it -- drop
the 7 colliding records and re-freeze first"); the 7 colliding
records were already removed from this snapshot per Codex board
#216 (see EXCLUSION_LEDGER.json). Launch via run_candidate.py.

Design (identical to the verified v71 full-corpus run in
../tinker-full/, only the data differs):
  * Dataset: train_candidate_chat.jsonl ({"messages": [...]}) via
    FromConversationFileBuilder, loss on assistant messages only.
    Built by build_candidate_data.py from TRAIN files only, with
    asserted zero prompt overlap vs dev/holdout/bench/NetConfEval
    (SNAPSHOT_MANIFEST.json), then cleaned of the 7 ledger records.
  * Model: the FREE Tinker tier only,
    thinkingmachines/Inkling-2-Mini:peft:65536:free
    ($0 train / $0 sample, 64K context, rate-limited). There is NO
    paid fallback anywhere in this script: if the free ID is
    rejected, the run stops. The $10 account balance must not be
    consumed.
  * LoRA rank 32, batch 32, 1 epoch = ~3,698 steps
    (118,325 / 32; the cookbook prints its exact batch count at
    startup).
  * LR: cookbook get_lr for the free ID (5.4e-4 in the v71 run),
    linear schedule -- the recipe that took the v71 run's train
    NLL 4.009 -> 0.096.
  * max_length 4096 (v71 measurement: sample p99 rendered ~600
    tokens, max ~1,100; context is 64K).
  * Checkpoints every 250 steps, async saves so saving never
    blocks training, 30-day TTL on periodic checkpoints. Final
    checkpoint is kept indefinitely.
  * Resume: set TINKER_RESUME_PATH to a checkpoint's state_path
    (tinker://.../weights/step-N) and relaunch; load_checkpoint_path
    picks it up. The dataset order is seed-fixed (seed 20261205),
    so a resumed run sees the same data. The v71 run died twice to
    runtime restarts and was resumed exactly this way.

Prereqs: same venv as tinker-smoke/ (tinker + tinker-cookbook),
credential via run_candidate.py (TINKER_CREDENTIAL_CMD surrogate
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

DATA_FILE = HERE / "train_candidate_chat.jsonl"
LOG_PATH = HERE / "tinker-candidate-v98-logs"

BATCH_SIZE = 32
NUM_EPOCHS = 1
LORA_RANK = 32
MAX_LENGTH = 4096
SAVE_EVERY = 250
CHECKPOINT_TTL_SECONDS = 30 * 24 * 3600  # 30 days, not the 7d default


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
        print(f"{DATA_FILE} missing -- run build_candidate_data.py "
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
        recipe_name="netconfig_yanglearn_tinker_candidate_v98",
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
    asyncio.run(train.main(config))
    print("done. Checkpoints + metrics under:", LOG_PATH)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
