#!/usr/bin/env python3
"""Independent verifier for the v261 RS part (rs_multilinkip.jsonl,
profiles P951-P956): zero prompt overlap vs every prior file and
holdout-v261, and every verdict re-evaluated from prompt text by
verify_v261_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v261_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v261" / "rs_multilinkip.jsonl")
    others = other_prompts(
        exclude_names={"train_v261_additions.jsonl",
                       "dev_v261_additions.jsonl"},
        exclude_part_dirs={"parts_v261"})
    return check_rs_records(records, "rs_v261", others,
                            {"P951", "P952", "P953", "P954", "P955",
                             "P956"})


if __name__ == "__main__":
    raise SystemExit(main())
