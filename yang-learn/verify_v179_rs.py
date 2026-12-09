#!/usr/bin/env python3
"""Independent verifier for the v179 RS part (rs_dialer.jsonl,
profiles P631-P636): zero prompt overlap vs every prior file and
holdout-v179, and every verdict re-evaluated from prompt text by
verify_v179_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v179_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v179" / "rs_dialer.jsonl")
    others = other_prompts(
        exclude_names={"train_v179_additions.jsonl",
                       "dev_v179_additions.jsonl"},
        exclude_part_dirs={"parts_v179"})
    return check_rs_records(records, "rs_v179", others,
                            {"P631", "P632", "P633", "P634", "P635",
                             "P636"})


if __name__ == "__main__":
    raise SystemExit(main())
