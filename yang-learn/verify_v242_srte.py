#!/usr/bin/env python3
"""Independent verification of the v242 SR/TE batch (fresh checker).

Checks parts_v242/srte_ucse.jsonl: zero prompt overlap
vs all prior files, holdout-v242 AND the v242 IV part; no holdout
reservation (interface name 1/0/24) in any record; yangson validity of
every on-disk before/after file; independent apply-check
(fresh applier in verify_v242_common).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_v242_common import (CORPUS, check_records, load_jsonl,
                               prior_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v242" / "srte_ucse.jsonl")
    if not records:
        print("no srte_ucse part records found")
        return 1
    for r in records:
        blob = r["prompt"] + r["completion"]
        for marker in ('"1/0/24"',):
            if marker in blob:
                print(f"ERROR {r['id']}: uses holdout marker "
                      f"{marker}")
                return 1
    prior = prior_prompts({"train_v242_additions.jsonl",
                           "dev_v242_additions.jsonl"})
    iv_part = {r["prompt"] for r in load_jsonl(
        CORPUS / "parts_v242" / "iv_ucse.jsonl")}
    errors = check_records(records, "srte_ucse part",
                           {"prior files + holdout-v242": prior,
                            "iv_ucse part": iv_part})
    print(f"srte_ucse: {len(records)} checked, {errors} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
