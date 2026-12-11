#!/usr/bin/env python3
"""Independent verifier for the v211 RS part (rs_virtualtemplateisis.jsonl,
profiles P759-P764): zero prompt overlap vs every prior file and
holdout-v211, and every verdict re-evaluated from prompt text by
verify_v211_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v211_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v211" / "rs_virtualtemplateisis.jsonl")
    others = other_prompts(
        exclude_names={"train_v211_additions.jsonl",
                       "dev_v211_additions.jsonl"},
        exclude_part_dirs={"parts_v211"})
    return check_rs_records(records, "rs_v211", others,
                            {"P759", "P760", "P761", "P762", "P763",
                             "P764"})


if __name__ == "__main__":
    raise SystemExit(main())
