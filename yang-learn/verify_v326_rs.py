#!/usr/bin/env python3
"""Independent verifier for the v326 RS part (rs_400g.jsonl,
profiles P1338-P1343): zero prompt overlap vs every prior file and
holdout-v326, and every verdict re-evaluated from prompt text by
verify_v326_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v326_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v326" / "rs_400g.jsonl")
    others = other_prompts(
        exclude_names={"train_v326_additions.jsonl",
                       "dev_v326_additions.jsonl"},
        exclude_part_dirs={"parts_v326"})
    return check_rs_records(records, "rs_v326", others,
                            {"P1338", "P1339", "P1340", "P1341", "P1342", "P1343"})


if __name__ == "__main__":
    raise SystemExit(main())
