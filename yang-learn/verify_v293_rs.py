#!/usr/bin/env python3
"""Independent verifier for the v293 RS part (rs_gi.jsonl,
profiles P1121-P1126): zero prompt overlap vs every prior file and
holdout-v293, and every verdict re-evaluated from prompt text by
verify_v293_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v293_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v293" / "rs_gi.jsonl")
    others = other_prompts(
        exclude_names={"train_v293_additions.jsonl",
                       "dev_v293_additions.jsonl"},
        exclude_part_dirs={"parts_v293"})
    return check_rs_records(records, "rs_v293", others,
                            {"P1121", "P1122", "P1123", "P1124", "P1125",
                             "P1126"})


if __name__ == "__main__":
    raise SystemExit(main())
