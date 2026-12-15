#!/usr/bin/env python3
"""Independent verifier for the v306 RS part (rs_fgi.jsonl,
profiles P1207-P1211): zero prompt overlap vs every prior file and
holdout-v306, and every verdict re-evaluated from prompt text by
verify_v306_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v306_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v306" / "rs_fgi.jsonl")
    others = other_prompts(
        exclude_names={"train_v306_additions.jsonl",
                       "dev_v306_additions.jsonl"},
        exclude_part_dirs={"parts_v306"})
    return check_rs_records(records, "rs_v306", others,
                            {"P1207", "P1208", "P1209", "P1210", "P1211"})


if __name__ == "__main__":
    raise SystemExit(main())
