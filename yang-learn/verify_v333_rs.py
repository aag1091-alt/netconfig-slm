#!/usr/bin/env python3
"""Independent verifier for the v333 RS part (rs_fe.jsonl,
profiles P1384-P1389): zero prompt overlap vs every prior file and
holdout-v333, and every verdict re-evaluated from prompt text by
verify_v333_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v333_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v333" / "rs_fe.jsonl")
    others = other_prompts(
        exclude_names={"train_v333_additions.jsonl",
                       "dev_v333_additions.jsonl"},
        exclude_part_dirs={"parts_v333"})
    return check_rs_records(records, "rs_v333", others,
                            {"P1384", "P1385", "P1386", "P1387", "P1388", "P1389"})


if __name__ == "__main__":
    raise SystemExit(main())
