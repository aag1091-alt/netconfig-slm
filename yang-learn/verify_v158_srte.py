#!/usr/bin/env python3
"""Independent verification of the v158 SR/TE batch (fresh checker).

Checks parts_v158/srte_feisis.jsonl: zero prompt overlap
vs all prior files, holdout-v158 AND the v158 IV part; no holdout
reservation (interface name 1/0/24, quoted) in any record; yangson validity of
every on-disk before/after file; independent apply-check
(fresh applier in verify_v158_common).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_v158_common import (CORPUS, check_records, load_jsonl,
                               prior_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v158" / "srte_feisis.jsonl")
    if not records:
        print("no srte_feisis part records found")
        return 1
    for r in records:
        blob = r["prompt"] + r["completion"]
        for marker in ('"1/0/24"',):
            if marker in blob:
                print(f"ERROR {r['id']}: uses holdout marker "
                      f"{marker}")
                return 1
    prior = prior_prompts({"train_v158_additions.jsonl",
                           "dev_v158_additions.jsonl"})
    iv_part = {r["prompt"] for r in load_jsonl(
        CORPUS / "parts_v158" / "iv_feisis.jsonl")}
    errors = check_records(records, "srte_feisis part",
                           {"prior files + holdout-v158": prior,
                            "iv_feisis part": iv_part})
    print(f"srte_feisis: {len(records)} checked, {errors} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
