#!/usr/bin/env python3
"""Independent verification of the v258 SR/TE batch (fresh checker).

Checks parts_v258/srte_multilink.jsonl: zero prompt overlap
vs all prior files, holdout-v258 AND the v258 IV part; no holdout
reservation (interface name name 24) in any record; yangson validity of
every on-disk before/after file; independent apply-check
(fresh applier in verify_v258_common).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_v258_common import (CORPUS, check_records, load_jsonl,
                               prior_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v258" / "srte_multilink.jsonl")
    if not records:
        print("no srte_multilink part records found")
        return 1
    for r in records:
        blob = r["prompt"] + r["completion"]
        for marker in ('"name": 24',):
            if marker in blob:
                print(f"ERROR {r['id']}: uses holdout marker "
                      f"{marker}")
                return 1
    prior = prior_prompts({"train_v258_additions.jsonl",
                           "dev_v258_additions.jsonl"})
    iv_part = {r["prompt"] for r in load_jsonl(
        CORPUS / "parts_v258" / "iv_multilink.jsonl")}
    errors = check_records(records, "srte_multilink part",
                           {"prior files + holdout-v258": prior,
                            "iv_multilink part": iv_part})
    print(f"srte_multilink: {len(records)} checked, {errors} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
