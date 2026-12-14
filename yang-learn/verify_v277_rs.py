#!/usr/bin/env python3
"""Independent verifier for the v277 RS part (rs_lispsub.jsonl,
profiles P1015-P1020): zero prompt overlap vs every prior file and
holdout-v277, and every verdict re-evaluated from prompt text by
verify_v277_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v277_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v277" / "rs_lispsub.jsonl")
    others = other_prompts(
        exclude_names={"train_v277_additions.jsonl",
                       "dev_v277_additions.jsonl"},
        exclude_part_dirs={"parts_v277"})
    return check_rs_records(records, "rs_v277", others,
                            {"P1015", "P1016", "P1017", "P1018", "P1019",
                             "P1020"})


if __name__ == "__main__":
    raise SystemExit(main())
