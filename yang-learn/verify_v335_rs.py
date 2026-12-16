#!/usr/bin/env python3
"""Independent verifier for the v335 RS part (rs_feospf.jsonl,
profiles P1400-P1405): zero prompt overlap vs every prior file and
holdout-v335, and every verdict re-evaluated from prompt text by
verify_v335_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v335_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v335" / "rs_feospf.jsonl")
    others = other_prompts(
        exclude_names={"train_v335_additions.jsonl",
                       "dev_v335_additions.jsonl"},
        exclude_part_dirs={"parts_v335"})
    return check_rs_records(records, "rs_v335", others,
                            {"P1400", "P1401", "P1402", "P1403", "P1404",
                             "P1405"})


if __name__ == "__main__":
    raise SystemExit(main())
