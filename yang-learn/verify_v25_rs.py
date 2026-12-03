#!/usr/bin/env python3
"""Independent verifier for the v25 RS part (parts_v25/rs_lisp.jsonl,
profiles P39-P44): zero prompt overlap vs every prior file and
holdout-v25, and every verdict re-evaluated from prompt text by
verify_v25_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v25_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v25" / "rs_lisp.jsonl")
    others = other_prompts(
        exclude_names={"train_v25_additions.jsonl",
                       "dev_v25_additions.jsonl"},
        exclude_part_dirs={"parts_v25"})
    return check_rs_records(records, "rs_v25", others,
                            {"P39", "P40", "P41", "P42", "P43",
                             "P44"})


if __name__ == "__main__":
    raise SystemExit(main())
