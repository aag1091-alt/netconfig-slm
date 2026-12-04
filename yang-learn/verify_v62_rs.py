#!/usr/bin/env python3
"""Independent verifier for the v62 RS part (rs_pmap.jsonl,
profiles P175-P180): zero prompt overlap vs every prior file and
holdout-v62, and every verdict re-evaluated from prompt text by
verify_v62_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v62_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v62" / "rs_pmap.jsonl")
    others = other_prompts(
        exclude_names={"train_v62_additions.jsonl",
                       "dev_v62_additions.jsonl"},
        exclude_part_dirs={"parts_v62"})
    return check_rs_records(records, "rs_v62", others,
                            {"P175", "P176", "P177", "P178", "P179",
                             "P180"})


if __name__ == "__main__":
    raise SystemExit(main())
