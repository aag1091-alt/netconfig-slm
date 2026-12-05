#!/usr/bin/env python3
"""Independent verifier for the v70 RS part (rs_cts.jsonl,
profiles P207-P212): zero prompt overlap vs every prior file and
holdout-v70, and every verdict re-evaluated from prompt text by
verify_v70_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v70_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v70" / "rs_cts.jsonl")
    others = other_prompts(
        exclude_names={"train_v70_additions.jsonl",
                       "dev_v70_additions.jsonl"},
        exclude_part_dirs={"parts_v70"})
    return check_rs_records(records, "rs_v70", others,
                            {"P207", "P208", "P209", "P210", "P211",
                             "P212"})


if __name__ == "__main__":
    raise SystemExit(main())
