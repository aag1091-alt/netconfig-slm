#!/usr/bin/env python3
"""Independent verification of the v57 SR/TE batch (fresh checker).

Checks parts_v57/srte_router_ospf_rest.jsonl: zero prompt overlap
vs all prior files, holdout-v57 AND the v57 IV part; no holdout
marker (RES57 / 10.98.) in any record; yangson validity of
every on-disk before/after file; independent apply-check
(fresh applier in verify_v57_common).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_v57_common import (CORPUS, check_records, load_jsonl,
                               prior_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v57" / "srte_router_ospf_rest.jsonl")
    if not records:
        print("no srte_router_ospf_rest part records found")
        return 1
    for r in records:
        blob = r["prompt"] + r["completion"]
        for marker in ("10.98.", '"id": 5700'):
            if marker in blob:
                print(f"ERROR {r['id']}: uses holdout marker "
                      f"{marker}")
                return 1
    prior = prior_prompts({"train_v57_additions.jsonl",
                           "dev_v57_additions.jsonl"})
    iv_part = {r["prompt"] for r in load_jsonl(
        CORPUS / "parts_v57" / "iv_router_ospf_rest.jsonl")}
    errors = check_records(records, "srte_router_ospf_rest part",
                           {"prior files + holdout-v57": prior,
                            "iv_router_ospf_rest part": iv_part})
    print(f"srte_router_ospf_rest: {len(records)} checked, {errors} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
