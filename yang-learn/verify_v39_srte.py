#!/usr/bin/env python3
"""Independent verification of the v39 SR/TE batch (fresh checker).

Checks parts_v39/srte_crypto_headroom.jsonl: zero prompt overlap vs all
prior files, holdout-v39 AND the v39 IV part; no holdout marker
in any record; yangson validity of every on-disk before/after
file; independent apply-check (fresh applier in
verify_v39_common).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_v39_common import (CORPUS, check_records, load_jsonl,
                               prior_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v39" / "srte_crypto_headroom.jsonl")
    if not records:
        print("no srte_crypto_headroom part records found")
        return 1
    for r in records:
        blob = r["prompt"] + r["completion"]
        for marker in ("HOLDOUT",):
            if marker in blob:
                print(f"ERROR {r['id']}: uses holdout marker "
                      f"{marker}")
                return 1
    prior = prior_prompts({"train_v39_additions.jsonl",
                           "dev_v39_additions.jsonl"})
    iv_part = {r["prompt"] for r in load_jsonl(
        CORPUS / "parts_v39" / "iv_crypto_headroom.jsonl")}
    errors = check_records(records, "srte_crypto_headroom part",
                           {"prior files + holdout-v39": prior,
                            "iv_crypto_headroom part": iv_part})
    print(f"srte_crypto_headroom: {len(records)} checked, {errors} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
