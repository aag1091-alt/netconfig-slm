#!/usr/bin/env python3
"""Independent verifier for the v234 RS part (rs_loopbackipv6.jsonl,
profiles P847-P852): zero prompt overlap vs every prior file and
holdout-v234, and every verdict re-evaluated from prompt text by
verify_v234_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v234_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v234" / "rs_loopbackipv6.jsonl")
    others = other_prompts(
        exclude_names={"train_v234_additions.jsonl",
                       "dev_v234_additions.jsonl"},
        exclude_part_dirs={"parts_v234"})
    return check_rs_records(records, "rs_v234", others,
                            {"P847", "P848", "P849", "P850", "P851",
                             "P852"})


if __name__ == "__main__":
    raise SystemExit(main())
