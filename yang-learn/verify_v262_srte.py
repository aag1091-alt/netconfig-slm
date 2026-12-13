#!/usr/bin/env python3
"""Independent verification of the v262 SR/TE batch (fresh checker).

Checks parts_v262/srte_multilinkipv6.jsonl: zero prompt overlap
vs all prior files, holdout-v262 AND the v262 IV part; no holdout
reservation (interface name name 24) in any record; yangson validity of
every on-disk before/after file; independent apply-check
(fresh applier in verify_v262_common).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_v262_common import (CORPUS, check_records, load_jsonl,
                               prior_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v262" / "srte_multilinkipv6.jsonl")
    if not records:
        print("no srte_multilinkipv6 part records found")
        return 1
    for r in records:
        blob = r["prompt"] + r["completion"]
        for marker in ('"name": 24',):
            if marker in blob:
                print(f"ERROR {r['id']}: uses holdout marker "
                      f"{marker}")
                return 1
    prior = prior_prompts({"train_v262_additions.jsonl",
                           "dev_v262_additions.jsonl"})
    iv_part = {r["prompt"] for r in load_jsonl(
        CORPUS / "parts_v262" / "iv_multilinkipv6.jsonl")}
    errors = check_records(records, "srte_multilinkipv6 part",
                           {"prior files + holdout-v262": prior,
                            "iv_multilinkipv6 part": iv_part})
    print(f"srte_multilinkipv6: {len(records)} checked, {errors} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
