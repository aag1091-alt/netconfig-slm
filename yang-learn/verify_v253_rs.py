#!/usr/bin/env python3
"""Independent verifier for the v253 RS part (rs_lisp.jsonl,
profiles P919-P924): zero prompt overlap vs every prior file and
holdout-v253, and every verdict re-evaluated from prompt text by
verify_v253_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v253_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v253" / "rs_lisp.jsonl")
    others = other_prompts(
        exclude_names={"train_v253_additions.jsonl",
                       "dev_v253_additions.jsonl"},
        exclude_part_dirs={"parts_v253"})
    return check_rs_records(records, "rs_v253", others,
                            {"P919", "P920", "P921", "P922", "P923",
                             "P924"})


if __name__ == "__main__":
    raise SystemExit(main())
