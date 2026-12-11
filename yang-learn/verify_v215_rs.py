#!/usr/bin/env python3
"""Independent verifier for the v215 RS part (rs_virtualtemplateipv6.jsonl,
profiles P775-P780): zero prompt overlap vs every prior file and
holdout-v215, and every verdict re-evaluated from prompt text by
verify_v215_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v215_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v215" / "rs_virtualtemplateipv6.jsonl")
    others = other_prompts(
        exclude_names={"train_v215_additions.jsonl",
                       "dev_v215_additions.jsonl"},
        exclude_part_dirs={"parts_v215"})
    return check_rs_records(records, "rs_v215", others,
                            {"P775", "P776", "P777", "P778", "P779",
                             "P780"})


if __name__ == "__main__":
    raise SystemExit(main())
