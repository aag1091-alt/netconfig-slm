#!/usr/bin/env python3
"""Independent verifier for the v159 RS part (rs_feisis.jsonl,
profiles P551-P556): zero prompt overlap vs every prior file and
holdout-v159, and every verdict re-evaluated from prompt text by
verify_v159_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v159_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v159" / "rs_feisis.jsonl")
    others = other_prompts(
        exclude_names={"train_v159_additions.jsonl",
                       "dev_v159_additions.jsonl"},
        exclude_part_dirs={"parts_v159"})
    return check_rs_records(records, "rs_v159", others,
                            {"P551", "P552", "P553", "P554", "P555",
                             "P556"})


if __name__ == "__main__":
    raise SystemExit(main())
