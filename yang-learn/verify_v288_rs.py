#!/usr/bin/env python3
"""Independent verifier for the v288 RS part (rs_pcsub.jsonl,
profiles P1087-P1092): zero prompt overlap vs every prior file and
holdout-v288, and every verdict re-evaluated from prompt text by
verify_v288_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v288_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v288" / "rs_pcsub.jsonl")
    others = other_prompts(
        exclude_names={"train_v288_additions.jsonl",
                       "dev_v288_additions.jsonl"},
        exclude_part_dirs={"parts_v288"})
    return check_rs_records(records, "rs_v288", others,
                            {"P1087", "P1088", "P1089", "P1090", "P1091",
                             "P1092"})


if __name__ == "__main__":
    raise SystemExit(main())
