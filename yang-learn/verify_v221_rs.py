#!/usr/bin/env python3
"""Independent verifier for the v221 RS part (rs_vlanisis.jsonl,
profiles P799-P804): zero prompt overlap vs every prior file and
holdout-v221, and every verdict re-evaluated from prompt text by
verify_v221_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v221_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v221" / "rs_vlanisis.jsonl")
    others = other_prompts(
        exclude_names={"train_v221_additions.jsonl",
                       "dev_v221_additions.jsonl"},
        exclude_part_dirs={"parts_v221"})
    return check_rs_records(records, "rs_v221", others,
                            {"P799", "P800", "P801", "P802", "P803",
                             "P804"})


if __name__ == "__main__":
    raise SystemExit(main())
