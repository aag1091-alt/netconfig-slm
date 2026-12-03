#!/usr/bin/env python3
"""Independent verification of holdout-v43 (fresh checker code).

Checks: split field is held_out_v43 on every record; no TRAIN
net appears in any record; zero prompt overlap vs every v1–v42
train/dev file, holdout-v3–v42, bench v1, test and the yang-learn
held_out / records files; yangson re-validation of every on-disk
instance file against the record's intended verdict (+ expected
node in the rejection detail for invalids); yangson validity of
every SR/TE before/after file; independent apply-check for SR/TE.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_v43_common import (CORPUS, check_records, load_jsonl,
                               prior_prompts)

TRAIN_NETS = ("49.0001.1921.6800.1001.00",
              "49.0001.1921.6800.1002.00",
              "49.0002.1921.6800.2001.00")


def main() -> int:
    records = load_jsonl(CORPUS / "holdout_v43.jsonl")
    if not records:
        print("no holdout_v43.jsonl records found")
        return 1
    for r in records:
        if r.get("split") != "held_out_v43":
            print(f"ERROR {r['id']}: split is {r.get('split')}")
            return 1
        blob = r["prompt"] + r["completion"]
        for train_net in TRAIN_NETS:
            if train_net in blob:
                print(f"ERROR {r['id']}: uses TRAIN net {train_net}")
                return 1
    prior = prior_prompts({"holdout_v43.jsonl",
                           "train_v43_additions.jsonl",
                           "dev_v43_additions.jsonl"})
    errors = check_records(records, "holdout_v43",
                           {"prior files": prior})
    print(f"holdout_v43: {len(records)} checked, {errors} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
