#!/usr/bin/env python3
"""Independent verification of the v264 IV batch (fresh checker).

Checks parts_v264/iv_vif.jsonl: zero prompt overlap vs
all prior files AND holdout-v264; no holdout reservation
(interface name name 24) in
any record; yangson re-validation of every on-disk instance
file against the intended verdict (+ expected node in the
rejection detail).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_v264_common import (CORPUS, check_records, load_jsonl,
                               prior_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v264" / "iv_vif.jsonl")
    if not records:
        print("no iv_vif part records found")
        return 1
    for r in records:
        blob = r["prompt"] + r["completion"]
        for marker in ('"name": 24',):
            if marker in blob:
                print(f"ERROR {r['id']}: uses holdout marker "
                      f"{marker}")
                return 1
    prior = prior_prompts({"train_v264_additions.jsonl",
                           "dev_v264_additions.jsonl"})
    errors = check_records(records, "iv_vif part",
                           {"prior files + holdout-v264": prior})
    print(f"iv_vif: {len(records)} checked, {errors} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
