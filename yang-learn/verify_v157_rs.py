#!/usr/bin/env python3
"""Independent verifier for the v157 RS part (rs_feospf.jsonl,
profiles P543-P548): zero prompt overlap vs every prior file and
holdout-v157, and every verdict re-evaluated from prompt text by
verify_v157_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v157_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v157" / "rs_feospf.jsonl")
    others = other_prompts(
        exclude_names={"train_v157_additions.jsonl",
                       "dev_v157_additions.jsonl"},
        exclude_part_dirs={"parts_v157"})
    return check_rs_records(records, "rs_v157", others,
                            {"P543", "P544", "P545", "P546", "P547",
                             "P548"})


if __name__ == "__main__":
    raise SystemExit(main())
