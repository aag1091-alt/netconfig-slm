#!/usr/bin/env python3
"""Independent verification of the v90 SR/TE batch (fresh checker).

Checks parts_v90/srte_tail.jsonl: zero prompt overlap
vs all prior files, holdout-v90 AND the v90 IV part; no holdout
marker (HOLD90) in any record; yangson validity of
every on-disk before/after file; independent apply-check
(fresh applier in verify_v90_common).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_v90_common import (CORPUS, check_records, load_jsonl,
                               prior_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v90" / "srte_tail.jsonl")
    if not records:
        print("no srte_tail part records found")
        return 1
    for r in records:
        blob = r["prompt"] + r["completion"]
        for marker in ("HOLD90",):
            if marker in blob:
                print(f"ERROR {r['id']}: uses holdout marker "
                      f"{marker}")
                return 1
    prior = prior_prompts({"train_v90_additions.jsonl",
                           "dev_v90_additions.jsonl"})
    iv_part = {r["prompt"] for r in load_jsonl(
        CORPUS / "parts_v90" / "iv_tail.jsonl")}
    errors = check_records(records, "srte_tail part",
                           {"prior files + holdout-v90": prior,
                            "iv_tail part": iv_part})
    print(f"srte_tail: {len(records)} checked, {errors} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
