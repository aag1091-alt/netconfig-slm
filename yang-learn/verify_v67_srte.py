#!/usr/bin/env python3
"""Independent verification of the v67 SR/TE batch (fresh checker).

Checks parts_v67/srte_segrout.jsonl: zero prompt overlap
vs all prior files, holdout-v67 AND the v67 IV part; no holdout
marker (HOLD67) in any record; yangson validity of
every on-disk before/after file; independent apply-check
(fresh applier in verify_v67_common).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_v67_common import (CORPUS, check_records, load_jsonl,
                               prior_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v67" / "srte_segrout.jsonl")
    if not records:
        print("no srte_segrout part records found")
        return 1
    for r in records:
        blob = r["prompt"] + r["completion"]
        for marker in ("HOLD67",):
            if marker in blob:
                print(f"ERROR {r['id']}: uses holdout marker "
                      f"{marker}")
                return 1
    prior = prior_prompts({"train_v67_additions.jsonl",
                           "dev_v67_additions.jsonl"})
    iv_part = {r["prompt"] for r in load_jsonl(
        CORPUS / "parts_v67" / "iv_segrout.jsonl")}
    errors = check_records(records, "srte_segrout part",
                           {"prior files + holdout-v67": prior,
                            "iv_segrout part": iv_part})
    print(f"srte_segrout: {len(records)} checked, {errors} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
