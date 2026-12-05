#!/usr/bin/env python3
"""Independent verification of the v82 SR/TE batch (fresh checker).

Checks parts_v82/srte_clk.jsonl: zero prompt overlap
vs all prior files, holdout-v82 AND the v82 IV part; no holdout
marker (HOLD82) in any record; yangson validity of
every on-disk before/after file; independent apply-check
(fresh applier in verify_v82_common).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_v82_common import (CORPUS, check_records, load_jsonl,
                               prior_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v82" / "srte_clk.jsonl")
    if not records:
        print("no srte_clk part records found")
        return 1
    for r in records:
        blob = r["prompt"] + r["completion"]
        for marker in ("HOLD82",):
            if marker in blob:
                print(f"ERROR {r['id']}: uses holdout marker "
                      f"{marker}")
                return 1
    prior = prior_prompts({"train_v82_additions.jsonl",
                           "dev_v82_additions.jsonl"})
    iv_part = {r["prompt"] for r in load_jsonl(
        CORPUS / "parts_v82" / "iv_clk.jsonl")}
    errors = check_records(records, "srte_clk part",
                           {"prior files + holdout-v82": prior,
                            "iv_clk part": iv_part})
    print(f"srte_clk: {len(records)} checked, {errors} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
