#!/usr/bin/env python3
"""Independent verifier for the v58 RS part (rs_router_ospf_rest.jsonl,
profiles P159-P164): zero prompt overlap vs every prior file and
holdout-v58, and every verdict re-evaluated from prompt text by
verify_v58_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v58_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v58" / "rs_router_ospf_rest.jsonl")
    others = other_prompts(
        exclude_names={"train_v58_additions.jsonl",
                       "dev_v58_additions.jsonl"},
        exclude_part_dirs={"parts_v58"})
    return check_rs_records(records, "rs_v58", others,
                            {"P159", "P160", "P161", "P162", "P163",
                             "P164"})


if __name__ == "__main__":
    raise SystemExit(main())
