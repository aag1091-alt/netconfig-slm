#!/usr/bin/env python3
"""Independent verifier for the v295 RS part (rs_gi.jsonl,
profiles P1137-P1142): zero prompt overlap vs every prior file and
holdout-v295, and every verdict re-evaluated from prompt text by
verify_v295_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v295_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v295" / "rs_gi.jsonl")
    others = other_prompts(
        exclude_names={"train_v295_additions.jsonl",
                       "dev_v295_additions.jsonl"},
        exclude_part_dirs={"parts_v295"})
    return check_rs_records(records, "rs_v295", others,
                            {"P1137", "P1138", "P1139", "P1140", "P1141",
                             "P1142"})


if __name__ == "__main__":
    raise SystemExit(main())
