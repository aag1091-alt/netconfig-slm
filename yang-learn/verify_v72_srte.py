#!/usr/bin/env python3
"""Independent verification of the v72 SR/TE batch (fresh checker).

Checks parts_v72/srte_monitor.jsonl: zero prompt overlap
vs all prior files, holdout-v72 AND the v72 IV part; no holdout
marker (HOLD72) in any record; yangson validity of
every on-disk before/after file; independent apply-check
(fresh applier in verify_v72_common).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_v72_common import (CORPUS, check_records, load_jsonl,
                               prior_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v72" / "srte_monitor.jsonl")
    if not records:
        print("no srte_monitor part records found")
        return 1
    for r in records:
        blob = r["prompt"] + r["completion"]
        for marker in ("HOLD72",):
            if marker in blob:
                print(f"ERROR {r['id']}: uses holdout marker "
                      f"{marker}")
                return 1
    prior = prior_prompts({"train_v72_additions.jsonl",
                           "dev_v72_additions.jsonl"})
    iv_part = {r["prompt"] for r in load_jsonl(
        CORPUS / "parts_v72" / "iv_monitor.jsonl")}
    errors = check_records(records, "srte_monitor part",
                           {"prior files + holdout-v72": prior,
                            "iv_monitor part": iv_part})
    print(f"srte_monitor: {len(records)} checked, {errors} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
