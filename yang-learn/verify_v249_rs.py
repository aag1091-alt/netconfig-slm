#!/usr/bin/env python3
"""Independent verifier for the v249 RS part (rs_vmi.jsonl,
profiles P903-P908): zero prompt overlap vs every prior file and
holdout-v249, and every verdict re-evaluated from prompt text by
verify_v249_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v249_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v249" / "rs_vmi.jsonl")
    others = other_prompts(
        exclude_names={"train_v249_additions.jsonl",
                       "dev_v249_additions.jsonl"},
        exclude_part_dirs={"parts_v249"})
    return check_rs_records(records, "rs_v249", others,
                            {"P903", "P904", "P905", "P906", "P907",
                             "P908"})


if __name__ == "__main__":
    raise SystemExit(main())
