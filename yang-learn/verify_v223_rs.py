#!/usr/bin/env python3
"""Independent verifier for the v223 RS part (rs_vlanip.jsonl,
profiles P807-P812): zero prompt overlap vs every prior file and
holdout-v223, and every verdict re-evaluated from prompt text by
verify_v223_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v223_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v223" / "rs_vlanip.jsonl")
    others = other_prompts(
        exclude_names={"train_v223_additions.jsonl",
                       "dev_v223_additions.jsonl"},
        exclude_part_dirs={"parts_v223"})
    return check_rs_records(records, "rs_v223", others,
                            {"P807", "P808", "P809", "P810", "P811",
                             "P812"})


if __name__ == "__main__":
    raise SystemExit(main())
