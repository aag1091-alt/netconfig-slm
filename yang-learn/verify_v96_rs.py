#!/usr/bin/env python3
"""Independent verifier for the v96 RS part (rs_gi.jsonl,
profiles P303-P308): zero prompt overlap vs every prior file and
holdout-v96, and every verdict re-evaluated from prompt text by
verify_v96_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v96_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v96" / "rs_gi.jsonl")
    others = other_prompts(
        exclude_names={"train_v96_additions.jsonl",
                       "dev_v96_additions.jsonl"},
        exclude_part_dirs={"parts_v96"})
    return check_rs_records(records, "rs_v96", others,
                            {"P303", "P304", "P305", "P306", "P307",
                             "P308"})


if __name__ == "__main__":
    raise SystemExit(main())
