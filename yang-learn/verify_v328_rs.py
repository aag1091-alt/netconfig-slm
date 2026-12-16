#!/usr/bin/env python3
"""Independent verifier for the v328 RS part (rs_400ospf.jsonl,
profiles P1353-P1358): zero prompt overlap vs every prior file and
holdout-v328, and every verdict re-evaluated from prompt text by
verify_v328_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v328_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v328" / "rs_400ospf.jsonl")
    others = other_prompts(
        exclude_names={"train_v328_additions.jsonl",
                       "dev_v328_additions.jsonl"},
        exclude_part_dirs={"parts_v328"})
    return check_rs_records(records, "rs_v328", others,
                            {"P1353", "P1354", "P1355", "P1356", "P1357",
                             "P1358"})


if __name__ == "__main__":
    raise SystemExit(main())
