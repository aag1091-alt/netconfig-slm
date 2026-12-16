#!/usr/bin/env python3
"""Independent verifier for the v340 RS part (rs_ageospf.jsonl,
profiles P1444-P1462): zero prompt overlap vs every prior file and
holdout-v340, and every verdict re-evaluated from prompt text by
verify_v340_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v340_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v340" / "rs_ageospf.jsonl")
    others = other_prompts(
        exclude_names={"train_v340_additions.jsonl",
                       "dev_v340_additions.jsonl"},
        exclude_part_dirs={"parts_v340"})
    return check_rs_records(records, "rs_v340", others,
                            {"P1444", "P1445", "P1446", "P1447", "P1448",
                             "P1449", "P1450", "P1451", "P1452", "P1453",
                             "P1454", "P1455", "P1456", "P1457", "P1458",
                             "P1459", "P1460", "P1461", "P1462"})


if __name__ == "__main__":
    raise SystemExit(main())
