#!/usr/bin/env python3
"""Independent verification of the v216 SR/TE batch (fresh checker).

Checks parts_v216/srte_vlan.jsonl: zero prompt overlap
vs all prior files, holdout-v216 AND the v216 IV part; no holdout
reservation (interface name 24) in any record; yangson validity of
every on-disk before/after file; independent apply-check
(fresh applier in verify_v216_common).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_v216_common import (CORPUS, check_records, load_jsonl,
                               prior_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v216" / "srte_vlan.jsonl")
    if not records:
        print("no srte_vlan part records found")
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
    iv_part = {r["prompt"] for r in load_jsonl(
        CORPUS / "parts_v216" / "iv_vlan.jsonl")}
    errors = check_records(records, "srte_vlan part",
                           {"prior files + holdout-v216": prior,
                            "iv_vlan part": iv_part})
    print(f"srte_vlan: {len(records)} checked, {errors} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
