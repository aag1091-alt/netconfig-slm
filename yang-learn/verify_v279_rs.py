#!/usr/bin/env python3
"""Independent verifier for the v279 RS part (rs_atmacrsub.jsonl,
profiles P1023-P1028): zero prompt overlap vs every prior file and
holdout-v279, and every verdict re-evaluated from prompt text by
verify_v279_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v279_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v279" / "rs_atmacrsub.jsonl")
    others = other_prompts(
        exclude_names={"train_v279_additions.jsonl",
                       "dev_v279_additions.jsonl"},
        exclude_part_dirs={"parts_v279"})
    return check_rs_records(records, "rs_v279", others,
                            {"P1023", "P1024", "P1025", "P1026", "P1027",
                             "P1028"})


if __name__ == "__main__":
    raise SystemExit(main())
