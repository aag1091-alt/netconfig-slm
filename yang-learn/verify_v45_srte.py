#!/usr/bin/env python3
"""Independent verification of the v45 SR/TE batch (fresh checker).

Checks parts_v45/srte_lisp_rest.jsonl: zero prompt overlap vs
all prior files, holdout-v45 AND the v45 IV part; no holdout
marker (RES45 / 10.98.) in any record; yangson validity of every
on-disk before/after file; independent apply-check (fresh
applier in verify_v45_common).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_v45_common import (CORPUS, check_records, load_jsonl,
                               prior_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v45" / "srte_lisp_rest.jsonl")
    if not records:
        print("no srte_lisp_rest part records found")
        return 1
    for r in records:
        blob = r["prompt"] + r["completion"]
        for marker in ("RES45", "10.98."):
            if marker in blob:
                print(f"ERROR {r['id']}: uses holdout marker "
                      f"{marker}")
                return 1
    prior = prior_prompts({"train_v45_additions.jsonl",
                           "dev_v45_additions.jsonl"})
    iv_part = {r["prompt"] for r in load_jsonl(
        CORPUS / "parts_v45" / "iv_lisp_rest.jsonl")}
    errors = check_records(records, "srte_lisp_rest part",
                           {"prior files + holdout-v45": prior,
                            "iv_lisp_rest part": iv_part})
    print(f"srte_lisp_rest: {len(records)} checked, {errors} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
