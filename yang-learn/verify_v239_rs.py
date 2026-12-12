#!/usr/bin/env python3
"""Independent verifier for the v239 RS part (rs_vpgip.jsonl,
profiles P863-P868): zero prompt overlap vs every prior file and
holdout-v239, and every verdict re-evaluated from prompt text by
verify_v239_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v239_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v239" / "rs_vpgip.jsonl")
    others = other_prompts(
        exclude_names={"train_v239_additions.jsonl",
                       "dev_v239_additions.jsonl"},
        exclude_part_dirs={"parts_v239"})
    return check_rs_records(records, "rs_v239", others,
                            {"P863", "P864", "P865", "P866", "P867",
                             "P868"})


if __name__ == "__main__":
    raise SystemExit(main())
