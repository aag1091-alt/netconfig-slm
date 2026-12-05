#!/usr/bin/env python3
"""Independent verifier for the v89 RS part (rs_sys.jsonl,
profiles P279-P284): zero prompt overlap vs every prior file and
holdout-v89, and every verdict re-evaluated from prompt text by
verify_v89_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v89_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v89" / "rs_sys.jsonl")
    others = other_prompts(
        exclude_names={"train_v89_additions.jsonl",
                       "dev_v89_additions.jsonl"},
        exclude_part_dirs={"parts_v89"})
    return check_rs_records(records, "rs_v89", others,
                            {"P279", "P280", "P281", "P282", "P283",
                             "P284"})


if __name__ == "__main__":
    raise SystemExit(main())
