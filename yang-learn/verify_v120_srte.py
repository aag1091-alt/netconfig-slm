#!/usr/bin/env python3
"""Independent verification of the v120 SR/TE batch (fresh checker).

Checks parts_v120/srte_fip.jsonl: zero prompt overlap
vs all prior files, holdout-v120 AND the v120 IV part; no holdout
reservation (interface name 1/0/24, quoted) in any record; yangson validity of
every on-disk before/after file; independent apply-check
(fresh applier in verify_v120_common).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_v120_common import (CORPUS, check_records, load_jsonl,
                               prior_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v120" / "srte_fip.jsonl")
    if not records:
        print("no srte_fip part records found")
        return 1
    for r in records:
        blob = r["prompt"] + r["completion"]
        for marker in ('"1/0/24"',):
            if marker in blob:
                print(f"ERROR {r['id']}: uses holdout marker "
                      f"{marker}")
                return 1
    prior = prior_prompts({"train_v120_additions.jsonl",
                           "dev_v120_additions.jsonl"})
    iv_part = {r["prompt"] for r in load_jsonl(
        CORPUS / "parts_v120" / "iv_fip.jsonl")}
    errors = check_records(records, "srte_fip part",
                           {"prior files + holdout-v120": prior,
                            "iv_fip part": iv_part})
    print(f"srte_fip: {len(records)} checked, {errors} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
