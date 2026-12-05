#!/usr/bin/env python3
"""Independent verification of holdout-v80 (fresh checker code).

Checks: split field is held_out_v80 on every record; every record whose class state differs between the train and
holdout contexts carries a v80 holdout reservation token (the
HOLD80RS name, the 10.98.0.1 ip, or the 8000 pid dummy —
whichever its list keys draw); the 16 context-invariant classes
(CTX_INVARIANT_PATHS below: classes whose chain-built state is
identical under the train and holdout contexts — no list
ancestor, or list keys whose dummies are context-invariant,
plan section 2; computed by direct state comparison under both
contexts, 2026-12-05) produce identical states under both
contexts, so for those, and only those, the reservation check is
waived and disjointness rests on the disjoint value pools + the
zero-overlap gate below;
no train-context marker (EXP80A / EXP80B / EXP80C) appears in any
record; zero prompt overlap vs every v1-v79 train/dev file,
holdout-v3-v79, bench v1, test and the yang-learn held_out /
records files; yangson re-validation of every on-disk instance
file against the record's intended verdict (+ expected node in
the rejection detail for invalids); yangson validity of every
SR/TE before/after file; independent apply-check for SR/TE.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_v80_common import (CORPUS, check_records, load_jsonl,
                               prior_prompts)

TRAIN_MARKERS = ("EXP80A", "EXP80B", "EXP80C")
HOLDOUT_TOKENS = ("HOLD80RS", "10.98.0.1", "8000")
CTX_INVARIANT_PATHS = {
    "/native/access-session/acl/ack-timer",
    "/native/access-session/cache/limit",
    "/native/access-session/event-logging/enable/session-limit/event-limit",
    "/native/access-session/event-logging/enable/session-limit/value",
    "/native/access-session/interface-template/sticky/timer",
    "/native/access-session/pqc-type",
    "/native/access-session/tls-version",
    "/native/radius-server/cache/expiry-time/expiry",
    "/native/radius-server/cache/expiry-time/options-value/rules-value",
    "/native/radius-server/cache/expiry-time/options-value/time-value",
    "/native/radius-server/dead-criteria/time",
    "/native/radius-server/dead-criteria/tries",
    "/native/radius-server/dscp/acct",
    "/native/radius-server/dscp/auth",
    "/native/radius-server/key/encryption",
    "/native/radius-server/load-balance/method/least-outstanding/batch-size",
}


def main() -> int:
    records = load_jsonl(CORPUS / "holdout_v80.jsonl")
    if not records:
        print("no holdout_v80.jsonl records found")
        return 1
    for r in records:
        if r.get("split") != "held_out_v80":
            print(f"ERROR {r['id']}: split is {r.get('split')}")
            return 1
        blob = r["prompt"] + r["completion"]
        rec_path = r["fact"].get("path", r["fact"].get("edited_path"))
        if rec_path not in CTX_INVARIANT_PATHS:
            if not any(tok in blob for tok in HOLDOUT_TOKENS):
                print(f"ERROR {r['id']}: missing holdout reservation "
                      f"token (HOLD80RS / 10.98.0.1 / 8000)")
                return 1
        for marker in TRAIN_MARKERS:
            if marker in blob:
                print(f"ERROR {r['id']}: uses train marker "
                      f"{marker}")
                return 1
    prior = prior_prompts({"holdout_v80.jsonl",
                           "train_v80_additions.jsonl",
                           "dev_v80_additions.jsonl"})
    errors = check_records(records, "holdout_v80",
                           {"prior files": prior})
    print(f"holdout_v80: {len(records)} checked, {errors} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
