#!/usr/bin/env python3
"""Independent verification of the v222 IV batch (fresh checker).

Checks parts_v222/iv_vlanip.jsonl: zero prompt overlap vs
all prior files AND holdout-v222; no holdout reservation
(interface name 24, rendered "name": 24) in
any record; yangson re-validation of every on-disk instance
file against the intended verdict (+ expected node in the
rejection detail).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_v222_common import (CORPUS, check_records, load_jsonl,
                               prior_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v222" / "iv_vlanip.jsonl")
    if not records:
        print("no iv_vlanip part records found")
        return 1
    for r in records:
        blob = r["prompt"] + r["completion"]
        for marker in ('"name": 24',):
            if marker in blob:
                print(f"ERROR {r['id']}: uses holdout marker "
                      f"{marker}")
                return 1
    prior = prior_prompts({"train_v222_additions.jsonl",
                           "dev_v222_additions.jsonl"})
    errors = check_records(records, "iv_vlanip part",
                           {"prior files + holdout-v222": prior})
    print(f"iv_vlanip: {len(records)} checked, {errors} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
