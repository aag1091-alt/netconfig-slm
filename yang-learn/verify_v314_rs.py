#!/usr/bin/env python3
"""Independent verifier for the v314 RS part (rs_50ospf.jsonl,
profiles P1261-P1266): zero prompt overlap vs every prior file and
holdout-v314, and every verdict re-evaluated from prompt text by
verify_v314_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v314_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v314" / "rs_50ospf.jsonl")
    others = other_prompts(
        exclude_names={"train_v314_additions.jsonl",
                       "dev_v314_additions.jsonl"},
        exclude_part_dirs={"parts_v314"})
    return check_rs_records(records, "rs_v314", others,
                            {"P1261", "P1262", "P1263", "P1264", "P1265",
                             "P1266"})


if __name__ == "__main__":
    raise SystemExit(main())
