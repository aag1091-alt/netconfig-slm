#!/usr/bin/env python3
"""Independent verifier for the v117 RS part (rs_fospf.jsonl,
profiles P383-P388): zero prompt overlap vs every prior file and
holdout-v117, and every verdict re-evaluated from prompt text by
verify_v117_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v117_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v117" / "rs_fospf.jsonl")
    others = other_prompts(
        exclude_names={"train_v117_additions.jsonl",
                       "dev_v117_additions.jsonl"},
        exclude_part_dirs={"parts_v117"})
    return check_rs_records(records, "rs_v117", others,
                            {"P383", "P384", "P385", "P386", "P387",
                             "P388"})


if __name__ == "__main__":
    raise SystemExit(main())
