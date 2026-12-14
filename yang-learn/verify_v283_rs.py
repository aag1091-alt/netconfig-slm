#!/usr/bin/env python3
"""Independent verifier for the v283 RS part (rs_pcsub.jsonl,
profiles P1047-P1052): zero prompt overlap vs every prior file and
holdout-v283, and every verdict re-evaluated from prompt text by
verify_v283_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v283_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v283" / "rs_pcsub.jsonl")
    others = other_prompts(
        exclude_names={"train_v283_additions.jsonl",
                       "dev_v283_additions.jsonl"},
        exclude_part_dirs={"parts_v283"})
    return check_rs_records(records, "rs_v283", others,
                            {"P1047", "P1048", "P1049", "P1050", "P1051",
                             "P1052"})


if __name__ == "__main__":
    raise SystemExit(main())
