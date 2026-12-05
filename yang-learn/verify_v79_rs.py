#!/usr/bin/env python3
"""Independent verifier for the v79 RS part (rs_dhr.jsonl,
profiles P239-P244): zero prompt overlap vs every prior file and
holdout-v79, and every verdict re-evaluated from prompt text by
verify_v79_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v79_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v79" / "rs_dhr.jsonl")
    others = other_prompts(
        exclude_names={"train_v79_additions.jsonl",
                       "dev_v79_additions.jsonl"},
        exclude_part_dirs={"parts_v79"})
    return check_rs_records(records, "rs_v79", others,
                            {"P239", "P240", "P241", "P242", "P243",
                             "P244"})


if __name__ == "__main__":
    raise SystemExit(main())
