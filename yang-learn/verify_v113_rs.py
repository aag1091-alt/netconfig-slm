#!/usr/bin/env python3
"""Independent verifier for the v113 RS part (rs_tipv6.jsonl,
profiles P367-P372): zero prompt overlap vs every prior file and
holdout-v113, and every verdict re-evaluated from prompt text by
verify_v113_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v113_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v113" / "rs_tipv6.jsonl")
    others = other_prompts(
        exclude_names={"train_v113_additions.jsonl",
                       "dev_v113_additions.jsonl"},
        exclude_part_dirs={"parts_v113"})
    return check_rs_records(records, "rs_v113", others,
                            {"P367", "P368", "P369", "P370", "P371",
                             "P372"})


if __name__ == "__main__":
    raise SystemExit(main())
