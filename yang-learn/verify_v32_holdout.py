#!/usr/bin/env python3
"""Independent verification of holdout-v32 (fresh checker code).

Checks: split field is held_out_v32 on every record; no TRAIN
name (POL-CORE/POL-EDGE, GRP-CORE/GRP-EDGE, CMD-CORE/CMD-EDGE)
appears in any record; zero prompt overlap vs every v1–v31
train/dev file, holdout-v3–v31, bench v1, test and the yang-learn
held_out / records files; yangson re-validation of every on-disk
instance file against the record's intended verdict (+ expected
node in the rejection detail for invalids); yangson validity of
every SR/TE before/after file; independent apply-check for SR/TE.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_v32_common import (CORPUS, check_records, load_jsonl,
                               prior_prompts)

TRAIN_NAMES = ("POL-CORE", "POL-EDGE", "GRP-CORE", "GRP-EDGE",
               "CMD-CORE", "CMD-EDGE")


def main() -> int:
    records = load_jsonl(CORPUS / "holdout_v32.jsonl")
    if not records:
        print("no holdout_v32.jsonl records found")
        return 1
    for r in records:
        if r.get("split") != "held_out_v32":
            print(f"ERROR {r['id']}: split is {r.get('split')}")
            return 1
        blob = r["prompt"] + r["completion"]
        for name in TRAIN_NAMES:
            if name in blob:
                print(f"ERROR {r['id']}: uses TRAIN name {name}")
                return 1
    prior = prior_prompts({"holdout_v32.jsonl",
                           "train_v32_additions.jsonl",
                           "dev_v32_additions.jsonl"})
    errors = check_records(records, "holdout_v32",
                           {"prior files": prior})
    print(f"holdout_v32: {len(records)} checked, {errors} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
