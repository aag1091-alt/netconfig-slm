#!/usr/bin/env python3
"""Independent verifier for the v305 RS part (rs_fgi.jsonl,
profiles P1199-P1204): zero prompt overlap vs every prior file and
holdout-v305, and every verdict re-evaluated from prompt text by
verify_v305_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v305_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v305" / "rs_fgi.jsonl")
    others = other_prompts(
        exclude_names={"train_v305_additions.jsonl",
                       "dev_v305_additions.jsonl"},
        exclude_part_dirs={"parts_v305"})
    return check_rs_records(records, "rs_v305", others,
                            {"P1199", "P1200", "P1201", "P1202", "P1203", "P1204"})


if __name__ == "__main__":
    raise SystemExit(main())
