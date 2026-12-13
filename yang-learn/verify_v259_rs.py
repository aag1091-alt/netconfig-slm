#!/usr/bin/env python3
"""Independent verifier for the v259 RS part (rs_multilink.jsonl,
profiles P943-P948): zero prompt overlap vs every prior file and
holdout-v259, and every verdict re-evaluated from prompt text by
verify_v259_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v259_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v259" / "rs_multilink.jsonl")
    others = other_prompts(
        exclude_names={"train_v259_additions.jsonl",
                       "dev_v259_additions.jsonl"},
        exclude_part_dirs={"parts_v259"})
    return check_rs_records(records, "rs_v259", others,
                            {"P943", "P944", "P945", "P946", "P947",
                             "P948"})


if __name__ == "__main__":
    raise SystemExit(main())
