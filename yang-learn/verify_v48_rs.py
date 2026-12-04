#!/usr/bin/env python3
"""Independent verifier for the v48 RS part (rs_policy_rest.jsonl,
profiles P127-P132): zero prompt overlap vs every prior file and
holdout-v48, and every verdict re-evaluated from prompt text by
verify_v48_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v48_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v48" / "rs_policy_rest.jsonl")
    others = other_prompts(
        exclude_names={"train_v48_additions.jsonl",
                       "dev_v48_additions.jsonl"},
        exclude_part_dirs={"parts_v48"})
    return check_rs_records(records, "rs_v48", others,
                            {"P127", "P128", "P129", "P130", "P131",
                             "P132"})


if __name__ == "__main__":
    raise SystemExit(main())
