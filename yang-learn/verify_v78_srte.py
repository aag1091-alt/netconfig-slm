#!/usr/bin/env python3
"""Independent verification of the v78 SR/TE batch (fresh checker).

Checks parts_v78/srte_dhr.jsonl: zero prompt overlap
vs all prior files, holdout-v78 AND the v78 IV part; no holdout
marker (HOLD78) in any record; yangson validity of
every on-disk before/after file; independent apply-check
(fresh applier in verify_v78_common).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_v78_common import (CORPUS, check_records, load_jsonl,
                               prior_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v78" / "srte_dhr.jsonl")
    if not records:
        print("no srte_dhr part records found")
        return 1
    for r in records:
        blob = r["prompt"] + r["completion"]
        for marker in ("HOLD78",):
            if marker in blob:
                print(f"ERROR {r['id']}: uses holdout marker "
                      f"{marker}")
                return 1
    prior = prior_prompts({"train_v78_additions.jsonl",
                           "dev_v78_additions.jsonl"})
    iv_part = {r["prompt"] for r in load_jsonl(
        CORPUS / "parts_v78" / "iv_dhr.jsonl")}
    errors = check_records(records, "srte_dhr part",
                           {"prior files + holdout-v78": prior,
                            "iv_dhr part": iv_part})
    print(f"srte_dhr: {len(records)} checked, {errors} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
