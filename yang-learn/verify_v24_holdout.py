#!/usr/bin/env python3
"""Independent verification of holdout-v24 (fresh checker code).

Checks: split field is held_out_v24 on every record; no TRAIN
name (LS-CORE/LS-EDGE/RLS-CORE/RLS-EDGE/PL-CORE/S-CORE/EXT-CORE)
appears in any record; zero prompt overlap vs every v1–v23
train/dev file, holdout-v3–v23, bench v1, test and the yang-learn
held_out / records files; yangson re-validation of every on-disk
instance file against the record's intended verdict (+ expected
node in the rejection detail for invalids); yangson validity of
every SR/TE before/after file; independent apply-check for SR/TE.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_v24_common import (CORPUS, check_records, load_jsonl,
                               prior_prompts)

TRAIN_NAMES = ("LS-CORE", "LS-EDGE", "RLS-CORE", "RLS-EDGE",
               "PL-CORE", "S-CORE", "EXT-CORE")


def main() -> int:
    records = load_jsonl(CORPUS / "holdout_v24.jsonl")
    if not records:
        print("no holdout_v24.jsonl records found")
        return 1
    for r in records:
        if r.get("split") != "held_out_v24":
            print(f"ERROR {r['id']}: split is {r.get('split')}")
            return 1
        blob = r["prompt"] + r["completion"]
        for name in TRAIN_NAMES:
            if name in blob:
                print(f"ERROR {r['id']}: uses TRAIN name {name}")
                return 1
    prior = prior_prompts({"holdout_v24.jsonl",
                           "train_v24_additions.jsonl",
                           "dev_v24_additions.jsonl"})
    errors = check_records(records, "holdout_v24",
                           {"prior files": prior})
    print(f"holdout_v24: {len(records)} checked, {errors} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
