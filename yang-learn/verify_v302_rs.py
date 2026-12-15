#!/usr/bin/env python3
"""Independent verifier for the v302 RS part (rs_tospf.jsonl,
profiles P1184-P1189): zero prompt overlap vs every prior file and
holdout-v302, and every verdict re-evaluated from prompt text by
verify_v302_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v302_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v302" / "rs_tospf.jsonl")
    others = other_prompts(
        exclude_names={"train_v302_additions.jsonl",
                       "dev_v302_additions.jsonl"},
        exclude_part_dirs={"parts_v302"})
    return check_rs_records(records, "rs_v302", others,
                            {"P1184", "P1185", "P1186", "P1187", "P1188",
                             "P1189"})


if __name__ == "__main__":
    raise SystemExit(main())
