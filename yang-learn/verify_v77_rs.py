#!/usr/bin/env python3
"""Independent verifier for the v77 RS part (rs_cefvlan.jsonl,
profiles P231-P236): zero prompt overlap vs every prior file and
holdout-v77, and every verdict re-evaluated from prompt text by
verify_v77_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v77_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v77" / "rs_cefvlan.jsonl")
    others = other_prompts(
        exclude_names={"train_v77_additions.jsonl",
                       "dev_v77_additions.jsonl"},
        exclude_part_dirs={"parts_v77"})
    return check_rs_records(records, "rs_v77", others,
                            {"P231", "P232", "P233", "P234", "P235",
                             "P236"})


if __name__ == "__main__":
    raise SystemExit(main())
