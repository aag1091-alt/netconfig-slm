#!/usr/bin/env python3
"""Independent verifier for the v107 RS part (rs_tospf.jsonl,
profiles P343-P348): zero prompt overlap vs every prior file and
holdout-v107, and every verdict re-evaluated from prompt text by
verify_v107_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v107_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v107" / "rs_tospf.jsonl")
    others = other_prompts(
        exclude_names={"train_v107_additions.jsonl",
                       "dev_v107_additions.jsonl"},
        exclude_part_dirs={"parts_v107"})
    return check_rs_records(records, "rs_v107", others,
                            {"P343", "P344", "P345", "P346", "P347",
                             "P348"})


if __name__ == "__main__":
    raise SystemExit(main())
