#!/usr/bin/env python3
"""Independent verifier for the v284 RS part (rs_pcsub.jsonl,
profiles P1055-P1060): zero prompt overlap vs every prior file and
holdout-v284, and every verdict re-evaluated from prompt text by
verify_v284_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v284_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v284" / "rs_pcsub.jsonl")
    others = other_prompts(
        exclude_names={"train_v284_additions.jsonl",
                       "dev_v284_additions.jsonl"},
        exclude_part_dirs={"parts_v284"})
    return check_rs_records(records, "rs_v284", others,
                            {"P1055", "P1056", "P1057", "P1058", "P1059",
                             "P1060"})


if __name__ == "__main__":
    raise SystemExit(main())
