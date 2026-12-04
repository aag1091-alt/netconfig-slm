#!/usr/bin/env python3
"""Independent verification of holdout-v57 (fresh checker code).

Checks: split field is held_out_v57 on every record; every record
carries the v57 holdout reservation (process `"id": 5700`); no
train-context marker (10.2.2. addresses) appears — the v57
holdout reservations (process id 5700 / area-id 10.98.0.1) are
disjoint from train; zero prompt overlap vs every v1–v56
train/dev file, holdout-v3–v56, bench v1, test and the
yang-learn held_out / records files; yangson re-validation of
every on-disk instance file against the record's intended
verdict (+ expected node in the rejection detail for invalids);
yangson validity of every SR/TE before/after file; independent
apply-check for SR/TE.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_v57_common import (CORPUS, check_records, load_jsonl,
                               prior_prompts)

TRAIN_MARKERS = ("10.2.2.",)


def main() -> int:
    records = load_jsonl(CORPUS / "holdout_v57.jsonl")
    if not records:
        print("no holdout_v57.jsonl records found")
        return 1
    for r in records:
        if r.get("split") != "held_out_v57":
            print(f"ERROR {r['id']}: split is {r.get('split')}")
            return 1
        blob = r["prompt"] + r["completion"]
        if '"id": 5700' not in blob:
            print(f"ERROR {r['id']}: missing holdout reservation "
                  f"process id 5700")
            return 1
        for marker in TRAIN_MARKERS:
            if marker in blob:
                print(f"ERROR {r['id']}: uses train marker "
                      f"{marker}")
                return 1
    prior = prior_prompts({"holdout_v57.jsonl",
                           "train_v57_additions.jsonl",
                           "dev_v57_additions.jsonl"})
    errors = check_records(records, "holdout_v57",
                           {"prior files": prior})
    print(f"holdout_v57: {len(records)} checked, {errors} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
