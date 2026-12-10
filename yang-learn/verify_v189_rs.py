#!/usr/bin/env python3
"""Independent verifier for the v189 RS part (rs_portchannelospf.jsonl,
profiles P671-P676): zero prompt overlap vs every prior file and
holdout-v189, and every verdict re-evaluated from prompt text by
verify_v189_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v189_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v189" / "rs_portchannelospf.jsonl")
    others = other_prompts(
        exclude_names={"train_v189_additions.jsonl",
                       "dev_v189_additions.jsonl"},
        exclude_part_dirs={"parts_v189"})
    return check_rs_records(records, "rs_v189", others,
                            {"P671", "P672", "P673", "P674", "P675",
                             "P676"})


if __name__ == "__main__":
    raise SystemExit(main())
