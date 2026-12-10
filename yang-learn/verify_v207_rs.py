#!/usr/bin/env python3
"""Independent verifier for the v207 RS part (rs_virtualtemplate.jsonl,
profiles P743-P748): zero prompt overlap vs every prior file and
holdout-v207, and every verdict re-evaluated from prompt text by
verify_v207_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v207_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v207" / "rs_virtualtemplate.jsonl")
    others = other_prompts(
        exclude_names={"train_v207_additions.jsonl",
                       "dev_v207_additions.jsonl"},
        exclude_part_dirs={"parts_v207"})
    return check_rs_records(records, "rs_v207", others,
                            {"P743", "P744", "P745", "P746", "P747",
                             "P748"})


if __name__ == "__main__":
    raise SystemExit(main())
