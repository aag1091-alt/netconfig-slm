#!/usr/bin/env python3
"""Independent verifier for the v319 RS part (rs_200g.jsonl,
profiles P1292-P1297): zero prompt overlap vs every prior file and
holdout-v319, and every verdict re-evaluated from prompt text by
verify_v319_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v319_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v319" / "rs_200g.jsonl")
    others = other_prompts(
        exclude_names={"train_v319_additions.jsonl",
                       "dev_v319_additions.jsonl"},
        exclude_part_dirs={"parts_v319"})
    return check_rs_records(records, "rs_v319", others,
                            {"P1292", "P1293", "P1294", "P1295", "P1296", "P1297"})


if __name__ == "__main__":
    raise SystemExit(main())
