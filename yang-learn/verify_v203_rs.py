#!/usr/bin/env python3
"""Independent verifier for the v203 RS part (rs_tunnelip.jsonl,
profiles P727-P732): zero prompt overlap vs every prior file and
holdout-v203, and every verdict re-evaluated from prompt text by
verify_v203_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v203_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v203" / "rs_tunnelip.jsonl")
    others = other_prompts(
        exclude_names={"train_v203_additions.jsonl",
                       "dev_v203_additions.jsonl"},
        exclude_part_dirs={"parts_v203"})
    return check_rs_records(records, "rs_v203", others,
                            {"P727", "P728", "P729", "P730", "P731",
                             "P732"})


if __name__ == "__main__":
    raise SystemExit(main())
