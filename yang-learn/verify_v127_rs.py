#!/usr/bin/env python3
"""Independent verifier for the v127 RS part (rs_50ospf.jsonl,
profiles P423-P428): zero prompt overlap vs every prior file and
holdout-v127, and every verdict re-evaluated from prompt text by
verify_v127_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v127_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v127" / "rs_50ospf.jsonl")
    others = other_prompts(
        exclude_names={"train_v127_additions.jsonl",
                       "dev_v127_additions.jsonl"},
        exclude_part_dirs={"parts_v127"})
    return check_rs_records(records, "rs_v127", others,
                            {"P423", "P424", "P425", "P426", "P427",
                             "P428"})


if __name__ == "__main__":
    raise SystemExit(main())
