#!/usr/bin/env python3
"""Independent verifier for the v94 RS part (rs_gi.jsonl,
profiles P295-P300): zero prompt overlap vs every prior file and
holdout-v94, and every verdict re-evaluated from prompt text by
verify_v94_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v94_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v94" / "rs_gi.jsonl")
    others = other_prompts(
        exclude_names={"train_v94_additions.jsonl",
                       "dev_v94_additions.jsonl"},
        exclude_part_dirs={"parts_v94"})
    return check_rs_records(records, "rs_v94", others,
                            {"P295", "P296", "P297", "P298", "P299",
                             "P300"})


if __name__ == "__main__":
    raise SystemExit(main())
