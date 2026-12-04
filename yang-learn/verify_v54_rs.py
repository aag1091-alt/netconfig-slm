#!/usr/bin/env python3
"""Independent verifier for the v54 RS part (rs_lisp_unprobed.jsonl,
profiles P143-P148): zero prompt overlap vs every prior file and
holdout-v54, and every verdict re-evaluated from prompt text by
verify_v54_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v54_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v54" / "rs_lisp_unprobed.jsonl")
    others = other_prompts(
        exclude_names={"train_v54_additions.jsonl",
                       "dev_v54_additions.jsonl"},
        exclude_part_dirs={"parts_v54"})
    return check_rs_records(records, "rs_v54", others,
                            {"P143", "P144", "P145", "P146", "P147",
                             "P148"})


if __name__ == "__main__":
    raise SystemExit(main())
