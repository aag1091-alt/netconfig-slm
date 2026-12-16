#!/usr/bin/env python3
"""Independent verifier for the v318 RS part (rs_50ip.jsonl,
profiles P1287-P1289): zero prompt overlap vs every prior file and
holdout-v318, and every verdict re-evaluated from prompt text by
verify_v318_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v318_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v318" / "rs_50ip.jsonl")
    others = other_prompts(
        exclude_names={"train_v318_additions.jsonl",
                       "dev_v318_additions.jsonl"},
        exclude_part_dirs={"parts_v318"})
    return check_rs_records(records, "rs_v318", others,
                            {"P1287", "P1288", "P1289"})


if __name__ == "__main__":
    raise SystemExit(main())
