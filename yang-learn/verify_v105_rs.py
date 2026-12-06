#!/usr/bin/env python3
"""Independent verifier for the v105 RS part (rs_tgi.jsonl,
profiles P335-P340): zero prompt overlap vs every prior file and
holdout-v105, and every verdict re-evaluated from prompt text by
verify_v105_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v105_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v105" / "rs_tgi.jsonl")
    others = other_prompts(
        exclude_names={"train_v105_additions.jsonl",
                       "dev_v105_additions.jsonl"},
        exclude_part_dirs={"parts_v105"})
    return check_rs_records(records, "rs_v105", others,
                            {"P335", "P336", "P337", "P338", "P339",
                             "P340"})


if __name__ == "__main__":
    raise SystemExit(main())
