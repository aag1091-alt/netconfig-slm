#!/usr/bin/env python3
"""Independent verifier for the v199 RS part (rs_vlanospf.jsonl,
profiles P791-P796): zero prompt overlap vs every prior file and
holdout-v199, and every verdict re-evaluated from prompt text by
verify_v219_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v219_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v219" / "rs_vlanospf.jsonl")
    others = other_prompts(
        exclude_names={"train_v219_additions.jsonl",
                       "dev_v219_additions.jsonl"},
        exclude_part_dirs={"parts_v219"})
    return check_rs_records(records, "rs_v219", others,
                            {"P791", "P792", "P793", "P794", "P795",
                             "P796"})


if __name__ == "__main__":
    raise SystemExit(main())
