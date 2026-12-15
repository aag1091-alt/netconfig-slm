#!/usr/bin/env python3
"""Independent verifier for the v311 RS part (rs_fip.jsonl,
profiles P1240-P1242): zero prompt overlap vs every prior file and
holdout-v311, and every verdict re-evaluated from prompt text by
verify_v311_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v311_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v311" / "rs_fip.jsonl")
    others = other_prompts(
        exclude_names={"train_v311_additions.jsonl",
                       "dev_v311_additions.jsonl"},
        exclude_part_dirs={"parts_v311"})
    return check_rs_records(records, "rs_v311", others,
                            {"P1240", "P1241", "P1242"})


if __name__ == "__main__":
    raise SystemExit(main())
