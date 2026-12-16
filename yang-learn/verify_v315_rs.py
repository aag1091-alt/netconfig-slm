#!/usr/bin/env python3
"""Independent verifier for the v315 RS part (rs_50ospf.jsonl,
profiles P1269-P1274): zero prompt overlap vs every prior file and
holdout-v315, and every verdict re-evaluated from prompt text by
verify_v315_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v315_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v315" / "rs_50ospf.jsonl")
    others = other_prompts(
        exclude_names={"train_v315_additions.jsonl",
                       "dev_v315_additions.jsonl"},
        exclude_part_dirs={"parts_v315"})
    return check_rs_records(records, "rs_v315", others,
                            {"P1269", "P1270", "P1271", "P1272", "P1273",
                             "P1274"})


if __name__ == "__main__":
    raise SystemExit(main())
