#!/usr/bin/env python3
"""Independent verifier for the v257 RS part (rs_lispipv6.jsonl,
profiles P935-P940): zero prompt overlap vs every prior file and
holdout-v257, and every verdict re-evaluated from prompt text by
verify_v257_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v257_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v257" / "rs_lispipv6.jsonl")
    others = other_prompts(
        exclude_names={"train_v257_additions.jsonl",
                       "dev_v257_additions.jsonl"},
        exclude_part_dirs={"parts_v257"})
    return check_rs_records(records, "rs_v257", others,
                            {"P935", "P936", "P937", "P938", "P939",
                             "P940"})


if __name__ == "__main__":
    raise SystemExit(main())
