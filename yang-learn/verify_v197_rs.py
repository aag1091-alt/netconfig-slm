#!/usr/bin/env python3
"""Independent verifier for the v197 RS part (rs_tunnel.jsonl,
profiles P703-P708): zero prompt overlap vs every prior file and
holdout-v197, and every verdict re-evaluated from prompt text by
verify_v197_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v197_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v197" / "rs_tunnel.jsonl")
    others = other_prompts(
        exclude_names={"train_v197_additions.jsonl",
                       "dev_v197_additions.jsonl"},
        exclude_part_dirs={"parts_v197"})
    return check_rs_records(records, "rs_v197", others,
                            {"P703", "P704", "P705", "P706", "P707",
                             "P708"})


if __name__ == "__main__":
    raise SystemExit(main())
