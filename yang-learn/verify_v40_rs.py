#!/usr/bin/env python3
"""Independent verifier for the v40 RS part (rs_crypto_headroom/rs_crypto_headroom.jsonl,
profiles P95-P100): zero prompt overlap vs every prior file and
holdout-v40, and every verdict re-evaluated from prompt text by
verify_v40_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v40_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v40" / "rs_crypto_headroom.jsonl")
    others = other_prompts(
        exclude_names={"train_v40_additions.jsonl",
                       "dev_v40_additions.jsonl"},
        exclude_part_dirs={"parts_v40"})
    return check_rs_records(records, "rs_v40", others,
                            {"P95", "P96", "P97", "P98", "P99",
                             "P100"})


if __name__ == "__main__":
    raise SystemExit(main())
