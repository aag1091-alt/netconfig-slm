#!/usr/bin/env python3
"""Small matched pilot training on the Tinker FREE tier only.

One arm per invocation: --arm bwd|fwd reads train_<arm>_chat.jsonl and
writes logs to pilot-<arm>-logs/. Recipe pinned to the prior runs:
free model ID thinkingmachines/Inkling-2-Mini:peft:65536:free (if the
free ID is rejected the run stops -- there is no paid fallback
anywhere in this script), LoRA rank 32, batch 32, LR via cookbook
get_lr (5.4e-4 for this base), linear schedule, tml_v0 renderer,
max_length 4096, loss on assistant messages only. save_every is set
beyond the run length so only the final checkpoint is written.

Launch via run_pilot.py (credential route), with the tinker-smoke
venv python.
"""
from __future__ import annotations

import argparse
import asyncio
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

FREE_MODEL_ID = "thinkingmachines/Inkling-2-Mini:peft:65536:free"
BASE_MODEL_NAME = "thinkingmachines/Inkling-2-Mini"
BATCH_SIZE = 32
LORA_RANK = 32
MAX_LENGTH = 4096
EPOCHS = 6


def _get_lr(model_name: str) -> float:
    from tinker_cookbook.hyperparam_utils import get_lr

    for name in (model_name, BASE_MODEL_NAME):
        try:
            lr = get_lr(name)
            print(f"learning_rate: get_lr({name!r}) = {lr}")
            return lr
        except Exception as e:  # noqa: BLE001
            print(f"get_lr({name!r}) failed: {e}")
    print("learning_rate: falling back to 1e-4")
    return 1e-4


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--arm", required=True, choices=["bwd", "fwd"])
    ap.add_argument("--epochs", type=int, default=EPOCHS)
    args = ap.parse_args()

    if not os.environ.get("TINKER_API_KEY") and not os.environ.get(
            "TINKER_CREDENTIAL_CMD"):
        print("No Tinker credential route set -- run via run_pilot.py",
              file=sys.stderr)
        return 2
    data_file = HERE / f"train_{args.arm}_chat.jsonl"
    if not data_file.exists():
        print(f"{data_file} missing -- run build_train_files.py first",
              file=sys.stderr)
        return 2
    log_path = HERE / f"pilot-{args.arm}-logs"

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
    except Exception as e:  # noqa: BLE001
        print(f"renderer lookup for free ID failed ({e}); falling "
              f"back to {BASE_MODEL_NAME}")
        renderer_name = model_info.get_recommended_renderer_name(
            BASE_MODEL_NAME)
        tokenizer_model = BASE_MODEL_NAME
    print(f"renderer: {renderer_name} (tokenizer model: "
          f"{tokenizer_model})")

    common_config = ChatDatasetBuilderCommonConfig(
        model_name_for_tokenizer=tokenizer_model,
        renderer_name=renderer_name,
        max_length=MAX_LENGTH,
        batch_size=BATCH_SIZE,
        train_on_what=TrainOnWhat.ALL_ASSISTANT_MESSAGES,
    )
    dataset_builder = FromConversationFileBuilder(
        file_path=str(data_file),
        common_config=common_config,
        test_size=0,
    )
    config = train.Config(
        log_path=str(log_path),
        model_name=FREE_MODEL_ID,
        recipe_name=f"netconfig_feature_pilot_{args.arm}",
        dataset_builder=dataset_builder,
        learning_rate=_get_lr(FREE_MODEL_ID),
        lr_schedule="linear",
        num_epochs=args.epochs,
        lora_rank=LORA_RANK,
        save_every=100000,  # final checkpoint only
        eval_every=0,
        ttl_seconds=30 * 24 * 3600,
        async_periodic_saves=True,
        load_checkpoint_path=None,
    )
    print(f"arm={args.arm} model={config.model_name} "
          f"epochs={args.epochs} batch={BATCH_SIZE} "
          f"lora_rank={LORA_RANK} data={data_file}")
    asyncio.run(train.main(config))
    print("done. Checkpoints + metrics under:", log_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
