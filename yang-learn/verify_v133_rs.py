#!/usr/bin/env python3
"""Independent verifier for the v133 RS part (rs_50ipv6.jsonl,
profiles P447-P452): zero prompt overlap vs every prior file and
holdout-v133, and every verdict re-evaluated from prompt text by
verify_v133_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v133_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v133" / "rs_50ipv6.jsonl")
    others = other_prompts(
        exclude_names={"train_v133_additions.jsonl",
                       "dev_v133_additions.jsonl"},
        exclude_part_dirs={"parts_v133"})
    return check_rs_records(records, "rs_v133", others,
                            {"P447", "P448", "P449", "P450", "P451",
                             "P452"})


if __name__ == "__main__":
    raise SystemExit(main())
