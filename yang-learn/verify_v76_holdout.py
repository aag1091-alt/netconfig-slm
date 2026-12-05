#!/usr/bin/env python3
"""Independent verification of holdout-v76 (fresh checker code).

Checks: split field is held_out_v76 on every record; every record whose class state differs between the train and
holdout contexts carries a v76 holdout reservation token (the
HOLD76VC name, the 10.98.0.1 ip, or the 7600 pid dummy —
whichever its list keys draw); the 43 context-invariant classes
(CTX_INVARIANT_PATHS below: classes whose chain-built state is
identical under the train and holdout contexts — no list
ancestor, or list keys whose dummies are context-invariant,
plan section 2) produce identical states under both contexts,
so for those, and only those, the reservation check is waived
and disjointness rests on the disjoint value pools + the
zero-overlap gate below;
no train-context marker (EXP76A / EXP76B / EXP76C) appears in any
record; zero prompt overlap vs every v1-v75 train/dev file,
holdout-v3-v75, bench v1, test and the yang-learn held_out /
records files; yangson re-validation of every on-disk instance
file against the record's intended verdict (+ expected node in
the rejection detail for invalids); yangson validity of every
SR/TE before/after file; independent apply-check for SR/TE.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_v76_common import (CORPUS, check_records, load_jsonl,
                               prior_prompts)

TRAIN_MARKERS = ("EXP76A", "EXP76B", "EXP76C")
HOLDOUT_TOKENS = ("HOLD76VC", "10.98.0.1", "7600")
CTX_INVARIANT_PATHS = {
    "/native/cef/table/consistency-check/ipv4/auto-repair/delay",
    "/native/cef/table/consistency-check/ipv4/auto-repair/holddown",
    "/native/cef/table/consistency-check/ipv4/type/scan-ios-rib/scan-opt/count",
    "/native/cef/table/consistency-check/ipv4/type/scan-ios-rib/scan-opt/period",
    "/native/cef/table/consistency-check/ipv4/type/scan-lc-rp/scan-opt/count",
    "/native/cef/table/consistency-check/ipv4/type/scan-lc-rp/scan-opt/period",
    "/native/cef/table/consistency-check/ipv4/type/scan-rib-ios/scan-opt/count",
    "/native/cef/table/consistency-check/ipv4/type/scan-rib-ios/scan-opt/period",
    "/native/cef/table/consistency-check/ipv4/type/scan-rp-lc/scan-opt/count",
    "/native/cef/table/consistency-check/ipv4/type/scan-rp-lc/scan-opt/period",
    "/native/cef/table/consistency-check/ipv6/auto-repair/delay",
    "/native/cef/table/consistency-check/ipv6/auto-repair/holddown",
    "/native/cef/table/consistency-check/ipv6/type/scan-ios-rib/scan-opt/count",
    "/native/cef/table/consistency-check/ipv6/type/scan-ios-rib/scan-opt/period",
    "/native/cef/table/consistency-check/ipv6/type/scan-lc-rp/scan-opt/count",
    "/native/cef/table/consistency-check/ipv6/type/scan-lc-rp/scan-opt/period",
    "/native/cef/table/consistency-check/ipv6/type/scan-rp-lc/scan-opt/count",
    "/native/cef/table/consistency-check/ipv6/type/scan-rp-lc/scan-opt/period",
    "/native/cef/table/rate-monitor-period",
    "/native/device-tracking/binding/down-lifetime/seconds",
    "/native/device-tracking/binding/max-entries/entry",
    "/native/device-tracking/binding/max-entries/mac-limit",
    "/native/device-tracking/binding/max-entries/port-limit",
    "/native/device-tracking/binding/max-entries/vlan-limit",
    "/native/device-tracking/binding/reachable-lifetime/down-lifetime/seconds",
    "/native/device-tracking/binding/reachable-lifetime/stale-lifetime/seconds",
    "/native/device-tracking/binding/reachable-lifetime/seconds",
    "/native/device-tracking/binding/stale-lifetime/down-lifetime/seconds",
    "/native/device-tracking/binding/stale-lifetime/seconds",
    "/native/device-tracking/binding/vlan/numbers",
    "/native/device-tracking/export/oper-data",
    "/native/device-tracking/tracking/retry-interval",
    "/native/vlan/access-log/maxflow",
    "/native/vlan/access-log/ratelimit",
    "/native/vlan/access-log/threshold",
    "/native/vlan/configuration/member/evpn-instance/evpn-instance",
    "/native/vlan/configuration/member/evpn-instance/vni",
    "/native/vlan/configuration/member/vni",
    "/native/vlan/configuration/vlan-id",
    "/native/vlan/internal/allocation/policy",
    "/native/vlan/vlan-list/id",
    "/native/vlan/vlan-list/state",
    "/native/vlan/vlan-list/uni-vlan",
}


def main() -> int:
    records = load_jsonl(CORPUS / "holdout_v76.jsonl")
    if not records:
        print("no holdout_v76.jsonl records found")
        return 1
    for r in records:
        if r.get("split") != "held_out_v76":
            print(f"ERROR {r['id']}: split is {r.get('split')}")
            return 1
        blob = r["prompt"] + r["completion"]
        rec_path = r["fact"].get("path", r["fact"].get("edited_path"))
        if rec_path not in CTX_INVARIANT_PATHS:
            if not any(tok in blob for tok in HOLDOUT_TOKENS):
                print(f"ERROR {r['id']}: missing holdout reservation "
                      f"token (HOLD76VC / 10.98.0.1 / 7600)")
                return 1
        for marker in TRAIN_MARKERS:
            if marker in blob:
                print(f"ERROR {r['id']}: uses train marker "
                      f"{marker}")
                return 1
    prior = prior_prompts({"holdout_v76.jsonl",
                           "train_v76_additions.jsonl",
                           "dev_v76_additions.jsonl"})
    errors = check_records(records, "holdout_v76",
                           {"prior files": prior})
    print(f"holdout_v76: {len(records)} checked, {errors} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
