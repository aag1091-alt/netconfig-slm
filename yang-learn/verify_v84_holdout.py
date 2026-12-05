#!/usr/bin/env python3
"""Independent verification of holdout-v84 (fresh checker code).

Checks: split field is held_out_v84 on every record; every record whose class state differs between the train and
holdout contexts carries a v84 holdout reservation token (the
HOLD84SN name, the 10.98.0.1 ip, or the 8400 pid dummy —
whichever its list keys draw); the 22 login + snmp classes listed in
CTX_INVARIANT_PATHS below are context-invariant (their
chain-built state is identical under the train and holdout
contexts — plan section 2; computed by direct state comparison
under both contexts, 2026-12-05), so for those the reservation check is
waived and disjointness rests on the disjoint value pools + the
zero-overlap gate below;
no train-context marker (EXP84A / EXP84B / EXP84C) appears in any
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
from verify_v84_common import (CORPUS, check_records, load_jsonl,
                               prior_prompts)

TRAIN_MARKERS = ("EXP84A", "EXP84B", "EXP84C")
HOLDOUT_TOKENS = ("HOLD84SN", "10.98.0.1", "8400")
CTX_INVARIANT_PATHS = {
    "/native/login/block-config/attempts",
    "/native/login/block-config/block-for",
    "/native/login/block-config/within",
    "/native/login/delay",
    "/native/login/on-failure/log/every",
    "/native/login/on-success/log/every",
    "/native/login/password-reuse-interval",
    "/native/login/password-warning-interval/days",
    "/native/login/password-warning-interval/hours",
    "/native/login/password-warning-interval/minutes",
    "/native/login/password-warning-interval/months",
    "/native/login/password-warning-interval/seconds",
    "/native/login/password-warning-interval/years",
    "/native/snmp/mib/event/sample/instance/maximum",
    "/native/snmp/mib/event/sample/minimum",
    "/native/snmp/mib/expression/delta/wildcard/maximum",
    "/native/snmp/mib/flash/cache/interval",
    "/native/snmp/mib/flowmon/alarmhistorysize",
    "/native/snmp/mib/notification-log/globalageout",
    "/native/snmp/mib/notification-log/globalsize",
    "/native/snmp/mib/persist/persist-enum",
    "/native/snmp/monitor/response",
}


def main() -> int:
    records = load_jsonl(CORPUS / "holdout_v84.jsonl")
    if not records:
        print("no holdout_v84.jsonl records found")
        return 1
    for r in records:
        if r.get("split") != "held_out_v84":
            print(f"ERROR {r['id']}: split is {r.get('split')}")
            return 1
        blob = r["prompt"] + r["completion"]
        rec_path = r["fact"].get("path", r["fact"].get("edited_path"))
        if rec_path not in CTX_INVARIANT_PATHS:
            if not any(tok in blob for tok in HOLDOUT_TOKENS):
                print(f"ERROR {r['id']}: missing holdout reservation "
                      f"token (HOLD84SN / 10.98.0.1 / 8400)")
                return 1
        for marker in TRAIN_MARKERS:
            if marker in blob:
                print(f"ERROR {r['id']}: uses train marker "
                      f"{marker}")
                return 1
    prior = prior_prompts({"holdout_v84.jsonl",
                           "train_v84_additions.jsonl",
                           "dev_v84_additions.jsonl"})
    errors = check_records(records, "holdout_v84",
                           {"prior files": prior})
    print(f"holdout_v84: {len(records)} checked, {errors} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
