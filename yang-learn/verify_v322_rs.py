#!/usr/bin/env python3
"""Independent verifier for the v322 RS part (rs_200ospf.jsonl,
profiles P1315-P1320): zero prompt overlap vs every prior file and
holdout-v322, and every verdict re-evaluated from prompt text by
verify_v322_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v322_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v322" / "rs_200ospf.jsonl")
    others = other_prompts(
        exclude_names={"train_v322_additions.jsonl",
                       "dev_v322_additions.jsonl"},
        exclude_part_dirs={"parts_v322"})
    return check_rs_records(records, "rs_v322", others,
                            {"P1315", "P1316", "P1317", "P1318", "P1319",
                             "P1320"})


if __name__ == "__main__":
    raise SystemExit(main())
