#!/usr/bin/env python3
"""Independent verifier for the v68 RS part (rs_segrout.jsonl,
profiles P199-P204): zero prompt overlap vs every prior file and
holdout-v68, and every verdict re-evaluated from prompt text by
verify_v68_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v68_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v68" / "rs_segrout.jsonl")
    others = other_prompts(
        exclude_names={"train_v68_additions.jsonl",
                       "dev_v68_additions.jsonl"},
        exclude_part_dirs={"parts_v68"})
    return check_rs_records(records, "rs_v68", others,
                            {"P199", "P200", "P201", "P202", "P203",
                             "P204"})


if __name__ == "__main__":
    raise SystemExit(main())
