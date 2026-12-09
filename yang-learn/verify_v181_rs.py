#!/usr/bin/env python3
"""Independent verifier for the v181 RS part (rs_dialerospf.jsonl,
profiles P639-P644): zero prompt overlap vs every prior file and
holdout-v181, and every verdict re-evaluated from prompt text by
verify_v181_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v181_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v181" / "rs_dialerospf.jsonl")
    others = other_prompts(
        exclude_names={"train_v181_additions.jsonl",
                       "dev_v181_additions.jsonl"},
        exclude_part_dirs={"parts_v181"})
    return check_rs_records(records, "rs_v181", others,
                            {"P639", "P640", "P641", "P642", "P643",
                             "P644"})


if __name__ == "__main__":
    raise SystemExit(main())
