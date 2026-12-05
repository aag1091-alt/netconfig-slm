#!/usr/bin/env python3
"""Independent verifier for the v83 RS part (rs_clk.jsonl,
profiles P255-P260): zero prompt overlap vs every prior file and
holdout-v83, and every verdict re-evaluated from prompt text by
verify_v83_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v83_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v83" / "rs_clk.jsonl")
    others = other_prompts(
        exclude_names={"train_v83_additions.jsonl",
                       "dev_v83_additions.jsonl"},
        exclude_part_dirs={"parts_v83"})
    return check_rs_records(records, "rs_v83", others,
                            {"P255", "P256", "P257", "P258", "P259",
                             "P260"})


if __name__ == "__main__":
    raise SystemExit(main())
