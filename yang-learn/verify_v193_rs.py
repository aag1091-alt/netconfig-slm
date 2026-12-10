#!/usr/bin/env python3
"""Independent verifier for the v193 RS part (rs_portchannelip.jsonl,
profiles P687-P692): zero prompt overlap vs every prior file and
holdout-v193, and every verdict re-evaluated from prompt text by
verify_v193_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v193_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v193" / "rs_portchannelip.jsonl")
    others = other_prompts(
        exclude_names={"train_v193_additions.jsonl",
                       "dev_v193_additions.jsonl"},
        exclude_part_dirs={"parts_v193"})
    return check_rs_records(records, "rs_v193", others,
                            {"P687", "P688", "P689", "P690", "P691",
                             "P692"})


if __name__ == "__main__":
    raise SystemExit(main())
