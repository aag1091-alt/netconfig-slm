#!/usr/bin/env python3
"""Independent verification of the v120 IV batch (fresh checker).

Checks parts_v120/iv_fip.jsonl: zero prompt overlap vs
all prior files AND holdout-v120; no holdout reservation
(interface name 1/0/24, quoted) in
any record; yangson re-validation of every on-disk instance
file against the intended verdict (+ expected node in the
rejection detail).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_v120_common import (CORPUS, check_records, load_jsonl,
                               prior_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v120" / "iv_fip.jsonl")
    if not records:
        print("no iv_fip part records found")
        return 1
    for r in records:
        blob = r["prompt"] + r["completion"]
        for marker in ('"1/0/24"',):
            if marker in blob:
                print(f"ERROR {r['id']}: uses holdout marker "
                      f"{marker}")
                return 1
    prior = prior_prompts({"train_v120_additions.jsonl",
                           "dev_v120_additions.jsonl"})
    errors = check_records(records, "iv_fip part",
                           {"prior files + holdout-v120": prior})
    print(f"iv_fip: {len(records)} checked, {errors} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
