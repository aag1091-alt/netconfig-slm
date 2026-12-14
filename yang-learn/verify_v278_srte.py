#!/usr/bin/env python3
"""Independent verification of the v278 SR/TE batch (fresh checker).

Checks parts_v278/srte_atmacrsub.jsonl: zero prompt overlap
vs all prior files, holdout-v278 AND the v278 IV part; no holdout
reservation (interface name "9.9/9/9/9") in any record; yangson validity of
every on-disk before/after file; independent apply-check
(fresh applier in verify_v278_common).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_v278_common import (CORPUS, check_records, load_jsonl,
                               prior_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v278" / "srte_atmacrsub.jsonl")
    if not records:
        print("no srte_atmacrsub part records found")
        return 1
    for r in records:
        blob = r["prompt"] + r["completion"]
        for marker in ('"name": "9.9/9/9/9"',):
            if marker in blob:
                print(f"ERROR {r['id']}: uses holdout marker "
                      f"{marker}")
                return 1
    prior = prior_prompts({"train_v278_additions.jsonl",
                           "dev_v278_additions.jsonl"})
    iv_part = {r["prompt"] for r in load_jsonl(
        CORPUS / "parts_v278" / "iv_atmacrsub.jsonl")}
    errors = check_records(records, "srte_atmacrsub part",
                           {"prior files + holdout-v278": prior,
                            "iv_atmacrsub part": iv_part})
    print(f"srte_atmacrsub: {len(records)} checked, {errors} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
