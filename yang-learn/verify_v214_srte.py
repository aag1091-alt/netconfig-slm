#!/usr/bin/env python3
"""Independent verification of the v214 SR/TE batch (fresh checker).

Checks parts_v214/srte_virtualtemplateipv6.jsonl: zero prompt overlap
vs all prior files, holdout-v214 AND the v214 IV part; no holdout
reservation (interface name 24) in any record; yangson validity of
every on-disk before/after file; independent apply-check
(fresh applier in verify_v214_common).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_v214_common import (CORPUS, check_records, load_jsonl,
                               prior_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v214" / "srte_virtualtemplateipv6.jsonl")
    if not records:
        print("no srte_virtualtemplateipv6 part records found")
        return 1
    for r in records:
        blob = r["prompt"] + r["completion"]
        for marker in ('"name": 24',):
            if marker in blob:
                print(f"ERROR {r['id']}: uses holdout marker "
                      f"{marker}")
                return 1
    prior = prior_prompts({"train_v214_additions.jsonl",
                           "dev_v214_additions.jsonl"})
    iv_part = {r["prompt"] for r in load_jsonl(
        CORPUS / "parts_v214" / "iv_virtualtemplateipv6.jsonl")}
    errors = check_records(records, "srte_virtualtemplateipv6 part",
                           {"prior files + holdout-v214": prior,
                            "iv_virtualtemplateipv6 part": iv_part})
    print(f"srte_virtualtemplateipv6: {len(records)} checked, {errors} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
