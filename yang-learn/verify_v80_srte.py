#!/usr/bin/env python3
"""Independent verification of the v80 SR/TE batch (fresh checker).

Checks parts_v80/srte_rla.jsonl: zero prompt overlap
vs all prior files, holdout-v80 AND the v80 IV part; no holdout
marker (HOLD80) in any record; yangson validity of
every on-disk before/after file; independent apply-check
(fresh applier in verify_v80_common).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_v80_common import (CORPUS, check_records, load_jsonl,
                               prior_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v80" / "srte_rla.jsonl")
    if not records:
        print("no srte_rla part records found")
        return 1
    for r in records:
        blob = r["prompt"] + r["completion"]
        for marker in ("HOLD80",):
            if marker in blob:
                print(f"ERROR {r['id']}: uses holdout marker "
                      f"{marker}")
                return 1
    prior = prior_prompts({"train_v80_additions.jsonl",
                           "dev_v80_additions.jsonl"})
    iv_part = {r["prompt"] for r in load_jsonl(
        CORPUS / "parts_v80" / "iv_rla.jsonl")}
    errors = check_records(records, "srte_rla part",
                           {"prior files + holdout-v80": prior,
                            "iv_rla part": iv_part})
    print(f"srte_rla: {len(records)} checked, {errors} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
