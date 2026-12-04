#!/usr/bin/env python3
"""Independent verification of the v65 SR/TE batch (fresh checker).

Checks parts_v65/srte_mpls.jsonl: zero prompt overlap
vs all prior files, holdout-v65 AND the v65 IV part; no holdout
marker (HOLD65) in any record; yangson validity of
every on-disk before/after file; independent apply-check
(fresh applier in verify_v65_common).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_v65_common import (CORPUS, check_records, load_jsonl,
                               prior_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v65" / "srte_mpls.jsonl")
    if not records:
        print("no srte_mpls part records found")
        return 1
    for r in records:
        blob = r["prompt"] + r["completion"]
        for marker in ("HOLD65",):
            if marker in blob:
                print(f"ERROR {r['id']}: uses holdout marker "
                      f"{marker}")
                return 1
    prior = prior_prompts({"train_v65_additions.jsonl",
                           "dev_v65_additions.jsonl"})
    iv_part = {r["prompt"] for r in load_jsonl(
        CORPUS / "parts_v65" / "iv_mpls.jsonl")}
    errors = check_records(records, "srte_mpls part",
                           {"prior files + holdout-v65": prior,
                            "iv_mpls part": iv_part})
    print(f"srte_mpls: {len(records)} checked, {errors} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
