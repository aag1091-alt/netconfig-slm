#!/usr/bin/env python3
"""Independent verifier for the v281 RS part (rs_pcsub.jsonl,
profiles P1031-P1036): zero prompt overlap vs every prior file and
holdout-v281, and every verdict re-evaluated from prompt text by
verify_v281_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v281_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v281" / "rs_pcsub.jsonl")
    others = other_prompts(
        exclude_names={"train_v281_additions.jsonl",
                       "dev_v281_additions.jsonl"},
        exclude_part_dirs={"parts_v281"})
    return check_rs_records(records, "rs_v281", others,
                            {"P1031", "P1032", "P1033", "P1034", "P1035",
                             "P1036"})


if __name__ == "__main__":
    raise SystemExit(main())
