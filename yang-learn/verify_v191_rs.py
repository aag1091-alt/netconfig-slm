#!/usr/bin/env python3
"""Independent verifier for the v191 RS part (rs_portchannelisis.jsonl,
profiles P679-P684): zero prompt overlap vs every prior file and
holdout-v191, and every verdict re-evaluated from prompt text by
verify_v191_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v191_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v191" / "rs_portchannelisis.jsonl")
    others = other_prompts(
        exclude_names={"train_v191_additions.jsonl",
                       "dev_v191_additions.jsonl"},
        exclude_part_dirs={"parts_v191"})
    return check_rs_records(records, "rs_v191", others,
                            {"P679", "P680", "P681", "P682", "P683",
                             "P684"})


if __name__ == "__main__":
    raise SystemExit(main())
