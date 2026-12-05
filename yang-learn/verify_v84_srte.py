#!/usr/bin/env python3
"""Independent verification of the v84 SR/TE batch (fresh checker).

Checks parts_v84/srte_sliu.jsonl: zero prompt overlap
vs all prior files, holdout-v84 AND the v84 IV part; no holdout
marker (HOLD84) in any record; yangson validity of
every on-disk before/after file; independent apply-check
(fresh applier in verify_v84_common).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_v84_common import (CORPUS, check_records, load_jsonl,
                               prior_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v84" / "srte_sliu.jsonl")
    if not records:
        print("no srte_sliu part records found")
        return 1
    for r in records:
        blob = r["prompt"] + r["completion"]
        for marker in ("HOLD84",):
            if marker in blob:
                print(f"ERROR {r['id']}: uses holdout marker "
                      f"{marker}")
                return 1
    prior = prior_prompts({"train_v84_additions.jsonl",
                           "dev_v84_additions.jsonl"})
    iv_part = {r["prompt"] for r in load_jsonl(
        CORPUS / "parts_v84" / "iv_sliu.jsonl")}
    errors = check_records(records, "srte_sliu part",
                           {"prior files + holdout-v84": prior,
                            "iv_sliu part": iv_part})
    print(f"srte_sliu: {len(records)} checked, {errors} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
