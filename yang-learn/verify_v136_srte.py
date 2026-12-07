#!/usr/bin/env python3
"""Independent verification of the v136 SR/TE batch (fresh checker).

Checks parts_v136/srte_200ospf.jsonl: zero prompt overlap
vs all prior files, holdout-v136 AND the v136 IV part; no holdout
reservation (interface name 1/0/24, quoted) in any record; yangson validity of
every on-disk before/after file; independent apply-check
(fresh applier in verify_v136_common).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_v136_common import (CORPUS, check_records, load_jsonl,
                               prior_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v136" / "srte_200ospf.jsonl")
    if not records:
        print("no srte_200ospf part records found")
        return 1
    for r in records:
        blob = r["prompt"] + r["completion"]
        for marker in ('"1/0/24"',):
            if marker in blob:
                print(f"ERROR {r['id']}: uses holdout marker "
                      f"{marker}")
                return 1
    prior = prior_prompts({"train_v136_additions.jsonl",
                           "dev_v136_additions.jsonl"})
    iv_part = {r["prompt"] for r in load_jsonl(
        CORPUS / "parts_v136" / "iv_200ospf.jsonl")}
    errors = check_records(records, "srte_200ospf part",
                           {"prior files + holdout-v136": prior,
                            "iv_200ospf part": iv_part})
    print(f"srte_200ospf: {len(records)} checked, {errors} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
