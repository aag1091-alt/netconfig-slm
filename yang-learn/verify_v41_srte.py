#!/usr/bin/env python3
"""Independent verification of the v41 SR/TE batch (fresh checker).

Checks parts_v41/srte_snmp_rest.jsonl: zero prompt overlap vs all
prior files, holdout-v41 AND the v41 IV part; no holdout marker
in any record; yangson validity of every on-disk before/after
file; independent apply-check (fresh applier in
verify_v41_common).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_v41_common import (CORPUS, check_records, load_jsonl,
                               prior_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v41" / "srte_snmp_rest.jsonl")
    if not records:
        print("no srte_snmp_rest part records found")
        return 1
    for r in records:
        blob = r["prompt"] + r["completion"]
        for marker in ("HOLDOUT",):
            if marker in blob:
                print(f"ERROR {r['id']}: uses holdout marker "
                      f"{marker}")
                return 1
    prior = prior_prompts({"train_v41_additions.jsonl",
                           "dev_v41_additions.jsonl"})
    iv_part = {r["prompt"] for r in load_jsonl(
        CORPUS / "parts_v41" / "iv_snmp_rest.jsonl")}
    errors = check_records(records, "srte_snmp_rest part",
                           {"prior files + holdout-v41": prior,
                            "iv_snmp_rest part": iv_part})
    print(f"srte_snmp_rest: {len(records)} checked, {errors} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
