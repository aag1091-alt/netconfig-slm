#!/usr/bin/env python3
"""Independent verifier for the v289 RS part (rs_pcsub.jsonl,
profiles P1095-P1100): zero prompt overlap vs every prior file and
holdout-v289, and every verdict re-evaluated from prompt text by
verify_v289_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v289_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v289" / "rs_pcsub.jsonl")
    others = other_prompts(
        exclude_names={"train_v289_additions.jsonl",
                       "dev_v289_additions.jsonl"},
        exclude_part_dirs={"parts_v289"})
    return check_rs_records(records, "rs_v289", others,
                            {"P1095", "P1096", "P1097", "P1098", "P1099",
                             "P1100"})


if __name__ == "__main__":
    raise SystemExit(main())
