#!/usr/bin/env python3
"""Independent verification of holdout-v82 (fresh checker code).

Checks: split field is held_out_v82 on every record; every record whose class state differs between the train and
holdout contexts carries a v82 holdout reservation token (the
HOLD82CK name, the 10.98.0.1 ip, or the 8000 pid dummy —
whichever its list keys draw); all 14 classes are
context-invariant (CTX_INVARIANT_PATHS below: no clock chain
contains a list ancestor, so the chain-built state is identical
under the train and holdout contexts for every class — plan
section 2; computed by direct state comparison under both
contexts, 2026-12-05), so for those the reservation check is
waived and disjointness rests on the disjoint value pools + the
zero-overlap gate below;
no train-context marker (EXP82A / EXP82B / EXP82C) appears in any
record; zero prompt overlap vs every v1-v81 train/dev file,
holdout-v3-v81, bench v1, test and the yang-learn held_out /
records files; yangson re-validation of every on-disk instance
file against the record's intended verdict (+ expected node in
the rejection detail for invalids); yangson validity of every
SR/TE before/after file; independent apply-check for SR/TE.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_v82_common import (CORPUS, check_records, load_jsonl,
                               prior_prompts)

TRAIN_MARKERS = ("EXP82A", "EXP82B", "EXP82C")
HOLDOUT_TOKENS = ("HOLD82CK", "10.98.0.1", "8000")
CTX_INVARIANT_PATHS = {
    "/native/clock/summer-time/date-end-day",
    "/native/clock/summer-time/date-end-month",
    "/native/clock/summer-time/date-end-year",
    "/native/clock/summer-time/offset",
    "/native/clock/summer-time/recurring-end-day",
    "/native/clock/summer-time/recurring-end-month",
    "/native/clock/summer-time/recurring-offset",
    "/native/clock/summer-time/recurring-start-day",
    "/native/clock/summer-time/recurring-start-month",
    "/native/clock/summer-time/start-day",
    "/native/clock/summer-time/start-month",
    "/native/clock/summer-time/start-year",
    "/native/clock/timezone/hours",
    "/native/clock/timezone/minutes",
}


def main() -> int:
    records = load_jsonl(CORPUS / "holdout_v82.jsonl")
    if not records:
        print("no holdout_v82.jsonl records found")
        return 1
    for r in records:
        if r.get("split") != "held_out_v82":
            print(f"ERROR {r['id']}: split is {r.get('split')}")
            return 1
        blob = r["prompt"] + r["completion"]
        rec_path = r["fact"].get("path", r["fact"].get("edited_path"))
        if rec_path not in CTX_INVARIANT_PATHS:
            if not any(tok in blob for tok in HOLDOUT_TOKENS):
                print(f"ERROR {r['id']}: missing holdout reservation "
                      f"token (HOLD82CK / 10.98.0.1 / 8000)")
                return 1
        for marker in TRAIN_MARKERS:
            if marker in blob:
                print(f"ERROR {r['id']}: uses train marker "
                      f"{marker}")
                return 1
    prior = prior_prompts({"holdout_v82.jsonl",
                           "train_v82_additions.jsonl",
                           "dev_v82_additions.jsonl"})
    errors = check_records(records, "holdout_v82",
                           {"prior files": prior})
    print(f"holdout_v82: {len(records)} checked, {errors} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
