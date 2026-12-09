#!/usr/bin/env python3
"""Independent verifier for the v165 RS part (rs_age.jsonl,
profiles P575-P580): zero prompt overlap vs every prior file and
holdout-v165, and every verdict re-evaluated from prompt text by
verify_v165_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v165_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v165" / "rs_age.jsonl")
    others = other_prompts(
        exclude_names={"train_v165_additions.jsonl",
                       "dev_v165_additions.jsonl"},
        exclude_part_dirs={"parts_v165"})
    return check_rs_records(records, "rs_v165", others,
                            {"P575", "P576", "P577", "P578", "P579",
                             "P580"})


if __name__ == "__main__":
    raise SystemExit(main())
