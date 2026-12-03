#!/usr/bin/env python3
"""Independent verifier for the v31 RS part (parts_v31/rs_snmp.jsonl,
profiles P63-P68): zero prompt overlap vs every prior file and
holdout-v31, and every verdict re-evaluated from prompt text by
verify_v31_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v31_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v31" / "rs_snmp.jsonl")
    others = other_prompts(
        exclude_names={"train_v31_additions.jsonl",
                       "dev_v31_additions.jsonl"},
        exclude_part_dirs={"parts_v31"})
    return check_rs_records(records, "rs_v31", others,
                            {"P63", "P64", "P65", "P66", "P67",
                             "P68"})


if __name__ == "__main__":
    raise SystemExit(main())
