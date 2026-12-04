#!/usr/bin/env python3
"""Independent verification of holdout-v59 (fresh checker code).

Checks: split field is held_out_v59 on every record; every record
whose class chain contains a list carries the v59 holdout
reservation (list key name "HOLD59EXP"); the eight
file-export/default classes have NO list ancestor in their chain
(plan §2), so their states carry no context dummy — for those,
and only those, the reservation check is waived and disjointness
rests on the disjoint value pools + the zero-overlap gate below;
no train-context marker (EXP59A / EXP59B / EXP59C) appears in any
record; zero prompt overlap vs every v1–v58 train/dev file,
holdout-v3–v58, bench v1, test and the yang-learn held_out /
records files; yangson re-validation of every on-disk instance
file against the record's intended verdict (+ expected node in
the rejection detail for invalids); yangson validity of every
SR/TE before/after file; independent apply-check for SR/TE.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_v59_common import (CORPUS, check_records, load_jsonl,
                               prior_prompts)

TRAIN_MARKERS = ("EXP59A", "EXP59B", "EXP59C")
NO_LIST_PATHS = {
    "/native/flow/file-export/default/destination-cfg/dest-port",
    "/native/flow/file-export/default/destination-cfg/transport",
    "/native/flow/file-export/default/file/max-count",
    "/native/flow/file-export/default/file/max-create-interval",
    "/native/flow/file-export/default/file/max-size",
    "/native/flow/file-export/default/source/CEM-ACR",
    "/native/flow/file-export/default/source/Loopback",
    "/native/flow/file-export/default/source/MFR",
}


def main() -> int:
    records = load_jsonl(CORPUS / "holdout_v59.jsonl")
    if not records:
        print("no holdout_v59.jsonl records found")
        return 1
    for r in records:
        if r.get("split") != "held_out_v59":
            print(f"ERROR {r['id']}: split is {r.get('split')}")
            return 1
        blob = r["prompt"] + r["completion"]
        rec_path = r["fact"].get("path", r["fact"].get("edited_path"))
        if rec_path not in NO_LIST_PATHS:
            if '"name": "HOLD59EXP"' not in blob:
                print(f"ERROR {r['id']}: missing holdout reservation "
                      f"name HOLD59EXP")
                return 1
        for marker in TRAIN_MARKERS:
            if marker in blob:
                print(f"ERROR {r['id']}: uses train marker "
                      f"{marker}")
                return 1
    prior = prior_prompts({"holdout_v59.jsonl",
                           "train_v59_additions.jsonl",
                           "dev_v59_additions.jsonl"})
    errors = check_records(records, "holdout_v59",
                           {"prior files": prior})
    print(f"holdout_v59: {len(records)} checked, {errors} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
