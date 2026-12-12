#!/usr/bin/env python3
"""Independent verification of the v246 SR/TE batch (fresh checker).

Checks parts_v246/srte_serial.jsonl: zero prompt overlap
vs all prior files, holdout-v246 AND the v246 IV part; no holdout
reservation (interface name 1/0/24) in any record; yangson validity of
every on-disk before/after file; independent apply-check
(fresh applier in verify_v246_common).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_v246_common import (CORPUS, check_records, load_jsonl,
                               prior_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v246" / "srte_serial.jsonl")
    if not records:
        print("no srte_serial part records found")
        return 1
    for r in records:
        blob = r["prompt"] + r["completion"]
        for marker in ('"1/0/24"',):
            if marker in blob:
                print(f"ERROR {r['id']}: uses holdout marker "
                      f"{marker}")
                return 1
    prior = prior_prompts({"train_v246_additions.jsonl",
                           "dev_v246_additions.jsonl"})
    iv_part = {r["prompt"] for r in load_jsonl(
        CORPUS / "parts_v246" / "iv_serial.jsonl")}
    errors = check_records(records, "srte_serial part",
                           {"prior files + holdout-v246": prior,
                            "iv_serial part": iv_part})
    print(f"srte_serial: {len(records)} checked, {errors} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
