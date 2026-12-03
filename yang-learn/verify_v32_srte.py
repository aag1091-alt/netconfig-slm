#!/usr/bin/env python3
"""Independent verification of the v32 SR/TE batch (fresh checker).

Checks parts_v32/srte_aaa.jsonl: zero prompt overlap vs all
prior files, holdout-v32 AND the v32 IV part; no holdout marker
in any record; yangson validity of every on-disk before/after
file; independent apply-check (fresh applier in
verify_v32_common).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_v32_common import (CORPUS, check_records, load_jsonl,
                               prior_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v32" / "srte_aaa.jsonl")
    if not records:
        print("no srte_aaa part records found")
        return 1
    for r in records:
        blob = r["prompt"] + r["completion"]
        for marker in ("HOLDOUT",):
            if marker in blob:
                print(f"ERROR {r['id']}: uses holdout marker "
                      f"{marker}")
                return 1
    prior = prior_prompts({"train_v32_additions.jsonl",
                           "dev_v32_additions.jsonl"})
    iv_part = {r["prompt"] for r in load_jsonl(
        CORPUS / "parts_v32" / "iv_aaa.jsonl")}
    errors = check_records(records, "srte_aaa part",
                           {"prior files + holdout-v32": prior,
                            "iv_aaa part": iv_part})
    print(f"srte_aaa: {len(records)} checked, {errors} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
