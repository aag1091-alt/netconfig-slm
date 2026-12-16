#!/usr/bin/env python3
"""Independent verifier for the v336 RS part (rs_feospf.jsonl,
profiles P1408-P1413): zero prompt overlap vs every prior file and
holdout-v336, and every verdict re-evaluated from prompt text by
verify_v336_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v336_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v336" / "rs_feospf.jsonl")
    others = other_prompts(
        exclude_names={"train_v336_additions.jsonl",
                       "dev_v336_additions.jsonl"},
        exclude_part_dirs={"parts_v336"})
    return check_rs_records(records, "rs_v336", others,
                            {"P1408", "P1409", "P1410", "P1411", "P1412",
                             "P1413"})


if __name__ == "__main__":
    raise SystemExit(main())
