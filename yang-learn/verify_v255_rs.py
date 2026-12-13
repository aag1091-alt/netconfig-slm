#!/usr/bin/env python3
"""Independent verifier for the v255 RS part (rs_lispisis.jsonl,
profiles P927-P932): zero prompt overlap vs every prior file and
holdout-v255, and every verdict re-evaluated from prompt text by
verify_v255_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v255_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v255" / "rs_lispisis.jsonl")
    others = other_prompts(
        exclude_names={"train_v255_additions.jsonl",
                       "dev_v255_additions.jsonl"},
        exclude_part_dirs={"parts_v255"})
    return check_rs_records(records, "rs_v255", others,
                            {"P927", "P928", "P929", "P930", "P931",
                             "P932"})


if __name__ == "__main__":
    raise SystemExit(main())
