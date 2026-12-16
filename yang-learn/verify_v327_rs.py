#!/usr/bin/env python3
"""Independent verifier for the v327 RS part (rs_400g.jsonl,
profiles P1346-P1350): zero prompt overlap vs every prior file and
holdout-v327, and every verdict re-evaluated from prompt text by
verify_v327_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v327_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v327" / "rs_400g.jsonl")
    others = other_prompts(
        exclude_names={"train_v327_additions.jsonl",
                       "dev_v327_additions.jsonl"},
        exclude_part_dirs={"parts_v327"})
    return check_rs_records(records, "rs_v327", others,
                            {"P1346", "P1347", "P1348", "P1349", "P1350"})


if __name__ == "__main__":
    raise SystemExit(main())
