#!/usr/bin/env python3
"""Independent verifier for the v285 RS part (rs_pcsub.jsonl,
profiles P1063-P1068): zero prompt overlap vs every prior file and
holdout-v285, and every verdict re-evaluated from prompt text by
verify_v285_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v285_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v285" / "rs_pcsub.jsonl")
    others = other_prompts(
        exclude_names={"train_v285_additions.jsonl",
                       "dev_v285_additions.jsonl"},
        exclude_part_dirs={"parts_v285"})
    return check_rs_records(records, "rs_v285", others,
                            {"P1063", "P1064", "P1065", "P1066", "P1067",
                             "P1068"})


if __name__ == "__main__":
    raise SystemExit(main())
