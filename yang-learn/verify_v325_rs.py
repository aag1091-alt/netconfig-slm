#!/usr/bin/env python3
"""Independent verifier for the v325 RS part (rs_200ip.jsonl,
profiles P1333-P1335): zero prompt overlap vs every prior file and
holdout-v325, and every verdict re-evaluated from prompt text by
verify_v325_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v325_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v325" / "rs_200ip.jsonl")
    others = other_prompts(
        exclude_names={"train_v325_additions.jsonl",
                       "dev_v325_additions.jsonl"},
        exclude_part_dirs={"parts_v325"})
    return check_rs_records(records, "rs_v325", others,
                            {"P1333", "P1334", "P1335"})


if __name__ == "__main__":
    raise SystemExit(main())
