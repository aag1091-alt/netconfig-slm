#!/usr/bin/env python3
"""Independent verifier for the v225 RS part (rs_vlanipv6.jsonl,
profiles P815-P820): zero prompt overlap vs every prior file and
holdout-v225, and every verdict re-evaluated from prompt text by
verify_v225_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v225_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v225" / "rs_vlanipv6.jsonl")
    others = other_prompts(
        exclude_names={"train_v225_additions.jsonl",
                       "dev_v225_additions.jsonl"},
        exclude_part_dirs={"parts_v225"})
    return check_rs_records(records, "rs_v225", others,
                            {"P815", "P816", "P817", "P818", "P819",
                             "P820"})


if __name__ == "__main__":
    raise SystemExit(main())
