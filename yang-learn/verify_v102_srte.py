#!/usr/bin/env python3
"""Independent verification of the v102 SR/TE batch (fresh checker).

Checks parts_v102/srte_gi.jsonl: zero prompt overlap
vs all prior files, holdout-v102 AND the v102 IV part; no holdout
reservation (interface name 1/0/24, quoted) in any record; yangson validity of
every on-disk before/after file; independent apply-check
(fresh applier in verify_v102_common).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_v102_common import (CORPUS, check_records, load_jsonl,
                               prior_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v102" / "srte_gi.jsonl")
    if not records:
        print("no srte_gi part records found")
        return 1
    for r in records:
        blob = r["prompt"] + r["completion"]
        for marker in ('"1/0/24"',):
            if marker in blob:
                print(f"ERROR {r['id']}: uses holdout marker "
                      f"{marker}")
                return 1
    prior = prior_prompts({"train_v102_additions.jsonl",
                           "dev_v102_additions.jsonl"})
    iv_part = {r["prompt"] for r in load_jsonl(
        CORPUS / "parts_v102" / "iv_gi.jsonl")}
    errors = check_records(records, "srte_gi part",
                           {"prior files + holdout-v102": prior,
                            "iv_gi part": iv_part})
    print(f"srte_gi: {len(records)} checked, {errors} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
