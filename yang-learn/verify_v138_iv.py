#!/usr/bin/env python3
"""Independent verification of the v138 IV batch (fresh checker).

Checks parts_v138/iv_200isis.jsonl: zero prompt overlap vs
all prior files AND holdout-v138; no holdout reservation
(interface name 1/0/24, quoted) in
any record; yangson re-validation of every on-disk instance
file against the intended verdict (+ expected node in the
rejection detail).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_v138_common import (CORPUS, check_records, load_jsonl,
                               prior_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v138" / "iv_200isis.jsonl")
    if not records:
        print("no iv_200isis part records found")
        return 1
    for r in records:
        blob = r["prompt"] + r["completion"]
        for marker in ('"1/0/24"',):
            if marker in blob:
                print(f"ERROR {r['id']}: uses holdout marker "
                      f"{marker}")
                return 1
    prior = prior_prompts({"train_v138_additions.jsonl",
                           "dev_v138_additions.jsonl"})
    errors = check_records(records, "iv_200isis part",
                           {"prior files + holdout-v138": prior})
    print(f"iv_200isis: {len(records)} checked, {errors} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
