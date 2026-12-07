#!/usr/bin/env python3
"""Independent verifier for the v121 RS part (rs_fip.jsonl,
profiles P399-P404): zero prompt overlap vs every prior file and
holdout-v121, and every verdict re-evaluated from prompt text by
verify_v121_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v121_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v121" / "rs_fip.jsonl")
    others = other_prompts(
        exclude_names={"train_v121_additions.jsonl",
                       "dev_v121_additions.jsonl"},
        exclude_part_dirs={"parts_v121"})
    return check_rs_records(records, "rs_v121", others,
                            {"P399", "P400", "P401", "P402", "P403",
                             "P404"})


if __name__ == "__main__":
    raise SystemExit(main())
