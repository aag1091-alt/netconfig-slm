#!/usr/bin/env python3
"""Independent verifier for the v324 RS part (rs_200ospf.jsonl,
profiles P1331): zero prompt overlap vs every prior file and
holdout-v324, and every verdict re-evaluated from prompt text by
verify_v324_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v324_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v324" / "rs_200ospf.jsonl")
    others = other_prompts(
        exclude_names={"train_v324_additions.jsonl",
                       "dev_v324_additions.jsonl"},
        exclude_part_dirs={"parts_v324"})
    return check_rs_records(records, "rs_v324", others,
                            {"P1331"})


if __name__ == "__main__":
    raise SystemExit(main())
