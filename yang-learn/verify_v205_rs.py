#!/usr/bin/env python3
"""Independent verifier for the v205 RS part (rs_tunnelipv6.jsonl,
profiles P735-P740): zero prompt overlap vs every prior file and
holdout-v205, and every verdict re-evaluated from prompt text by
verify_v205_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v205_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v205" / "rs_tunnelipv6.jsonl")
    others = other_prompts(
        exclude_names={"train_v205_additions.jsonl",
                       "dev_v205_additions.jsonl"},
        exclude_part_dirs={"parts_v205"})
    return check_rs_records(records, "rs_v205", others,
                            {"P735", "P736", "P737", "P738", "P739",
                             "P740"})


if __name__ == "__main__":
    raise SystemExit(main())
