#!/usr/bin/env python3
"""Independent verifier for the v66 RS part (rs_mpls.jsonl,
profiles P191-P196): zero prompt overlap vs every prior file and
holdout-v66, and every verdict re-evaluated from prompt text by
verify_v66_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v66_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v66" / "rs_mpls.jsonl")
    others = other_prompts(
        exclude_names={"train_v66_additions.jsonl",
                       "dev_v66_additions.jsonl"},
        exclude_part_dirs={"parts_v66"})
    return check_rs_records(records, "rs_v66", others,
                            {"P191", "P192", "P193", "P194", "P195",
                             "P196"})


if __name__ == "__main__":
    raise SystemExit(main())
