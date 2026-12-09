#!/usr/bin/env python3
"""Independent verifier for the v167 RS part (rs_ageospf.jsonl,
profiles P583-P588): zero prompt overlap vs every prior file and
holdout-v167, and every verdict re-evaluated from prompt text by
verify_v167_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v167_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v167" / "rs_ageospf.jsonl")
    others = other_prompts(
        exclude_names={"train_v167_additions.jsonl",
                       "dev_v167_additions.jsonl"},
        exclude_part_dirs={"parts_v167"})
    return check_rs_records(records, "rs_v167", others,
                            {"P583", "P584", "P585", "P586", "P587",
                             "P588"})


if __name__ == "__main__":
    raise SystemExit(main())
