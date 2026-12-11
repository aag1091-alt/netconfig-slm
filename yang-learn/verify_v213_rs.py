#!/usr/bin/env python3
"""Independent verifier for the v213 RS part (rs_virtualtemplateip.jsonl,
profiles P767-P772): zero prompt overlap vs every prior file and
holdout-v213, and every verdict re-evaluated from prompt text by
verify_v213_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v213_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v213" / "rs_virtualtemplateip.jsonl")
    others = other_prompts(
        exclude_names={"train_v213_additions.jsonl",
                       "dev_v213_additions.jsonl"},
        exclude_part_dirs={"parts_v213"})
    return check_rs_records(records, "rs_v213", others,
                            {"P767", "P768", "P769", "P770", "P771",
                             "P772"})


if __name__ == "__main__":
    raise SystemExit(main())
