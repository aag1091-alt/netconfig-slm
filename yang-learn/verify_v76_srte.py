#!/usr/bin/env python3
"""Independent verification of the v76 SR/TE batch (fresh checker).

Checks parts_v76/srte_vdtc.jsonl: zero prompt overlap
vs all prior files, holdout-v76 AND the v76 IV part; no holdout
marker (HOLD76) in any record; yangson validity of
every on-disk before/after file; independent apply-check
(fresh applier in verify_v76_common).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_v76_common import (CORPUS, check_records, load_jsonl,
                               prior_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v76" / "srte_vdtc.jsonl")
    if not records:
        print("no srte_vdtc part records found")
        return 1
    for r in records:
        blob = r["prompt"] + r["completion"]
        for marker in ("HOLD76",):
            if marker in blob:
                print(f"ERROR {r['id']}: uses holdout marker "
                      f"{marker}")
                return 1
    prior = prior_prompts({"train_v76_additions.jsonl",
                           "dev_v76_additions.jsonl"})
    iv_part = {r["prompt"] for r in load_jsonl(
        CORPUS / "parts_v76" / "iv_vdtc.jsonl")}
    errors = check_records(records, "srte_vdtc part",
                           {"prior files + holdout-v76": prior,
                            "iv_vdtc part": iv_part})
    print(f"srte_vdtc: {len(records)} checked, {errors} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
