#!/usr/bin/env python3
"""Independent verifier for the v129 RS part (rs_50isis.jsonl,
profiles P431-P436): zero prompt overlap vs every prior file and
holdout-v129, and every verdict re-evaluated from prompt text by
verify_v129_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v129_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v129" / "rs_50isis.jsonl")
    others = other_prompts(
        exclude_names={"train_v129_additions.jsonl",
                       "dev_v129_additions.jsonl"},
        exclude_part_dirs={"parts_v129"})
    return check_rs_records(records, "rs_v129", others,
                            {"P431", "P432", "P433", "P434", "P435",
                             "P436"})


if __name__ == "__main__":
    raise SystemExit(main())
