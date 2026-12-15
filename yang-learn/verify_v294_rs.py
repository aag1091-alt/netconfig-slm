#!/usr/bin/env python3
"""Independent verifier for the v294 RS part (rs_gi.jsonl,
profiles P1129-P1134): zero prompt overlap vs every prior file and
holdout-v294, and every verdict re-evaluated from prompt text by
verify_v294_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v294_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v294" / "rs_gi.jsonl")
    others = other_prompts(
        exclude_names={"train_v294_additions.jsonl",
                       "dev_v294_additions.jsonl"},
        exclude_part_dirs={"parts_v294"})
    return check_rs_records(records, "rs_v294", others,
                            {"P1129", "P1130", "P1131", "P1132", "P1133",
                             "P1134"})


if __name__ == "__main__":
    raise SystemExit(main())
