#!/usr/bin/env python3
"""Independent verifier for the v229 RS part (rs_loopbackospf.jsonl,
profiles P831-P836): zero prompt overlap vs every prior file and
holdout-v229, and every verdict re-evaluated from prompt text by
verify_v229_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v229_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v229" / "rs_loopbackospf.jsonl")
    others = other_prompts(
        exclude_names={"train_v229_additions.jsonl",
                       "dev_v229_additions.jsonl"},
        exclude_part_dirs={"parts_v229"})
    return check_rs_records(records, "rs_v229", others,
                            {"P831", "P832", "P833", "P834", "P835",
                             "P836"})


if __name__ == "__main__":
    raise SystemExit(main())
