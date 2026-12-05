#!/usr/bin/env python3
"""Independent verifier for the v91 RS part (rs_tail.jsonl,
profiles P287-P292): zero prompt overlap vs every prior file and
holdout-v91, and every verdict re-evaluated from prompt text by
verify_v91_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v91_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v91" / "rs_tail.jsonl")
    others = other_prompts(
        exclude_names={"train_v91_additions.jsonl",
                       "dev_v91_additions.jsonl"},
        exclude_part_dirs={"parts_v91"})
    return check_rs_records(records, "rs_v91", others,
                            {"P287", "P288", "P289", "P290", "P291",
                             "P292"})


if __name__ == "__main__":
    raise SystemExit(main())
