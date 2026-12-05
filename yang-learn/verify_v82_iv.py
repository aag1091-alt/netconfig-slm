#!/usr/bin/env python3
"""Independent verification of the v82 IV batch (fresh checker).

Checks parts_v82/iv_clk.jsonl: zero prompt overlap vs
all prior files AND holdout-v82; no holdout marker (HOLD82) in
any record; yangson re-validation of every on-disk instance
file against the intended verdict (+ expected node in the
rejection detail).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_v82_common import (CORPUS, check_records, load_jsonl,
                               prior_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v82" / "iv_clk.jsonl")
    if not records:
        print("no iv_clk part records found")
        return 1
    for r in records:
        blob = r["prompt"] + r["completion"]
        for marker in ("HOLD82",):
            if marker in blob:
                print(f"ERROR {r['id']}: uses holdout marker "
                      f"{marker}")
                return 1
    prior = prior_prompts({"train_v82_additions.jsonl",
                           "dev_v82_additions.jsonl"})
    errors = check_records(records, "iv_clk part",
                           {"prior files + holdout-v82": prior})
    print(f"iv_clk: {len(records)} checked, {errors} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
