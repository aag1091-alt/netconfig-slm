#!/usr/bin/env python3
"""Independent verification of the v86 IV batch (fresh checker).

Checks parts_v86/iv_sys.jsonl: zero prompt overlap vs
all prior files AND holdout-v86; no holdout marker (HOLD86) in
any record; yangson re-validation of every on-disk instance
file against the intended verdict (+ expected node in the
rejection detail).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_v86_common import (CORPUS, check_records, load_jsonl,
                               prior_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v86" / "iv_sys.jsonl")
    if not records:
        print("no iv_sys part records found")
        return 1
    for r in records:
        blob = r["prompt"] + r["completion"]
        for marker in ("HOLD86",):
            if marker in blob:
                print(f"ERROR {r['id']}: uses holdout marker "
                      f"{marker}")
                return 1
    prior = prior_prompts({"train_v86_additions.jsonl",
                           "dev_v86_additions.jsonl"})
    errors = check_records(records, "iv_sys part",
                           {"prior files + holdout-v86": prior})
    print(f"iv_sys: {len(records)} checked, {errors} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
