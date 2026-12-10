#!/usr/bin/env python3
"""Independent verifier for the v195 RS part (rs_portchannelipv6.jsonl,
profiles P695-P700): zero prompt overlap vs every prior file and
holdout-v195, and every verdict re-evaluated from prompt text by
verify_v195_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v195_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v195" / "rs_portchannelipv6.jsonl")
    others = other_prompts(
        exclude_names={"train_v195_additions.jsonl",
                       "dev_v195_additions.jsonl"},
        exclude_part_dirs={"parts_v195"})
    return check_rs_records(records, "rs_v195", others,
                            {"P695", "P696", "P697", "P698", "P699",
                             "P700"})


if __name__ == "__main__":
    raise SystemExit(main())
