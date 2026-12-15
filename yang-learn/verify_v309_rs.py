#!/usr/bin/env python3
"""Independent verifier for the v309 RS part (rs_fospf.jsonl,
profiles P1230-P1235): zero prompt overlap vs every prior file and
holdout-v309, and every verdict re-evaluated from prompt text by
verify_v309_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v309_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v309" / "rs_fospf.jsonl")
    others = other_prompts(
        exclude_names={"train_v309_additions.jsonl",
                       "dev_v309_additions.jsonl"},
        exclude_part_dirs={"parts_v309"})
    return check_rs_records(records, "rs_v309", others,
                            {"P1230", "P1231", "P1232", "P1233", "P1234",
                             "P1235"})


if __name__ == "__main__":
    raise SystemExit(main())
