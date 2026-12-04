#!/usr/bin/env python3
"""Independent verifier for the v56 RS part (rs_ospfv3_rest.jsonl,
profiles P151-P156): zero prompt overlap vs every prior file and
holdout-v56, and every verdict re-evaluated from prompt text by
verify_v56_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v56_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v56" / "rs_ospfv3_rest.jsonl")
    others = other_prompts(
        exclude_names={"train_v56_additions.jsonl",
                       "dev_v56_additions.jsonl"},
        exclude_part_dirs={"parts_v56"})
    return check_rs_records(records, "rs_v56", others,
                            {"P151", "P152", "P153", "P154", "P155",
                             "P156"})


if __name__ == "__main__":
    raise SystemExit(main())
