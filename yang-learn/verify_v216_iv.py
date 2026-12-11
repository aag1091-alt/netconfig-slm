#!/usr/bin/env python3
"""Independent verification of the v216 IV batch (fresh checker).

Checks parts_v216/iv_vlan.jsonl: zero prompt overlap vs
all prior files AND holdout-v216; no holdout reservation
(interface name 24, rendered "name": 24) in
any record; yangson re-validation of every on-disk instance
file against the intended verdict (+ expected node in the
rejection detail).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_v216_common import (CORPUS, check_records, load_jsonl,
                               prior_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v216" / "iv_vlan.jsonl")
    if not records:
        print("no iv_vlan part records found")
        return 1
    for r in records:
        blob = r["prompt"] + r["completion"]
        for marker in ('"name": 24',):
            if marker in blob:
                print(f"ERROR {r['id']}: uses holdout marker "
                      f"{marker}")
                return 1
    prior = prior_prompts({"train_v216_additions.jsonl",
                           "dev_v216_additions.jsonl"})
    errors = check_records(records, "iv_vlan part",
                           {"prior files + holdout-v216": prior})
    print(f"iv_vlan: {len(records)} checked, {errors} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
