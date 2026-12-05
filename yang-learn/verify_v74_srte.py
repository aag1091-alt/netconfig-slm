#!/usr/bin/env python3
"""Independent verification of the v74 SR/TE batch (fresh checker).

Checks parts_v74/srte_radtac.jsonl: zero prompt overlap
vs all prior files, holdout-v74 AND the v74 IV part; no holdout
marker (HOLD74) in any record; yangson validity of
every on-disk before/after file; independent apply-check
(fresh applier in verify_v74_common).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_v74_common import (CORPUS, check_records, load_jsonl,
                               prior_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v74" / "srte_radtac.jsonl")
    if not records:
        print("no srte_radtac part records found")
        return 1
    for r in records:
        blob = r["prompt"] + r["completion"]
        for marker in ("HOLD74",):
            if marker in blob:
                print(f"ERROR {r['id']}: uses holdout marker "
                      f"{marker}")
                return 1
    prior = prior_prompts({"train_v74_additions.jsonl",
                           "dev_v74_additions.jsonl"})
    iv_part = {r["prompt"] for r in load_jsonl(
        CORPUS / "parts_v74" / "iv_radtac.jsonl")}
    errors = check_records(records, "srte_radtac part",
                           {"prior files + holdout-v74": prior,
                            "iv_radtac part": iv_part})
    print(f"srte_radtac: {len(records)} checked, {errors} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
