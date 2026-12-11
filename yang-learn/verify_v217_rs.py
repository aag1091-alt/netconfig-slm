#!/usr/bin/env python3
"""Independent verifier for the v217 RS part (rs_vlan.jsonl,
profiles P783-P788): zero prompt overlap vs every prior file and
holdout-v217, and every verdict re-evaluated from prompt text by
verify_v217_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v217_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v217" / "rs_vlan.jsonl")
    others = other_prompts(
        exclude_names={"train_v217_additions.jsonl",
                       "dev_v217_additions.jsonl"},
        exclude_part_dirs={"parts_v217"})
    return check_rs_records(records, "rs_v217", others,
                            {"P783", "P784", "P785", "P786", "P787",
                             "P788"})


if __name__ == "__main__":
    raise SystemExit(main())
