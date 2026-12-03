#!/usr/bin/env python3
"""Independent verification of holdout-v45 (fresh checker code).

Checks: split field is held_out_v45 on every record; no v24
holdout marker (HOLDOUT names / 10.99. addresses) appears — the
v45 reservations are disjoint from v24's; zero prompt overlap vs
every v1–v44 train/dev file, holdout-v3–v44, bench v1, test and
the yang-learn held_out / records files; yangson re-validation
of every on-disk instance file against the record's intended
verdict (+ expected node in the rejection detail for invalids);
yangson validity of every SR/TE before/after file; independent
apply-check for SR/TE.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_v45_common import (CORPUS, check_records, load_jsonl,
                               prior_prompts)

V24_HOLDOUT_MARKERS = ("LS-HOLDOUT", "RLS-HOLDOUT", "PL-HOLDOUT",
                       "S-HOLDOUT", "EXT-HOLDOUT", "10.99.")


def main() -> int:
    records = load_jsonl(CORPUS / "holdout_v45.jsonl")
    if not records:
        print("no holdout_v45.jsonl records found")
        return 1
    for r in records:
        if r.get("split") != "held_out_v45":
            print(f"ERROR {r['id']}: split is {r.get('split')}")
            return 1
        blob = r["prompt"] + r["completion"]
        for marker in V24_HOLDOUT_MARKERS:
            if marker in blob:
                print(f"ERROR {r['id']}: uses v24 holdout marker "
                      f"{marker}")
                return 1
    prior = prior_prompts({"holdout_v45.jsonl",
                           "train_v45_additions.jsonl",
                           "dev_v45_additions.jsonl"})
    errors = check_records(records, "holdout_v45",
                           {"prior files": prior})
    print(f"holdout_v45: {len(records)} checked, {errors} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
