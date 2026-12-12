#!/usr/bin/env python3
"""Independent verifier for the v245 RS part (rs_ucseipv6.jsonl,
profiles P887-P892): zero prompt overlap vs every prior file and
holdout-v245, and every verdict re-evaluated from prompt text by
verify_v245_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v245_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v245" / "rs_ucseipv6.jsonl")
    others = other_prompts(
        exclude_names={"train_v245_additions.jsonl",
                       "dev_v245_additions.jsonl"},
        exclude_part_dirs={"parts_v245"})
    return check_rs_records(records, "rs_v245", others,
                            {"P887", "P888", "P889", "P890", "P891",
                             "P892"})


if __name__ == "__main__":
    raise SystemExit(main())
