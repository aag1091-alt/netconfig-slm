#!/usr/bin/env python3
"""Independent verifier for the v151 RS part (rs_400ip.jsonl,
profiles P519-P524): zero prompt overlap vs every prior file and
holdout-v151, and every verdict re-evaluated from prompt text by
verify_v151_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v151_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v151" / "rs_400ip.jsonl")
    others = other_prompts(
        exclude_names={"train_v151_additions.jsonl",
                       "dev_v151_additions.jsonl"},
        exclude_part_dirs={"parts_v151"})
    return check_rs_records(records, "rs_v151", others,
                            {"P519", "P520", "P521", "P522", "P523",
                             "P524"})


if __name__ == "__main__":
    raise SystemExit(main())
