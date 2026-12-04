#!/usr/bin/env python3
"""Independent verification of holdout-v53 (fresh checker code).

Checks: split field is held_out_v53 on every record; no train
context marker (S-CORE / S-EDGE names, 10.2.2. addresses, the
train instance-ids as quoted keys) appears — the v53 holdout
reservations (S-RES53 / 10.97.0.2 / instance-id 5300) are
disjoint from train; zero prompt overlap vs every v1–v52
train/dev file, holdout-v3–v52, bench v1, test and the
yang-learn held_out / records files; yangson re-validation of
every on-disk instance file against the record's intended
verdict (+ expected node in the rejection detail for invalids);
yangson validity of every SR/TE before/after file; independent
apply-check for SR/TE.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_v53_common import (CORPUS, check_records, load_jsonl,
                               prior_prompts)

TRAIN_MARKERS = ("S-CORE", "S-EDGE", "10.2.2.")


def main() -> int:
    records = load_jsonl(CORPUS / "holdout_v53.jsonl")
    if not records:
        print("no holdout_v53.jsonl records found")
        return 1
    for r in records:
        if r.get("split") != "held_out_v53":
            print(f"ERROR {r['id']}: split is {r.get('split')}")
            return 1
        blob = r["prompt"] + r["completion"]
        for marker in TRAIN_MARKERS:
            if marker in blob:
                print(f"ERROR {r['id']}: uses train marker "
                      f"{marker}")
                return 1
    prior = prior_prompts({"holdout_v53.jsonl",
                           "train_v53_additions.jsonl",
                           "dev_v53_additions.jsonl"})
    errors = check_records(records, "holdout_v53",
                           {"prior files": prior})
    print(f"holdout_v53: {len(records)} checked, {errors} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
