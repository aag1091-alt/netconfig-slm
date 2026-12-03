#!/usr/bin/env python3
"""Independent verifier for the v42 RS part (rs_snmp_rest/rs_snmp_rest.jsonl,
profiles P103-P108): zero prompt overlap vs every prior file and
holdout-v42, and every verdict re-evaluated from prompt text by
verify_v42_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v42_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v42" / "rs_snmp_rest.jsonl")
    others = other_prompts(
        exclude_names={"train_v42_additions.jsonl",
                       "dev_v42_additions.jsonl"},
        exclude_part_dirs={"parts_v42"})
    return check_rs_records(records, "rs_v42", others,
                            {"P103", "P104", "P105", "P106", "P107",
                             "P108"})


if __name__ == "__main__":
    raise SystemExit(main())
