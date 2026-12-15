#!/usr/bin/env python3
"""Independent verifier for the v300 RS part (rs_tospf.jsonl,
profiles P1168-P1173): zero prompt overlap vs every prior file and
holdout-v300, and every verdict re-evaluated from prompt text by
verify_v300_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v300_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v300" / "rs_tospf.jsonl")
    others = other_prompts(
        exclude_names={"train_v300_additions.jsonl",
                       "dev_v300_additions.jsonl"},
        exclude_part_dirs={"parts_v300"})
    return check_rs_records(records, "rs_v300", others,
                            {"P1168", "P1169", "P1170", "P1171", "P1172",
                             "P1173"})


if __name__ == "__main__":
    raise SystemExit(main())
