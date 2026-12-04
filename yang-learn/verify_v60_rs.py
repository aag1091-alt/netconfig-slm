#!/usr/bin/env python3
"""Independent verifier for the v60 RS part (rs_flow_rest.jsonl,
profiles P167-P172): zero prompt overlap vs every prior file and
holdout-v60, and every verdict re-evaluated from prompt text by
verify_v60_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v60_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v60" / "rs_flow_rest.jsonl")
    others = other_prompts(
        exclude_names={"train_v60_additions.jsonl",
                       "dev_v60_additions.jsonl"},
        exclude_part_dirs={"parts_v60"})
    return check_rs_records(records, "rs_v60", others,
                            {"P167", "P168", "P169", "P170", "P171",
                             "P172"})


if __name__ == "__main__":
    raise SystemExit(main())
