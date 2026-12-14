#!/usr/bin/env python3
"""Independent verifier for the v271 RS part (rs_cemacr.jsonl,
profiles P991-P996): zero prompt overlap vs every prior file and
holdout-v271, and every verdict re-evaluated from prompt text by
verify_v271_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v271_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v271" / "rs_cemacr.jsonl")
    others = other_prompts(
        exclude_names={"train_v271_additions.jsonl",
                       "dev_v271_additions.jsonl"},
        exclude_part_dirs={"parts_v271"})
    return check_rs_records(records, "rs_v271", others,
                            {"P991", "P992", "P993", "P994", "P995",
                             "P996"})


if __name__ == "__main__":
    raise SystemExit(main())
