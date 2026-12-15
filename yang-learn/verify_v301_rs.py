#!/usr/bin/env python3
"""Independent verifier for the v301 RS part (rs_tospf.jsonl,
profiles P1176-P1181): zero prompt overlap vs every prior file and
holdout-v301, and every verdict re-evaluated from prompt text by
verify_v301_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v301_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v301" / "rs_tospf.jsonl")
    others = other_prompts(
        exclude_names={"train_v301_additions.jsonl",
                       "dev_v301_additions.jsonl"},
        exclude_part_dirs={"parts_v301"})
    return check_rs_records(records, "rs_v301", others,
                            {"P1176", "P1177", "P1178", "P1179", "P1180",
                             "P1181"})


if __name__ == "__main__":
    raise SystemExit(main())
