#!/usr/bin/env python3
"""Independent verification of the v22 SR/TE batch (fresh checker).

Checks parts_v22/srte_isis.jsonl: zero prompt overlap vs all
prior files, holdout-v22 AND the v22 IV part; no holdout NET in
any record; yangson validity of every on-disk before/after file;
independent apply-check (fresh applier in verify_v22_common).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_v22_common import (CORPUS, check_records, load_jsonl,
                               prior_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v22" / "srte_isis.jsonl")
    if not records:
        print("no srte_isis part records found")
        return 1
    for r in records:
        blob = r["prompt"] + r["completion"]
        for net in ("49.0099.1000.0000.9901.00",
                    "49.0099.1000.0000.9902.00"):
            if net in blob:
                print(f"ERROR {r['id']}: uses holdout NET {net}")
                return 1
    prior = prior_prompts({"train_v22_additions.jsonl",
                           "dev_v22_additions.jsonl"})
    iv_part = {r["prompt"] for r in load_jsonl(
        CORPUS / "parts_v22" / "iv_isis.jsonl")}
    errors = check_records(records, "srte_isis part",
                           {"prior files + holdout-v22": prior,
                            "iv_isis part": iv_part})
    print(f"srte_isis: {len(records)} checked, {errors} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
