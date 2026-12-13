#!/usr/bin/env python3
"""Independent verification of the v254 SR/TE batch (fresh checker).

Checks parts_v254/srte_lispisis.jsonl: zero prompt overlap
vs all prior files, holdout-v254 AND the v254 IV part; no holdout
reservation (interface name name 24) in any record; yangson validity of
every on-disk before/after file; independent apply-check
(fresh applier in verify_v254_common).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_v254_common import (CORPUS, check_records, load_jsonl,
                               prior_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v254" / "srte_lispisis.jsonl")
    if not records:
        print("no srte_lispisis part records found")
        return 1
    for r in records:
        blob = r["prompt"] + r["completion"]
        for marker in ('"name": 24',):
            if marker in blob:
                print(f"ERROR {r['id']}: uses holdout marker "
                      f"{marker}")
                return 1
    prior = prior_prompts({"train_v254_additions.jsonl",
                           "dev_v254_additions.jsonl"})
    iv_part = {r["prompt"] for r in load_jsonl(
        CORPUS / "parts_v254" / "iv_lispisis.jsonl")}
    errors = check_records(records, "srte_lispisis part",
                           {"prior files + holdout-v254": prior,
                            "iv_lispisis part": iv_part})
    print(f"srte_lispisis: {len(records)} checked, {errors} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
