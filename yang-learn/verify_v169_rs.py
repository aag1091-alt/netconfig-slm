#!/usr/bin/env python3
"""Independent verifier for the v169 RS part (rs_ageisis.jsonl,
profiles P591-P596): zero prompt overlap vs every prior file and
holdout-v169, and every verdict re-evaluated from prompt text by
verify_v169_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v169_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v169" / "rs_ageisis.jsonl")
    others = other_prompts(
        exclude_names={"train_v169_additions.jsonl",
                       "dev_v169_additions.jsonl"},
        exclude_part_dirs={"parts_v169"})
    return check_rs_records(records, "rs_v169", others,
                            {"P591", "P592", "P593", "P594", "P595",
                             "P596"})


if __name__ == "__main__":
    raise SystemExit(main())
