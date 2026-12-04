#!/usr/bin/env python3
"""Independent verification of the v49 SR/TE batch (fresh checker).

Checks parts_v49/srte_policy_new.jsonl: zero prompt overlap vs all
prior files, holdout-v49 AND the v49 IV part; no holdout marker
in any record; yangson validity of every on-disk before/after
file; independent apply-check (fresh applier in
verify_v49_common).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_v49_common import (CORPUS, check_records, load_jsonl,
                               prior_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v49" / "srte_policy_new.jsonl")
    if not records:
        print("no srte_policy_new part records found")
        return 1
    for r in records:
        blob = r["prompt"] + r["completion"]
        for marker in ("HOLDOUT49",):
            if marker in blob:
                print(f"ERROR {r['id']}: uses holdout marker "
                      f"{marker}")
                return 1
    prior = prior_prompts({"train_v49_additions.jsonl",
                           "dev_v49_additions.jsonl"})
    iv_part = {r["prompt"] for r in load_jsonl(
        CORPUS / "parts_v49" / "iv_policy_new.jsonl")}
    errors = check_records(records, "srte_policy_new part",
                           {"prior files + holdout-v49": prior,
                            "iv_policy_new part": iv_part})
    print(f"srte_policy_new: {len(records)} checked, {errors} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
