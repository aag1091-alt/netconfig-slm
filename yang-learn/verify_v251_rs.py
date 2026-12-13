#!/usr/bin/env python3
"""Independent verifier for the v251 RS part (rs_vmiospf.jsonl,
profiles P911-P916): zero prompt overlap vs every prior file and
holdout-v251, and every verdict re-evaluated from prompt text by
verify_v251_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v251_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v251" / "rs_vmiospf.jsonl")
    others = other_prompts(
        exclude_names={"train_v251_additions.jsonl",
                       "dev_v251_additions.jsonl"},
        exclude_part_dirs={"parts_v251"})
    return check_rs_records(records, "rs_v251", others,
                            {"P911", "P912", "P913", "P914", "P915",
                             "P916"})


if __name__ == "__main__":
    raise SystemExit(main())
