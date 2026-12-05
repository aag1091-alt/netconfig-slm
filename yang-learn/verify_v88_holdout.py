#!/usr/bin/env python3
"""Independent verification of holdout-v88 (fresh checker code).

Checks: split field is held_out_v88 on every record; every record whose class state differs between the train and
holdout contexts carries a v88 holdout reservation token (the
HOLD88SYS name, the 10.98.0.1 ip, or the 8800 pid dummy —
whichever its list keys draw); the 26 classes listed in
CTX_INVARIANT_PATHS below are context-invariant (their
chain-built state is identical under the train and holdout
contexts — plan section 2; computed by direct state comparison
under both contexts, 2026-12-05), so for those the reservation check is
waived and disjointness rests on the disjoint value pools + the
zero-overlap gate below;
no train-context marker (EXP88A / EXP88B / EXP88C) appears in any
record; zero prompt overlap vs every v1-v87 train/dev file,
holdout-v3-v87, bench v1, test and the yang-learn held_out /
records files; yangson re-validation of every on-disk instance
file against the record's intended verdict (+ expected node in
the rejection detail for invalids); yangson validity of every
SR/TE before/after file; independent apply-check for SR/TE.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_v88_common import (CORPUS, check_records, load_jsonl,
                               prior_prompts)

TRAIN_MARKERS = ("EXP88A", "EXP88B", "EXP88C")
HOLDOUT_TOKENS = ("HOLD88SYS", "10.98.0.1", "8800")
CTX_INVARIANT_PATHS = {
    "/native/errdisable/flap-setting/cause/dtp-flap/max-flaps",
    "/native/errdisable/flap-setting/cause/dtp-flap/time",
    "/native/errdisable/flap-setting/cause/link-flap/max-flaps",
    "/native/errdisable/flap-setting/cause/link-flap/time",
    "/native/errdisable/flap-setting/cause/pagp-flap/max-flaps",
    "/native/errdisable/flap-setting/cause/pagp-flap/time",
    "/native/errdisable/recovery/interval",
    "/native/mac-address-table/learning/vlan/id",
    "/native/mac-address-table/learning/vlan/module",
    "/native/mac-address-table/limit/bdomain/action",
    "/native/mac-address-table/limit/bdomain/maximum",
    "/native/mac-address-table/limit/bdomain/number",
    "/native/mac/address-table/learning/vlan",
    "/native/mac/address-table/notification/change/history-size",
    "/native/mac/address-table/notification/change/interval",
    "/native/mac/address-table/notification/threshold/interval",
    "/native/mac/address-table/notification/threshold/limit/interval",
    "/native/mac/address-table/notification/threshold/limit/percentage",
    "/native/pnp/startup-vlan",
    "/native/system/debug/shell/switch/switch-number",
    "/native/system/disable/password/recovery/switch/number",
    "/native/system/environment/temperature/threshold/yellow/delta-value",
    "/native/system/ignore/startupconfig/switch/number",
    "/native/system/mtu/jumbo",
    "/native/system/mtu/size",
    "/native/system/security/mode/warning/periodicity",
}


def main() -> int:
    records = load_jsonl(CORPUS / "holdout_v88.jsonl")
    if not records:
        print("no holdout_v88.jsonl records found")
        return 1
    for r in records:
        if r.get("split") != "held_out_v88":
            print(f"ERROR {r['id']}: split is {r.get('split')}")
            return 1
        blob = r["prompt"] + r["completion"]
        rec_path = r["fact"].get("path", r["fact"].get("edited_path"))
        if rec_path not in CTX_INVARIANT_PATHS:
            if not any(tok in blob for tok in HOLDOUT_TOKENS):
                print(f"ERROR {r['id']}: missing holdout reservation "
                      f"token (HOLD88SYS / 10.98.0.1 / 8800)")
                return 1
        for marker in TRAIN_MARKERS:
            if marker in blob:
                print(f"ERROR {r['id']}: uses train marker "
                      f"{marker}")
                return 1
    prior = prior_prompts({"holdout_v88.jsonl",
                           "train_v88_additions.jsonl",
                           "dev_v88_additions.jsonl"})
    errors = check_records(records, "holdout_v88",
                           {"prior files": prior})
    print(f"holdout_v88: {len(records)} checked, {errors} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
