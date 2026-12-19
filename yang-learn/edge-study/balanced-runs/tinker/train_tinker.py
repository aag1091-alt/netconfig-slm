#!/usr/bin/env python3
"""Tinker BALANCED-VARIANT run for the edge study: one-epoch LoRA
fine-tune of the FREE Tinker backbone on the balanced variant's 768
train prompts (Track B data, commit 4cc2a84a), mirroring the
tinker-comparison run's recipe exactly so the only change vs that
run is the training/eval data (mention order and decoy decorrelated;
plan distribution identical).

This is a comparison arm only. It is never published and never
becomes a default. Its eval set is the balanced variant_sample
(192), NOT the v1 dev set -- results are not comparable to the
v1-dev 172/192 as the same measurement.

Recipe (identical to tinker-comparison):
  model       thinkingmachines/Inkling-2-Mini:peft:65536:free ONLY
              (if the free ID is rejected the run stops -- there is
              no paid fallback anywhere in this script)
  LoRA        rank 32 (server alpha default = rank, as in all prior
              runs on this account)
  batch       32  -> 768 records = 24 steps, exactly 1 epoch
  LR          5.4e-4, linear decay
  renderer    tml_v0 (via cookbook model_info; asserted)
  max_length  4096
  loss        assistant messages only (the {"plan": n} completion)
  seed        1234 (train-file shuffle in build_data.py; sampling
              seed in eval_sample.py)

Writes RUN_MANIFEST.json (settings + session/checkpoint/losses)
next to this file. Run via launch.py (credential route).
"""
from __future__ import annotations

import asyncio
import json
import os
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
FREE_MODEL_ID = "thinkingmachines/Inkling-2-Mini:peft:65536:free"
BASE_MODEL_NAME = "thinkingmachines/Inkling-2-Mini"
BATCH_SIZE = 32
LORA_RANK = 32
MAX_LENGTH = 4096
EPOCHS = 1
LEARNING_RATE = 5.4e-4
SEED = 1234
DATA_FILE = HERE / "train_chat.jsonl"
LOG_PATH = HERE / "run-logs"


def read_metrics() -> tuple[float | None, float | None, int]:
    """(first loss, final loss, n_steps) from metrics.jsonl."""
    losses: list[tuple[int, float]] = []
    mpath = LOG_PATH / "metrics.jsonl"
    if mpath.exists():
        for line in mpath.read_text().splitlines():
            if not line.strip():
                continue
            row = json.loads(line)
            loss = None
            if isinstance(row.get("train_mean_nll"), (int, float)):
                loss = float(row["train_mean_nll"])
            else:
                for key, val in row.items():
                    if ("loss" in key and "tokens" not in key
                            and isinstance(val, (int, float))):
                        loss = float(val)
                        break
            if loss is not None:
                losses.append((int(row.get("step", len(losses))), loss))
    if not losses:
        return None, None, 0
    losses.sort()
    return losses[0][1], losses[-1][1], losses[-1][0] + 1


def read_final_checkpoint() -> dict | None:
    cpath = LOG_PATH / "checkpoints.jsonl"
    final = None
    if cpath.exists():
        for line in cpath.read_text().splitlines():
            if line.strip():
                entry = json.loads(line)
                if entry.get("name") == "final":
                    final = entry
    return final


def main() -> int:
    if not os.environ.get("TINKER_API_KEY") and not os.environ.get(
            "TINKER_CREDENTIAL_CMD"):
        print("No Tinker credential route set -- run via launch.py",
              file=sys.stderr)
        return 2
    if not DATA_FILE.exists():
        print(f"{DATA_FILE} missing -- run build_data.py first",
              file=sys.stderr)
        return 2

    from tinker_cookbook import model_info
    from tinker_cookbook.hyperparam_utils import get_lr
    from tinker_cookbook.renderers import TrainOnWhat
    from tinker_cookbook.supervised import train
    from tinker_cookbook.supervised.data import (
        FromConversationFileBuilder,
    )
    from tinker_cookbook.supervised.types import (
        ChatDatasetBuilderCommonConfig,
    )

    try:
        lr_lookup = get_lr(FREE_MODEL_ID)
    except Exception as e:  # noqa: BLE001
        lr_lookup = f"lookup failed: {e}"
    print(f"get_lr({FREE_MODEL_ID!r}) = {lr_lookup}; "
          f"using recipe LR {LEARNING_RATE}")

    renderer_name = model_info.get_recommended_renderer_name(
        FREE_MODEL_ID)
    print(f"renderer: {renderer_name}")
    if renderer_name != "tml_v0":
        print(f"BLOCKED: expected tml_v0 renderer, got "
              f"{renderer_name}", file=sys.stderr)
        return 3

    manifest = {
        "label": "Tinker balanced variant (edge study, free "
                 "backbone)",
        "model_id": FREE_MODEL_ID,
        "data_file": "train_chat.jsonl (from balanced "
                     "../../balanced/data/variant_train.jsonl, 768 "
                     "records, hash-verified)",
        "seed": SEED,
        "epochs": EPOCHS,
        "batch_size": BATCH_SIZE,
        "expected_steps": 768 // BATCH_SIZE,
        "learning_rate": LEARNING_RATE,
        "lr_schedule": "linear",
        "lora_rank": LORA_RANK,
        "lora_alpha": "server default (= rank) as in prior runs",
        "max_length": MAX_LENGTH,
        "renderer": renderer_name,
        "train_on_what": "ALL_ASSISTANT_MESSAGES",
        "started_at": time.strftime("%Y-%m-%dT%H:%M:%SZ",
                                    time.gmtime()),
    }
    (HERE / "RUN_MANIFEST.json").write_text(
        json.dumps(manifest, indent=2) + "\n")

    common_config = ChatDatasetBuilderCommonConfig(
        model_name_for_tokenizer=FREE_MODEL_ID,
        renderer_name=renderer_name,
        max_length=MAX_LENGTH,
        batch_size=BATCH_SIZE,
        train_on_what=TrainOnWhat.ALL_ASSISTANT_MESSAGES,
    )
    dataset_builder = FromConversationFileBuilder(
        file_path=str(DATA_FILE),
        common_config=common_config,
        test_size=0,
    )
    config = train.Config(
        log_path=str(LOG_PATH),
        model_name=FREE_MODEL_ID,
        recipe_name="netconfig_edge_study_tinker_balanced_variant",
        dataset_builder=dataset_builder,
        learning_rate=LEARNING_RATE,
        lr_schedule="linear",
        num_epochs=EPOCHS,
        lora_rank=LORA_RANK,
        save_every=100000,  # final checkpoint only
        eval_every=0,
        ttl_seconds=30 * 24 * 3600,
        async_periodic_saves=True,
        load_checkpoint_path=None,
    )
    print(f"model={config.model_name} epochs={EPOCHS} "
          f"batch={BATCH_SIZE} lora_rank={LORA_RANK} "
          f"lr={LEARNING_RATE} data={DATA_FILE}", flush=True)
    asyncio.run(train.main(config))

    first_loss, final_loss, n_steps = read_metrics()
    ckpt = read_final_checkpoint()
    manifest.update({
        "finished_at": time.strftime("%Y-%m-%dT%H:%M:%SZ",
                                     time.gmtime()),
        "steps_completed": n_steps,
        "first_step_loss": first_loss,
        "final_step_loss": final_loss,
        "final_checkpoint": ckpt,
        "loss_metric": "train_mean_nll (per-token NLL over "
                       "supervised completion tokens)",
    })
    (HERE / "RUN_MANIFEST.json").write_text(
        json.dumps(manifest, indent=2) + "\n")
    print(f"done. steps={n_steps} first_loss={first_loss} "
          f"final_loss={final_loss}")
    print("final checkpoint:", json.dumps(ckpt))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
