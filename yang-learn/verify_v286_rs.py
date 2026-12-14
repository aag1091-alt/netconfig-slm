#!/usr/bin/env python3
"""Independent verifier for the v286 RS part (rs_pcsub.jsonl,
profiles P1071-P1076): zero prompt overlap vs every prior file and
holdout-v286, and every verdict re-evaluated from prompt text by
verify_v286_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v286_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v286" / "rs_pcsub.jsonl")
    others = other_prompts(
        exclude_names={"train_v286_additions.jsonl",
                       "dev_v286_additions.jsonl"},
        exclude_part_dirs={"parts_v286"})
    return check_rs_records(records, "rs_v286", others,
                            {"P1071", "P1072", "P1073", "P1074", "P1075",
                             "P1076"})


if __name__ == "__main__":
    raise SystemExit(main())
