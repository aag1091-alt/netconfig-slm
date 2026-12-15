#!/usr/bin/env python3
"""Independent verifier for the v307 RS part (rs_fospf.jsonl,
profiles P1214-P1219): zero prompt overlap vs every prior file and
holdout-v307, and every verdict re-evaluated from prompt text by
verify_v307_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v307_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v307" / "rs_fospf.jsonl")
    others = other_prompts(
        exclude_names={"train_v307_additions.jsonl",
                       "dev_v307_additions.jsonl"},
        exclude_part_dirs={"parts_v307"})
    return check_rs_records(records, "rs_v307", others,
                            {"P1214", "P1215", "P1216", "P1217", "P1218",
                             "P1219"})


if __name__ == "__main__":
    raise SystemExit(main())
