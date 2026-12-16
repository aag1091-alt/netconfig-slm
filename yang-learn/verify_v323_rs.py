#!/usr/bin/env python3
"""Independent verifier for the v323 RS part (rs_200ospf.jsonl,
profiles P1323-P1328): zero prompt overlap vs every prior file and
holdout-v323, and every verdict re-evaluated from prompt text by
verify_v323_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v323_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v323" / "rs_200ospf.jsonl")
    others = other_prompts(
        exclude_names={"train_v323_additions.jsonl",
                       "dev_v323_additions.jsonl"},
        exclude_part_dirs={"parts_v323"})
    return check_rs_records(records, "rs_v323", others,
                            {"P1323", "P1324", "P1325", "P1326", "P1327",
                             "P1328"})


if __name__ == "__main__":
    raise SystemExit(main())
