#!/usr/bin/env python3
"""Independent verifier for the v135 RS part (rs_200g.jsonl,
profiles P455-P460): zero prompt overlap vs every prior file and
holdout-v135, and every verdict re-evaluated from prompt text by
verify_v135_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v135_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v135" / "rs_200g.jsonl")
    others = other_prompts(
        exclude_names={"train_v135_additions.jsonl",
                       "dev_v135_additions.jsonl"},
        exclude_part_dirs={"parts_v135"})
    return check_rs_records(records, "rs_v135", others,
                            {"P455", "P456", "P457", "P458", "P459",
                             "P460"})


if __name__ == "__main__":
    raise SystemExit(main())
