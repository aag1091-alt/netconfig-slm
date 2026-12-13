#!/usr/bin/env python3
"""Independent verifier for the v269 RS part (rs_vifipv6.jsonl,
profiles P983-P988): zero prompt overlap vs every prior file and
holdout-v269, and every verdict re-evaluated from prompt text by
verify_v269_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v269_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v269" / "rs_vifipv6.jsonl")
    others = other_prompts(
        exclude_names={"train_v269_additions.jsonl",
                       "dev_v269_additions.jsonl"},
        exclude_part_dirs={"parts_v269"})
    return check_rs_records(records, "rs_v269", others,
                            {"P983", "P984", "P985", "P986", "P987",
                             "P988"})


if __name__ == "__main__":
    raise SystemExit(main())
