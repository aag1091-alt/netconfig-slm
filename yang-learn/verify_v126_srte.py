#!/usr/bin/env python3
"""Independent verification of the v126 SR/TE batch (fresh checker).

Checks parts_v126/srte_50ospf.jsonl: zero prompt overlap
vs all prior files, holdout-v126 AND the v126 IV part; no holdout
reservation (interface name 1/0/24, quoted) in any record; yangson validity of
every on-disk before/after file; independent apply-check
(fresh applier in verify_v126_common).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_v126_common import (CORPUS, check_records, load_jsonl,
                               prior_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v126" / "srte_50ospf.jsonl")
    if not records:
        print("no srte_50ospf part records found")
        return 1
    for r in records:
        blob = r["prompt"] + r["completion"]
        for marker in ('"1/0/24"',):
            if marker in blob:
                print(f"ERROR {r['id']}: uses holdout marker "
                      f"{marker}")
                return 1
    prior = prior_prompts({"train_v126_additions.jsonl",
                           "dev_v126_additions.jsonl"})
    iv_part = {r["prompt"] for r in load_jsonl(
        CORPUS / "parts_v126" / "iv_50ospf.jsonl")}
    errors = check_records(records, "srte_50ospf part",
                           {"prior files + holdout-v126": prior,
                            "iv_50ospf part": iv_part})
    print(f"srte_50ospf: {len(records)} checked, {errors} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
