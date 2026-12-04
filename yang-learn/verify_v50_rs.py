#!/usr/bin/env python3
"""Independent verifier for the v50 RS part (rs_policy_new.jsonl,
profiles P135-P140): zero prompt overlap vs every prior file and
holdout-v50, and every verdict re-evaluated from prompt text by
verify_v50_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v50_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v50" / "rs_policy_new.jsonl")
    others = other_prompts(
        exclude_names={"train_v50_additions.jsonl",
                       "dev_v50_additions.jsonl"},
        exclude_part_dirs={"parts_v50"})
    return check_rs_records(records, "rs_v50", others,
                            {"P135", "P136", "P137", "P138", "P139",
                             "P140"})


if __name__ == "__main__":
    raise SystemExit(main())
