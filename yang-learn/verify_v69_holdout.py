#!/usr/bin/env python3
"""Independent verification of holdout-v69 (fresh checker code).

Checks: split field is held_out_v69 on every record; every record
whose class state differs between the train and holdout contexts
carries a v69 holdout reservation token (the HOLD69CT name, the
10.99.0.1 ip, or the 6900 pid dummy — whichever its list keys
draw); the 23 context-invariant classes (CTX_INVARIANT_PATHS
below: classes whose chain-built state is identical under the
train and holdout contexts — no list ancestor, or list keys
whose dummies are context-invariant, plan section 2)
produce identical states under both contexts, so for those, and
only those, the reservation check is waived and disjointness
rests on the disjoint value pools + the zero-overlap gate below;
no train-context marker (EXP69A / EXP69B / EXP69C) appears in any
record; zero prompt overlap vs every v1-v68 train/dev file,
holdout-v3-v68, bench v1, test and the yang-learn held_out /
records files; yangson re-validation of every on-disk instance
file against the record's intended verdict (+ expected node in
the rejection detail for invalids); yangson validity of every
SR/TE before/after file; independent apply-check for SR/TE.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_v69_common import (CORPUS, check_records, load_jsonl,
                               prior_prompts)

TRAIN_MARKERS = ("EXP69A", "EXP69B", "EXP69C")
HOLDOUT_TOKENS = ("HOLD69CT", "10.99.0.1", "6900")
CTX_INVARIANT_PATHS = {
    "/native/cts/cache/nv-storage/nv-storage",
    "/native/cts/credentials/type",
    "/native/cts/critical-authentication/default/peer-sgt/range/range",
    "/native/cts/critical-authentication/default/pmk/type",
    "/native/cts/policy-server/server-credential/encryption",
    "/native/cts/role-based/enforcement/logging-interval",
    "/native/cts/role-based/permissions/from/range/range",
    "/native/cts/role-based/permissions/from/range/to/range/range",
    "/native/cts/role-based/sgt-map-list/sgt",
    "/native/cts/role-based/sgt-map-vlan-list/sgt-map/sgt",
    "/native/cts/server/deadtime",
    "/native/cts/server/load-balance/method/least-outstanding/batch-size",
    "/native/cts/server/test/all/deadtime",
    "/native/cts/server/test/all/idle-time",
    "/native/cts/sxp/connection/peer/ipv6-no-vrf/mode",
    "/native/cts/sxp/connection/peer/ipv6-no-vrf/option",
    "/native/cts/sxp/connection/peer/ipv6-no-vrf/password",
    "/native/cts/sxp/default/password/type",
    "/native/cts/sxp/listener/delete-hold-down",
    "/native/cts/sxp/listener/hold-time/min-time",
    "/native/cts/sxp/reconciliation/period",
    "/native/cts/sxp/retry/period",
    "/native/cts/sxp/speaker/hold-time",
}


def main() -> int:
    records = load_jsonl(CORPUS / "holdout_v69.jsonl")
    if not records:
        print("no holdout_v69.jsonl records found")
        return 1
    for r in records:
        if r.get("split") != "held_out_v69":
            print(f"ERROR {r['id']}: split is {r.get('split')}")
            return 1
        blob = r["prompt"] + r["completion"]
        rec_path = r["fact"].get("path", r["fact"].get("edited_path"))
        if rec_path not in CTX_INVARIANT_PATHS:
            if not any(tok in blob for tok in HOLDOUT_TOKENS):
                print(f"ERROR {r['id']}: missing holdout reservation "
                      f"token (HOLD69CT / 10.99.0.1 / 6900)")
                return 1
        for marker in TRAIN_MARKERS:
            if marker in blob:
                print(f"ERROR {r['id']}: uses train marker "
                      f"{marker}")
                return 1
    prior = prior_prompts({"holdout_v69.jsonl",
                           "train_v69_additions.jsonl",
                           "dev_v69_additions.jsonl"})
    errors = check_records(records, "holdout_v69",
                           {"prior files": prior})
    print(f"holdout_v69: {len(records)} checked, {errors} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
