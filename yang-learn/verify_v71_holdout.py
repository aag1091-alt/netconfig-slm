#!/usr/bin/env python3
"""Independent verification of holdout-v71 (fresh checker code).

Checks: split field is held_out_v71 on every record; every record
whose class state differs between the train and holdout contexts
carries a v71 holdout reservation token (the HOLD71OG name, the
10.97.0.1 ip, or the 7100 pid dummy — whichever its list keys
draw); the single context-invariant class (CTX_INVARIANT_PATHS
below: the knob class, whose only list is keyed by the target
leaf itself, plan section 2) produces identical states under
both contexts, so for it, and only it, the reservation check is
waived and disjointness rests on the disjoint bad value + the
zero-overlap gate below; no train-context marker (EXP71A /
EXP71B / EXP71C) appears in any record; zero prompt overlap vs
every v1-v70 train/dev file, holdout-v3-v70, bench v1, test and
the yang-learn held_out / records files; yangson re-validation
of every on-disk instance file against the record's intended
verdict (+ expected node in the rejection detail for invalids).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_v71_common import (CORPUS, check_records, load_jsonl,
                               prior_prompts)

TRAIN_MARKERS = ("EXP71A", "EXP71B", "EXP71C")
HOLDOUT_TOKENS = ("HOLD71OG", "10.97.0.1", "7100")
CTX_INVARIANT_PATHS = {
    "/native/object-group/knob/knob_option",
}


def main() -> int:
    records = load_jsonl(CORPUS / "holdout_v71.jsonl")
    if not records:
        print("no holdout_v71.jsonl records found")
        return 1
    for r in records:
        if r.get("split") != "held_out_v71":
            print(f"ERROR {r['id']}: split is {r.get('split')}")
            return 1
        blob = r["prompt"] + r["completion"]
        rec_path = r["fact"].get("path", r["fact"].get("edited_path"))
        if rec_path not in CTX_INVARIANT_PATHS:
            if not any(tok in blob for tok in HOLDOUT_TOKENS):
                print(f"ERROR {r['id']}: missing holdout reservation "
                      f"token (HOLD71OG / 10.97.0.1 / 7100)")
                return 1
        for marker in TRAIN_MARKERS:
            if marker in blob:
                print(f"ERROR {r['id']}: uses train marker "
                      f"{marker}")
                return 1
    prior = prior_prompts({"holdout_v71.jsonl",
                           "train_v71_additions.jsonl",
                           "dev_v71_additions.jsonl"})
    errors = check_records(records, "holdout_v71",
                           {"prior files": prior})
    print(f"holdout_v71: {len(records)} checked, {errors} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
