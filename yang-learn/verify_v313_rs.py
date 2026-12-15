#!/usr/bin/env python3
"""Independent verifier for the v313 RS part (rs_50gi.jsonl,
profiles P1253-P1258): zero prompt overlap vs every prior file and
holdout-v313, and every verdict re-evaluated from prompt text by
verify_v313_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v313_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v313" / "rs_50gi.jsonl")
    others = other_prompts(
        exclude_names={"train_v313_additions.jsonl",
                       "dev_v313_additions.jsonl"},
        exclude_part_dirs={"parts_v313"})
    return check_rs_records(records, "rs_v313", others,
                            {"P1253", "P1254", "P1255", "P1256", "P1257", "P1258"})


if __name__ == "__main__":
    raise SystemExit(main())
