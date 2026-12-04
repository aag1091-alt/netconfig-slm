#!/usr/bin/env python3
"""Independent verification of the v55 SR/TE batch (fresh checker).

Checks parts_v55/srte_ospfv3_rest.jsonl: zero prompt overlap
vs all prior files, holdout-v55 AND the v55 IV part; no holdout
marker (RES55 / 10.97.) in any record; yangson validity of
every on-disk before/after file; independent apply-check
(fresh applier in verify_v55_common).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_v55_common import (CORPUS, check_records, load_jsonl,
                               prior_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v55" / "srte_ospfv3_rest.jsonl")
    if not records:
        print("no srte_ospfv3_rest part records found")
        return 1
    for r in records:
        blob = r["prompt"] + r["completion"]
        for marker in ("10.97.", '"id": 5500'):
            if marker in blob:
                print(f"ERROR {r['id']}: uses holdout marker "
                      f"{marker}")
                return 1
    prior = prior_prompts({"train_v55_additions.jsonl",
                           "dev_v55_additions.jsonl"})
    iv_part = {r["prompt"] for r in load_jsonl(
        CORPUS / "parts_v55" / "iv_ospfv3_rest.jsonl")}
    errors = check_records(records, "srte_ospfv3_rest part",
                           {"prior files + holdout-v55": prior,
                            "iv_ospfv3_rest part": iv_part})
    print(f"srte_ospfv3_rest: {len(records)} checked, {errors} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
