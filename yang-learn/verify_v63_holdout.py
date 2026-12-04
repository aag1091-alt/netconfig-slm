#!/usr/bin/env python3
"""Independent verification of holdout-v63 (fresh checker code).

Checks: split field is held_out_v63 on every record; every record
whose class state differs between the train and holdout contexts
carries a v63 holdout reservation token (the HOLD63VPN name, the
10.99.0.1 ip, or the 6300 pid dummy — whichever its list keys
draw); the 62 context-invariant classes (CTX_INVARIANT_PATHS
below: 36 with no list ancestor + 26 whose list keys are
context-invariant enumeration/numeric dummies, plan section 2)
produce identical states under both contexts, so for those, and
only those, the reservation check is waived and disjointness
rests on the disjoint value pools + the zero-overlap gate below;
no train-context marker (EXP63A / EXP63B / EXP63C) appears in any
record; zero prompt overlap vs every v1-v62 train/dev file,
holdout-v3-v62, bench v1, test and the yang-learn held_out /
records files; yangson re-validation of every on-disk instance
file against the record's intended verdict (+ expected node in
the rejection detail for invalids); yangson validity of every
SR/TE before/after file; independent apply-check for SR/TE.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_v63_common import (CORPUS, check_records, load_jsonl,
                               prior_prompts)

TRAIN_MARKERS = ("EXP63A", "EXP63B", "EXP63C")
HOLDOUT_TOKENS = ("HOLD63VPN", "10.99.0.1", "6300")
CTX_INVARIANT_PATHS = {
    "/native/l2vpn/evpn_cont/evpn-ethernet-segment/evpn/ethernet-segment/df-election-new/df-wait-time/msec",
    "/native/l2vpn/evpn_cont/evpn-ethernet-segment/evpn/ethernet-segment/df-election-new/df-wait-time/wait-time",
    "/native/l2vpn/evpn_cont/evpn-ethernet-segment/evpn/ethernet-segment/df-election-new/preempt-time",
    "/native/l2vpn/evpn_cont/evpn-ethernet-segment/evpn/ethernet-segment/df-election/wait-time",
    "/native/l2vpn/evpn_cont/evpn-ethernet-segment/evpn/ethernet-segment/es-value",
    "/native/l2vpn/evpn_cont/evpn-instance/evpn/instance/instance/evpn-instance-num",
    "/native/l2vpn/evpn_cont/evpn-instance/evpn/instance/instance/point-to-point/advertise/mac",
    "/native/l2vpn/evpn_cont/evpn-instance/evpn/instance/instance/point-to-point/default-gateway/advertise",
    "/native/l2vpn/evpn_cont/evpn-instance/evpn/instance/instance/point-to-point/encapsulation",
    "/native/l2vpn/evpn_cont/evpn-instance/evpn/instance/instance/point-to-point/multicast/advertise",
    "/native/l2vpn/evpn_cont/evpn-instance/evpn/instance/instance/point-to-point/multihoming/aliasing",
    "/native/l2vpn/evpn_cont/evpn-instance/evpn/instance/instance/vlan-aware/advertise/mac",
    "/native/l2vpn/evpn_cont/evpn-instance/evpn/instance/instance/vlan-aware/default-gateway/advertise",
    "/native/l2vpn/evpn_cont/evpn-instance/evpn/instance/instance/vlan-aware/encapsulation",
    "/native/l2vpn/evpn_cont/evpn-instance/evpn/instance/instance/vlan-aware/multicast/advertise",
    "/native/l2vpn/evpn_cont/evpn-instance/evpn/instance/instance/vlan-aware/multihoming/aliasing",
    "/native/l2vpn/evpn_cont/evpn-instance/evpn/instance/instance/vlan-based/advertise/mac",
    "/native/l2vpn/evpn_cont/evpn-instance/evpn/instance/instance/vlan-based/default-gateway/advertise",
    "/native/l2vpn/evpn_cont/evpn-instance/evpn/instance/instance/vlan-based/encapsulation",
    "/native/l2vpn/evpn_cont/evpn-instance/evpn/instance/instance/vlan-based/multicast/advertise",
    "/native/l2vpn/evpn_cont/evpn-instance/evpn/instance/instance/vlan-based/multihoming/aliasing",
    "/native/l2vpn/evpn_cont/evpn-instance/evpn/instance/instance/vlan-bundle/advertise/mac",
    "/native/l2vpn/evpn_cont/evpn-instance/evpn/instance/instance/vlan-bundle/default-gateway/advertise",
    "/native/l2vpn/evpn_cont/evpn-instance/evpn/instance/instance/vlan-bundle/encapsulation",
    "/native/l2vpn/evpn_cont/evpn-instance/evpn/instance/instance/vlan-bundle/multicast/advertise",
    "/native/l2vpn/evpn_cont/evpn-instance/evpn/instance/instance/vlan-bundle/multihoming/aliasing",
    "/native/l2vpn/evpn_cont/evpn/ip/duplication/limit",
    "/native/l2vpn/evpn_cont/evpn/ip/duplication/time",
    "/native/l2vpn/evpn_cont/evpn/ip/local-learning/limit/per-mac/ipv4",
    "/native/l2vpn/evpn_cont/evpn/ip/local-learning/limit/per-mac/ipv6",
    "/native/l2vpn/evpn_cont/evpn/ip/local-learning/time/down",
    "/native/l2vpn/evpn_cont/evpn/ip/local-learning/time/poll",
    "/native/l2vpn/evpn_cont/evpn/ip/local-learning/time/reachable",
    "/native/l2vpn/evpn_cont/evpn/ip/local-learning/time/stale",
    "/native/l2vpn/evpn_cont/evpn/mac/duplication/limit",
    "/native/l2vpn/evpn_cont/evpn/mac/duplication/time",
    "/native/l2vpn/evpn_cont/evpn/multihoming/ethernet-segment/auto/id-range/end",
    "/native/l2vpn/evpn_cont/evpn/multihoming/ethernet-segment/auto/id-range/start",
    "/native/l2vpn/evpn_cont/evpn/multihoming/ethernet-segment/bringup/interface-count",
    "/native/l2vpn/evpn_cont/evpn/multihoming/ethernet-segment/bringup/interval",
    "/native/l2vpn/evpn_cont/evpn/multihoming/ethernet-segment/delay/seconds",
    "/native/l2vpn/evpn_cont/evpn/multihoming/irb-interface/bringup/interface-count",
    "/native/l2vpn/evpn_cont/evpn/multihoming/irb-interface/bringup/interval",
    "/native/l2vpn/evpn_cont/evpn/multihoming/irb-interface/delay/seconds",
    "/native/l2vpn/evpn_cont/evpn/multihoming/peering/adjacent-new/bootup-delay",
    "/native/l2vpn/evpn_cont/evpn/router-id/interface/CEM-ACR",
    "/native/l2vpn/evpn_cont/evpn/router-id/interface/Loopback",
    "/native/l2vpn/evpn_cont/evpn/router-id/interface/MFR",
    "/native/l2vpn/evpn_cont/evpn/telemetry/enable/statistics/flush-timer",
    "/native/l2vpn/evpn_cont/l2-profile/evpn/profile/default/advertise/mac",
    "/native/l2vpn/evpn_cont/l2-profile/evpn/profile/default/default-gateway/advertise",
    "/native/l2vpn/evpn_cont/l2-profile/evpn/profile/default/encapsulation",
    "/native/l2vpn/evpn_cont/l2-profile/evpn/profile/default/ethernet-tag",
    "/native/l2vpn/evpn_cont/l2-profile/evpn/profile/default/evi-base",
    "/native/l2vpn/evpn_cont/l2-profile/evpn/profile/default/evi-id",
    "/native/l2vpn/evpn_cont/l2-profile/evpn/profile/default/flooding-suppression/address-resolution",
    "/native/l2vpn/evpn_cont/l2-profile/evpn/profile/default/ip/local-learning",
    "/native/l2vpn/evpn_cont/l2-profile/evpn/profile/default/l2vni-base",
    "/native/l2vpn/evpn_cont/l2-profile/evpn/profile/default/local-routing",
    "/native/l2vpn/evpn_cont/l2-profile/evpn/profile/default/multicast/advertise",
    "/native/l2vpn/evpn_cont/l2-profile/evpn/profile/default/multihoming/aliasing",
    "/native/l2vpn/evpn_cont/l2-profile/evpn/profile/default/replication-type/ingress-replication",
}


def main() -> int:
    records = load_jsonl(CORPUS / "holdout_v63.jsonl")
    if not records:
        print("no holdout_v63.jsonl records found")
        return 1
    for r in records:
        if r.get("split") != "held_out_v63":
            print(f"ERROR {r['id']}: split is {r.get('split')}")
            return 1
        blob = r["prompt"] + r["completion"]
        rec_path = r["fact"].get("path", r["fact"].get("edited_path"))
        if rec_path not in CTX_INVARIANT_PATHS:
            if not any(tok in blob for tok in HOLDOUT_TOKENS):
                print(f"ERROR {r['id']}: missing holdout reservation "
                      f"token (HOLD63VPN / 10.99.0.1 / 6300)")
                return 1
        for marker in TRAIN_MARKERS:
            if marker in blob:
                print(f"ERROR {r['id']}: uses train marker "
                      f"{marker}")
                return 1
    prior = prior_prompts({"holdout_v63.jsonl",
                           "train_v63_additions.jsonl",
                           "dev_v63_additions.jsonl"})
    errors = check_records(records, "holdout_v63",
                           {"prior files": prior})
    print(f"holdout_v63: {len(records)} checked, {errors} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
