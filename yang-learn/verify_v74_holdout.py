#!/usr/bin/env python3
"""Independent verification of holdout-v74 (fresh checker code).

Checks: split field is held_out_v74 on every record; every record
carries a v74 holdout reservation token (the HOLD74RT name, the
10.98.0.1 ip, or the 7400 pid dummy — whichever its list keys
draw). CTX_INVARIANT_PATHS is EMPTY in this tranche (plan
section 2): every GO class's chain passes through a list whose
key dummy is the context name (radius server/filter key id,
tacacs server key name), so every class's chain-built state
differs between the train and holdout contexts and no waiver
applies — the reservation check runs on every record, and
disjointness additionally rests on the disjoint value pools +
the zero-overlap gate below;
no train-context marker (EXP74A / EXP74B / EXP74C) appears in any
record; zero prompt overlap vs every v1-v73 train/dev file,
holdout-v3-v73, bench v1, test and the yang-learn held_out /
records files; yangson re-validation of every on-disk instance
file against the record's intended verdict (+ expected node in
the rejection detail for invalids); yangson validity of every
SR/TE before/after file; independent apply-check for SR/TE.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_v74_common import (CORPUS, check_records, load_jsonl,
                               prior_prompts)

TRAIN_MARKERS = ("EXP74A", "EXP74B", "EXP74C")
HOLDOUT_TOKENS = ("HOLD74RT", "10.98.0.1", "7400")
CTX_INVARIANT_PATHS: set = set()  # empty: no context-invariant GO class in v74 (see docstring)


def main() -> int:
    records = load_jsonl(CORPUS / "holdout_v74.jsonl")
    if not records:
        print("no holdout_v74.jsonl records found")
        return 1
    for r in records:
        if r.get("split") != "held_out_v74":
            print(f"ERROR {r['id']}: split is {r.get('split')}")
            return 1
        blob = r["prompt"] + r["completion"]
        rec_path = r["fact"].get("path", r["fact"].get("edited_path"))
        if rec_path not in CTX_INVARIANT_PATHS:
            if not any(tok in blob for tok in HOLDOUT_TOKENS):
                print(f"ERROR {r['id']}: missing holdout reservation "
                      f"token (HOLD74RT / 10.98.0.1 / 7400)")
                return 1
        for marker in TRAIN_MARKERS:
            if marker in blob:
                print(f"ERROR {r['id']}: uses train marker "
                      f"{marker}")
                return 1
    prior = prior_prompts({"holdout_v74.jsonl",
                           "train_v74_additions.jsonl",
                           "dev_v74_additions.jsonl"})
    errors = check_records(records, "holdout_v74",
                           {"prior files": prior})
    print(f"holdout_v74: {len(records)} checked, {errors} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
