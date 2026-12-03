#!/usr/bin/env python3
"""Independent verification of the v43 IV batch (fresh checker).

Checks parts_v43/iv_isis_rest.jsonl: zero prompt overlap vs all
prior files AND holdout-v43; no holdout NET (49.0098 prefix) in
any record; yangson re-validation of every on-disk instance file
against the intended verdict (+ expected node in the rejection
detail).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_v43_common import (CORPUS, check_records, load_jsonl,
                               prior_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v43" / "iv_isis_rest.jsonl")
    if not records:
        print("no iv_isis_rest part records found")
        return 1
    for r in records:
        blob = r["prompt"] + r["completion"]
        if "49.0098" in blob:
            print(f"ERROR {r['id']}: uses holdout NET prefix")
            return 1
    prior = prior_prompts({"train_v43_additions.jsonl",
                           "dev_v43_additions.jsonl"})
    errors = check_records(records, "iv_isis_rest part",
                           {"prior files + holdout-v43": prior})
    print(f"iv_isis_rest: {len(records)} checked, {errors} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
