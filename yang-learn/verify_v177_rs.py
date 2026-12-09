#!/usr/bin/env python3
"""Independent verifier for the v177 RS part (rs_atm.jsonl,
profiles P623-P628): zero prompt overlap vs every prior file and
holdout-v177, and every verdict re-evaluated from prompt text by
verify_v177_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v177_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v177" / "rs_atm.jsonl")
    others = other_prompts(
        exclude_names={"train_v177_additions.jsonl",
                       "dev_v177_additions.jsonl"},
        exclude_part_dirs={"parts_v177"})
    return check_rs_records(records, "rs_v177", others,
                            {"P623", "P624", "P625", "P626", "P627",
                             "P628"})


if __name__ == "__main__":
    raise SystemExit(main())
