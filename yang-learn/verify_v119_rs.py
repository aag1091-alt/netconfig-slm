#!/usr/bin/env python3
"""Independent verifier for the v119 RS part (rs_fisis.jsonl,
profiles P391-P396): zero prompt overlap vs every prior file and
holdout-v119, and every verdict re-evaluated from prompt text by
verify_v119_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v119_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v119" / "rs_fisis.jsonl")
    others = other_prompts(
        exclude_names={"train_v119_additions.jsonl",
                       "dev_v119_additions.jsonl"},
        exclude_part_dirs={"parts_v119"})
    return check_rs_records(records, "rs_v119", others,
                            {"P391", "P392", "P393", "P394", "P395",
                             "P396"})


if __name__ == "__main__":
    raise SystemExit(main())
