#!/usr/bin/env python3
"""Independent verification of the v154 SR/TE batch (fresh checker).

Checks parts_v154/srte_fe.jsonl: zero prompt overlap
vs all prior files, holdout-v154 AND the v154 IV part; no holdout
reservation (interface name 1/0/24, quoted) in any record; yangson validity of
every on-disk before/after file; independent apply-check
(fresh applier in verify_v154_common).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_v154_common import (CORPUS, check_records, load_jsonl,
                               prior_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v154" / "srte_fe.jsonl")
    if not records:
        print("no srte_fe part records found")
        return 1
    for r in records:
        blob = r["prompt"] + r["completion"]
        for marker in ('"1/0/24"',):
            if marker in blob:
                print(f"ERROR {r['id']}: uses holdout marker "
                      f"{marker}")
                return 1
    prior = prior_prompts({"train_v154_additions.jsonl",
                           "dev_v154_additions.jsonl"})
    iv_part = {r["prompt"] for r in load_jsonl(
        CORPUS / "parts_v154" / "iv_fe.jsonl")}
    errors = check_records(records, "srte_fe part",
                           {"prior files + holdout-v154": prior,
                            "iv_fe part": iv_part})
    print(f"srte_fe: {len(records)} checked, {errors} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
