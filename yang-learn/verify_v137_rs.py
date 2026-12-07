#!/usr/bin/env python3
"""Independent verifier for the v137 RS part (rs_200ospf.jsonl,
profiles P463-P468): zero prompt overlap vs every prior file and
holdout-v137, and every verdict re-evaluated from prompt text by
verify_v137_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v137_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v137" / "rs_200ospf.jsonl")
    others = other_prompts(
        exclude_names={"train_v137_additions.jsonl",
                       "dev_v137_additions.jsonl"},
        exclude_part_dirs={"parts_v137"})
    return check_rs_records(records, "rs_v137", others,
                            {"P463", "P464", "P465", "P466", "P467",
                             "P468"})


if __name__ == "__main__":
    raise SystemExit(main())
