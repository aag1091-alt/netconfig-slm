#!/usr/bin/env python3
"""Independent verifier for the v329 RS part (rs_400ospf.jsonl,
profiles P1361-P1366): zero prompt overlap vs every prior file and
holdout-v329, and every verdict re-evaluated from prompt text by
verify_v329_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v329_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v329" / "rs_400ospf.jsonl")
    others = other_prompts(
        exclude_names={"train_v329_additions.jsonl",
                       "dev_v329_additions.jsonl"},
        exclude_part_dirs={"parts_v329"})
    return check_rs_records(records, "rs_v329", others,
                            {"P1361", "P1362", "P1363", "P1364", "P1365",
                             "P1366"})


if __name__ == "__main__":
    raise SystemExit(main())
