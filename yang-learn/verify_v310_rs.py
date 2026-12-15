#!/usr/bin/env python3
"""Independent verifier for the v310 RS part (rs_fospf.jsonl,
profiles P1238): zero prompt overlap vs every prior file and
holdout-v310, and every verdict re-evaluated from prompt text by
verify_v310_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v310_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v310" / "rs_fospf.jsonl")
    others = other_prompts(
        exclude_names={"train_v310_additions.jsonl",
                       "dev_v310_additions.jsonl"},
        exclude_part_dirs={"parts_v310"})
    return check_rs_records(records, "rs_v310", others,
                            {"P1238"})


if __name__ == "__main__":
    raise SystemExit(main())
