#!/usr/bin/env python3
"""Independent verification of the v146 SR/TE batch (fresh checker).

Checks parts_v146/srte_400ospf.jsonl: zero prompt overlap
vs all prior files, holdout-v146 AND the v146 IV part; no holdout
reservation (interface name 1/0/24, quoted) in any record; yangson validity of
every on-disk before/after file; independent apply-check
(fresh applier in verify_v146_common).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_v146_common import (CORPUS, check_records, load_jsonl,
                               prior_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v146" / "srte_400ospf.jsonl")
    if not records:
        print("no srte_400ospf part records found")
        return 1
    for r in records:
        blob = r["prompt"] + r["completion"]
        for marker in ('"1/0/24"',):
            if marker in blob:
                print(f"ERROR {r['id']}: uses holdout marker "
                      f"{marker}")
                return 1
    prior = prior_prompts({"train_v146_additions.jsonl",
                           "dev_v146_additions.jsonl"})
    iv_part = {r["prompt"] for r in load_jsonl(
        CORPUS / "parts_v146" / "iv_400ospf.jsonl")}
    errors = check_records(records, "srte_400ospf part",
                           {"prior files + holdout-v146": prior,
                            "iv_400ospf part": iv_part})
    print(f"srte_400ospf: {len(records)} checked, {errors} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
