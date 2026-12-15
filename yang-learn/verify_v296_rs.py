#!/usr/bin/env python3
"""Independent verifier for the v296 RS part (rs_gi.jsonl,
profiles P1145): zero prompt overlap vs every prior file and
holdout-v296, and every verdict re-evaluated from prompt text by
verify_v296_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v296_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v296" / "rs_gi.jsonl")
    others = other_prompts(
        exclude_names={"train_v296_additions.jsonl",
                       "dev_v296_additions.jsonl"},
        exclude_part_dirs={"parts_v296"})
    return check_rs_records(records, "rs_v296", others,
                            {"P1145"})


if __name__ == "__main__":
    raise SystemExit(main())
