#!/usr/bin/env python3
"""Independent verifier for the v199 RS part (rs_virtualtemplateospf.jsonl,
profiles P751-P756): zero prompt overlap vs every prior file and
holdout-v199, and every verdict re-evaluated from prompt text by
verify_v209_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v209_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v209" / "rs_virtualtemplateospf.jsonl")
    others = other_prompts(
        exclude_names={"train_v209_additions.jsonl",
                       "dev_v209_additions.jsonl"},
        exclude_part_dirs={"parts_v209"})
    return check_rs_records(records, "rs_v209", others,
                            {"P751", "P752", "P753", "P754", "P755",
                             "P756"})


if __name__ == "__main__":
    raise SystemExit(main())
