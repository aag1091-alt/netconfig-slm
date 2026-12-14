#!/usr/bin/env python3
"""Independent verification of the v276 SR/TE batch (fresh checker).

Checks parts_v276/srte_lispsub.jsonl: zero prompt overlap
vs all prior files, holdout-v276 AND the v276 IV part; no holdout
reservation (interface name "24.1") in any record; yangson validity of
every on-disk before/after file; independent apply-check
(fresh applier in verify_v276_common).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_v276_common import (CORPUS, check_records, load_jsonl,
                               prior_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v276" / "srte_lispsub.jsonl")
    if not records:
        print("no srte_lispsub part records found")
        return 1
    for r in records:
        blob = r["prompt"] + r["completion"]
        for marker in ('"name": "24.1"',):
            if marker in blob:
                print(f"ERROR {r['id']}: uses holdout marker "
                      f"{marker}")
                return 1
    prior = prior_prompts({"train_v276_additions.jsonl",
                           "dev_v276_additions.jsonl"})
    iv_part = {r["prompt"] for r in load_jsonl(
        CORPUS / "parts_v276" / "iv_lispsub.jsonl")}
    errors = check_records(records, "srte_lispsub part",
                           {"prior files + holdout-v276": prior,
                            "iv_lispsub part": iv_part})
    print(f"srte_lispsub: {len(records)} checked, {errors} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
