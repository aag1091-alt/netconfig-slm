#!/usr/bin/env python3
"""Independent verifier for the v171 RS part (rs_ageip.jsonl,
profiles P599-P604): zero prompt overlap vs every prior file and
holdout-v171, and every verdict re-evaluated from prompt text by
verify_v171_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v171_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v171" / "rs_ageip.jsonl")
    others = other_prompts(
        exclude_names={"train_v171_additions.jsonl",
                       "dev_v171_additions.jsonl"},
        exclude_part_dirs={"parts_v171"})
    return check_rs_records(records, "rs_v171", others,
                            {"P599", "P600", "P601", "P602", "P603",
                             "P604"})


if __name__ == "__main__":
    raise SystemExit(main())
