#!/usr/bin/env python3
"""Independent verification of the v51 IV batch (fresh checker).

Checks parts_v51/iv_policy_headroom.jsonl: zero prompt overlap vs
all prior files AND holdout-v51; no HOLDOUT51 marker in any
record; yangson re-validation of every on-disk instance file
against the intended verdict (+ expected node in the rejection
detail).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_v51_common import (CORPUS, check_records, load_jsonl,
                               prior_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v51" / "iv_policy_headroom.jsonl")
    if not records:
        print("no iv_policy_headroom part records found")
        return 1
    for r in records:
        blob = r["prompt"] + r["completion"]
        for marker in ("HOLDOUT51",):
            if marker in blob:
                print(f"ERROR {r['id']}: uses holdout marker "
                      f"{marker}")
                return 1
    prior = prior_prompts({"train_v51_additions.jsonl",
                           "dev_v51_additions.jsonl"})
    errors = check_records(records, "iv_policy_headroom part",
                           {"prior files + holdout-v51": prior})
    print(f"iv_policy_headroom: {len(records)} checked, {errors} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
