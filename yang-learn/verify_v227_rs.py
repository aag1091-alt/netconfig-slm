#!/usr/bin/env python3
"""Independent verifier for the v227 RS part (rs_loopback.jsonl,
profiles P823-P828): zero prompt overlap vs every prior file and
holdout-v227, and every verdict re-evaluated from prompt text by
verify_v227_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v227_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v227" / "rs_loopback.jsonl")
    others = other_prompts(
        exclude_names={"train_v227_additions.jsonl",
                       "dev_v227_additions.jsonl"},
        exclude_part_dirs={"parts_v227"})
    return check_rs_records(records, "rs_v227", others,
                            {"P823", "P824", "P825", "P826", "P827",
                             "P828"})


if __name__ == "__main__":
    raise SystemExit(main())
