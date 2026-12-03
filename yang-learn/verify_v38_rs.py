#!/usr/bin/env python3
"""Independent verifier for the v38 RS part (rs_crypto_rest/rs_crypto_rest.jsonl,
profiles P87-P92): zero prompt overlap vs every prior file and
holdout-v38, and every verdict re-evaluated from prompt text by
verify_v38_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v38_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v38" / "rs_crypto_rest.jsonl")
    others = other_prompts(
        exclude_names={"train_v38_additions.jsonl",
                       "dev_v38_additions.jsonl"},
        exclude_part_dirs={"parts_v38"})
    return check_rs_records(records, "rs_v38", others,
                            {"P87", "P88", "P89", "P90", "P91",
                             "P92"})


if __name__ == "__main__":
    raise SystemExit(main())
