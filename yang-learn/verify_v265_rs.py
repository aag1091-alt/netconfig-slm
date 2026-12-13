#!/usr/bin/env python3
"""Independent verifier for the v265 RS part (rs_vif.jsonl,
profiles P967-P972): zero prompt overlap vs every prior file and
holdout-v265, and every verdict re-evaluated from prompt text by
verify_v265_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v265_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v265" / "rs_vif.jsonl")
    others = other_prompts(
        exclude_names={"train_v265_additions.jsonl",
                       "dev_v265_additions.jsonl"},
        exclude_part_dirs={"parts_v265"})
    return check_rs_records(records, "rs_v265", others,
                            {"P967", "P968", "P969", "P970", "P971",
                             "P972"})


if __name__ == "__main__":
    raise SystemExit(main())
