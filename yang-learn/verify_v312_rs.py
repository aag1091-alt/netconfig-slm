#!/usr/bin/env python3
"""Independent verifier for the v312 RS part (rs_50gi.jsonl,
profiles P1245-P1250): zero prompt overlap vs every prior file and
holdout-v312, and every verdict re-evaluated from prompt text by
verify_v312_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v312_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v312" / "rs_50gi.jsonl")
    others = other_prompts(
        exclude_names={"train_v312_additions.jsonl",
                       "dev_v312_additions.jsonl"},
        exclude_part_dirs={"parts_v312"})
    return check_rs_records(records, "rs_v312", others,
                            {"P1245", "P1246", "P1247", "P1248", "P1249", "P1250"})


if __name__ == "__main__":
    raise SystemExit(main())
