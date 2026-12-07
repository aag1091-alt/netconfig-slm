#!/usr/bin/env python3
"""Independent verifier for the v139 RS part (rs_200isis.jsonl,
profiles P471-P476): zero prompt overlap vs every prior file and
holdout-v139, and every verdict re-evaluated from prompt text by
verify_v139_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v139_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v139" / "rs_200isis.jsonl")
    others = other_prompts(
        exclude_names={"train_v139_additions.jsonl",
                       "dev_v139_additions.jsonl"},
        exclude_part_dirs={"parts_v139"})
    return check_rs_records(records, "rs_v139", others,
                            {"P471", "P472", "P473", "P474", "P475",
                             "P476"})


if __name__ == "__main__":
    raise SystemExit(main())
