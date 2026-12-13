#!/usr/bin/env python3
"""Independent verification of the v264 SR/TE batch (fresh checker).

Checks parts_v264/srte_vif.jsonl: zero prompt overlap
vs all prior files, holdout-v264 AND the v264 IV part; no holdout
reservation (interface name name 24) in any record; yangson validity of
every on-disk before/after file; independent apply-check
(fresh applier in verify_v264_common).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_v264_common import (CORPUS, check_records, load_jsonl,
                               prior_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v264" / "srte_vif.jsonl")
    if not records:
        print("no srte_vif part records found")
        return 1
    for r in records:
        blob = r["prompt"] + r["completion"]
        for marker in ('"name": 24',):
            if marker in blob:
                print(f"ERROR {r['id']}: uses holdout marker "
                      f"{marker}")
                return 1
    prior = prior_prompts({"train_v264_additions.jsonl",
                           "dev_v264_additions.jsonl"})
    iv_part = {r["prompt"] for r in load_jsonl(
        CORPUS / "parts_v264" / "iv_vif.jsonl")}
    errors = check_records(records, "srte_vif part",
                           {"prior files + holdout-v264": prior,
                            "iv_vif part": iv_part})
    print(f"srte_vif: {len(records)} checked, {errors} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
