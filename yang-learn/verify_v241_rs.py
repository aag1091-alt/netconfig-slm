#!/usr/bin/env python3
"""Independent verifier for the v241 RS part (rs_vpgipv6.jsonl,
profiles P871-P876): zero prompt overlap vs every prior file and
holdout-v241, and every verdict re-evaluated from prompt text by
verify_v241_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v241_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v241" / "rs_vpgipv6.jsonl")
    others = other_prompts(
        exclude_names={"train_v241_additions.jsonl",
                       "dev_v241_additions.jsonl"},
        exclude_part_dirs={"parts_v241"})
    return check_rs_records(records, "rs_v241", others,
                            {"P871", "P872", "P873", "P874", "P875",
                             "P876"})


if __name__ == "__main__":
    raise SystemExit(main())
