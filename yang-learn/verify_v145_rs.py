#!/usr/bin/env python3
"""Independent verifier for the v145 RS part (rs_400g.jsonl,
profiles P495-P500): zero prompt overlap vs every prior file and
holdout-v145, and every verdict re-evaluated from prompt text by
verify_v145_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v145_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v145" / "rs_400g.jsonl")
    others = other_prompts(
        exclude_names={"train_v145_additions.jsonl",
                       "dev_v145_additions.jsonl"},
        exclude_part_dirs={"parts_v145"})
    return check_rs_records(records, "rs_v145", others,
                            {"P495", "P496", "P497", "P498", "P499",
                             "P500"})


if __name__ == "__main__":
    raise SystemExit(main())
