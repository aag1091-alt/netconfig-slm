#!/usr/bin/env python3
"""Independent verifier for the v149 RS part (rs_400isis.jsonl,
profiles P511-P516): zero prompt overlap vs every prior file and
holdout-v149, and every verdict re-evaluated from prompt text by
verify_v149_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v149_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v149" / "rs_400isis.jsonl")
    others = other_prompts(
        exclude_names={"train_v149_additions.jsonl",
                       "dev_v149_additions.jsonl"},
        exclude_part_dirs={"parts_v149"})
    return check_rs_records(records, "rs_v149", others,
                            {"P511", "P512", "P513", "P514", "P515",
                             "P516"})


if __name__ == "__main__":
    raise SystemExit(main())
