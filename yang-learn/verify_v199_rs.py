#!/usr/bin/env python3
"""Independent verifier for the v199 RS part (rs_tunnelospf.jsonl,
profiles P711-P716): zero prompt overlap vs every prior file and
holdout-v199, and every verdict re-evaluated from prompt text by
verify_v199_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v199_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v199" / "rs_tunnelospf.jsonl")
    others = other_prompts(
        exclude_names={"train_v199_additions.jsonl",
                       "dev_v199_additions.jsonl"},
        exclude_part_dirs={"parts_v199"})
    return check_rs_records(records, "rs_v199", others,
                            {"P711", "P712", "P713", "P714", "P715",
                             "P716"})


if __name__ == "__main__":
    raise SystemExit(main())
