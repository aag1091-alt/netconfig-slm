#!/usr/bin/env python3
"""Independent verifier for the v337 RS part (rs_feospf.jsonl,
profiles P1416-P1422): zero prompt overlap vs every prior file and
holdout-v337, and every verdict re-evaluated from prompt text by
verify_v337_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v337_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v337" / "rs_feospf.jsonl")
    others = other_prompts(
        exclude_names={"train_v337_additions.jsonl",
                       "dev_v337_additions.jsonl"},
        exclude_part_dirs={"parts_v337"})
    return check_rs_records(records, "rs_v337", others,
                            {"P1416", "P1417", "P1418", "P1419", "P1420",
                             "P1421", "P1422"})


if __name__ == "__main__":
    raise SystemExit(main())
