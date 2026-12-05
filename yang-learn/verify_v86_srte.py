#!/usr/bin/env python3
"""Independent verification of the v86 SR/TE batch (fresh checker).

Checks parts_v86/srte_sys.jsonl: zero prompt overlap
vs all prior files, holdout-v86 AND the v86 IV part; no holdout
marker (HOLD86) in any record; yangson validity of
every on-disk before/after file; independent apply-check
(fresh applier in verify_v86_common).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_v86_common import (CORPUS, check_records, load_jsonl,
                               prior_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v86" / "srte_sys.jsonl")
    if not records:
        print("no srte_sys part records found")
        return 1
    for r in records:
        blob = r["prompt"] + r["completion"]
        for marker in ("HOLD86",):
            if marker in blob:
                print(f"ERROR {r['id']}: uses holdout marker "
                      f"{marker}")
                return 1
    prior = prior_prompts({"train_v86_additions.jsonl",
                           "dev_v86_additions.jsonl"})
    iv_part = {r["prompt"] for r in load_jsonl(
        CORPUS / "parts_v86" / "iv_sys.jsonl")}
    errors = check_records(records, "srte_sys part",
                           {"prior files + holdout-v86": prior,
                            "iv_sys part": iv_part})
    print(f"srte_sys: {len(records)} checked, {errors} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
