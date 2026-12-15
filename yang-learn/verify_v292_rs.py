#!/usr/bin/env python3
"""Independent verifier for the v292 RS part (rs_gi.jsonl,
profiles P1113-P1118): zero prompt overlap vs every prior file and
holdout-v292, and every verdict re-evaluated from prompt text by
verify_v292_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v292_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v292" / "rs_gi.jsonl")
    others = other_prompts(
        exclude_names={"train_v292_additions.jsonl",
                       "dev_v292_additions.jsonl"},
        exclude_part_dirs={"parts_v292"})
    return check_rs_records(records, "rs_v292", others,
                            {"P1113", "P1114", "P1115", "P1116", "P1117",
                             "P1118"})


if __name__ == "__main__":
    raise SystemExit(main())
