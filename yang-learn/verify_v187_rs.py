#!/usr/bin/env python3
"""Independent verifier for the v187 RS part (rs_portchannel.jsonl,
profiles P663-P668): zero prompt overlap vs every prior file and
holdout-v187, and every verdict re-evaluated from prompt text by
verify_v187_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v187_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v187" / "rs_portchannel.jsonl")
    others = other_prompts(
        exclude_names={"train_v187_additions.jsonl",
                       "dev_v187_additions.jsonl"},
        exclude_part_dirs={"parts_v187"})
    return check_rs_records(records, "rs_v187", others,
                            {"P663", "P664", "P665", "P666", "P667",
                             "P668"})


if __name__ == "__main__":
    raise SystemExit(main())
