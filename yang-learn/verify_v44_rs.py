#!/usr/bin/env python3
"""Independent verifier for the v44 RS part (rs_isis_rest.jsonl,
profiles P111-P116): zero prompt overlap vs every prior file and
holdout-v44, and every verdict re-evaluated from prompt text by
verify_v44_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v44_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v44" / "rs_isis_rest.jsonl")
    others = other_prompts(
        exclude_names={"train_v44_additions.jsonl",
                       "dev_v44_additions.jsonl"},
        exclude_part_dirs={"parts_v44"})
    return check_rs_records(records, "rs_v44", others,
                            {"P111", "P112", "P113", "P114", "P115",
                             "P116"})


if __name__ == "__main__":
    raise SystemExit(main())
