#!/usr/bin/env python3
"""Independent verifier for the v308 RS part (rs_fospf.jsonl,
profiles P1222-P1227): zero prompt overlap vs every prior file and
holdout-v308, and every verdict re-evaluated from prompt text by
verify_v308_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v308_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v308" / "rs_fospf.jsonl")
    others = other_prompts(
        exclude_names={"train_v308_additions.jsonl",
                       "dev_v308_additions.jsonl"},
        exclude_part_dirs={"parts_v308"})
    return check_rs_records(records, "rs_v308", others,
                            {"P1222", "P1223", "P1224", "P1225", "P1226",
                             "P1227"})


if __name__ == "__main__":
    raise SystemExit(main())
