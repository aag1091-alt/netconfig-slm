#!/usr/bin/env python3
"""Independent verifier for the v341 RS part (rs_ageip.jsonl,
profiles P1465-P1467): zero prompt overlap vs every prior file and
holdout-v341, and every verdict re-evaluated from prompt text by
verify_v341_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v341_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v341" / "rs_ageip.jsonl")
    others = other_prompts(
        exclude_names={"train_v341_additions.jsonl",
                       "dev_v341_additions.jsonl"},
        exclude_part_dirs={"parts_v341"})
    return check_rs_records(records, "rs_v341", others,
                            {"P1465", "P1466", "P1467"})


if __name__ == "__main__":
    raise SystemExit(main())
