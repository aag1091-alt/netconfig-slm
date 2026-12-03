#!/usr/bin/env python3
"""Independent verifier for the v29 RS part (parts_v29/rs_crypto.jsonl,
profiles P55-P60): zero prompt overlap vs every prior file and
holdout-v29, and every verdict re-evaluated from prompt text by
verify_v29_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v29_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v29" / "rs_crypto.jsonl")
    others = other_prompts(
        exclude_names={"train_v29_additions.jsonl",
                       "dev_v29_additions.jsonl"},
        exclude_part_dirs={"parts_v29"})
    return check_rs_records(records, "rs_v29", others,
                            {"P55", "P56", "P57", "P58", "P59",
                             "P60"})


if __name__ == "__main__":
    raise SystemExit(main())
