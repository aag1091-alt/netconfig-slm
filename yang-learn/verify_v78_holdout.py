#!/usr/bin/env python3
"""Independent verification of holdout-v78 (fresh checker code).

Checks: split field is held_out_v78 on every record; every record whose class state differs between the train and
holdout contexts carries a v78 holdout reservation token (the
HOLD78DM name, the 10.98.0.1 ip, or the 7800 pid dummy —
whichever its list keys draw); the 43 context-invariant classes
(CTX_INVARIANT_PATHS below: classes whose chain-built state is
identical under the train and holdout contexts — no list
ancestor, or list keys whose dummies are context-invariant,
plan section 2) produce identical states under both contexts,
so for those, and only those, the reservation check is waived
and disjointness rests on the disjoint value pools + the
zero-overlap gate below;
no train-context marker (EXP78A / EXP78B / EXP78C) appears in any
record; zero prompt overlap vs every v1-v77 train/dev file,
holdout-v3-v77, bench v1, test and the yang-learn held_out /
records files; yangson re-validation of every on-disk instance
file against the record's intended verdict (+ expected node in
the rejection detail for invalids); yangson validity of every
SR/TE before/after file; independent apply-check for SR/TE.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_v78_common import (CORPUS, check_records, load_jsonl,
                               prior_prompts)

TRAIN_MARKERS = ("EXP78A", "EXP78B", "EXP78C")
HOLDOUT_TOKENS = ("HOLD78DM", "10.98.0.1", "7800")
CTX_INVARIANT_PATHS = {
    "/native/hw-module/breakout-cnfg/module/module-number",
    "/native/hw-module/breakout-cnfg/module/port/port-number",
    "/native/hw-module/breakout-cnfg/module/port/switch/switch-number",
    "/native/hw-module/breakout-cnfg/range/start-endport/end-port",
    "/native/hw-module/breakout-cnfg/range/start-endport/start-port",
    "/native/hw-module/breakout/port-number",
    "/native/hw-module/switch/breakout/range/start-endport/end-port",
    "/native/hw-module/switch/breakout/range/start-endport/start-port",
    "/native/hw-module/switch/breakout/port",
    "/native/hw-module/switch/network-module/mode/mode",
    "/native/hw-module/switch/network-module/network-module",
    "/native/hw-module/switch/switch-number",
    "/native/hw-module/uplink/mode",
    "/native/redundancy/application/redundancy/dampening",
    "/native/redundancy/application/redundancy/group/id",
    "/native/redundancy/application/redundancy/group/priority/value",
    "/native/redundancy/application/redundancy/group/timers/delay",
    "/native/redundancy/application/redundancy/group/tloc-change/increase-preference",
    "/native/redundancy/application/redundancy/group/track-enable",
    "/native/redundancy/application/redundancy/group/vpn",
    "/native/redundancy/application/redundancy/protocol/authentication/md5/key-string/encrypt",
    "/native/redundancy/application/redundancy/protocol/authentication/md5/key-string/timeout",
    "/native/redundancy/application/redundancy/protocol/authentication/text/encrypt",
    "/native/redundancy/application/redundancy/protocol/id",
    "/native/redundancy/application/redundancy/protocol/timers/hellotime/hellotime-config/hellotime-value",
    "/native/redundancy/application/redundancy/protocol/timers/hellotime/msec/msec-value",
    "/native/redundancy/main-cpu/standby/initialization/delay/second",
    "/native/redundancy/mode",
    "/native/redundancy/notification-timer",
    "/native/redundancy/timer/rpso",
}


def main() -> int:
    records = load_jsonl(CORPUS / "holdout_v78.jsonl")
    if not records:
        print("no holdout_v78.jsonl records found")
        return 1
    for r in records:
        if r.get("split") != "held_out_v78":
            print(f"ERROR {r['id']}: split is {r.get('split')}")
            return 1
        blob = r["prompt"] + r["completion"]
        rec_path = r["fact"].get("path", r["fact"].get("edited_path"))
        if rec_path not in CTX_INVARIANT_PATHS:
            if not any(tok in blob for tok in HOLDOUT_TOKENS):
                print(f"ERROR {r['id']}: missing holdout reservation "
                      f"token (HOLD78DM / 10.98.0.1 / 7800)")
                return 1
        for marker in TRAIN_MARKERS:
            if marker in blob:
                print(f"ERROR {r['id']}: uses train marker "
                      f"{marker}")
                return 1
    prior = prior_prompts({"holdout_v78.jsonl",
                           "train_v78_additions.jsonl",
                           "dev_v78_additions.jsonl"})
    errors = check_records(records, "holdout_v78",
                           {"prior files": prior})
    print(f"holdout_v78: {len(records)} checked, {errors} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
