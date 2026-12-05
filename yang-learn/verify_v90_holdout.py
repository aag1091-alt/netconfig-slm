#!/usr/bin/env python3
"""Independent verification of holdout-v90 (fresh checker code).

Checks: split field is held_out_v90 on every record; every record whose class state differs between the train and
holdout contexts carries a v90 holdout reservation token (the
HOLD90TAIL name, the 10.90.0.1 ip, or the 9000 pid dummy —
whichever its list keys draw); the 48 classes listed in
CTX_INVARIANT_PATHS below are context-invariant (their
chain-built state is identical under the train and holdout
contexts — plan section 2; computed by direct state comparison
under both contexts, 2026-12-05), so for those the reservation check is
waived and disjointness rests on the disjoint value pools + the
zero-overlap gate below;
no train-context marker (EXP90A / EXP90B / EXP90C) appears in any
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
from verify_v90_common import (CORPUS, check_records, load_jsonl,
                               prior_prompts)

TRAIN_MARKERS = ("EXP90A", "EXP90B", "EXP90C")
HOLDOUT_TOKENS = ("HOLD90TAIL", "10.90.0.1", "9000")
CTX_INVARIANT_PATHS = {
    "/native/alarm-contact/name",
    "/native/alarm-contact/severity",
    "/native/alarm-contact/trigger",
    "/native/authentication/critical/recovery/delay",
    "/native/boot/enable-break-per-switch/enable-break/switch",
    "/native/boot/manual/switch",
    "/native/boot/system/switch/switch-number/range",
    "/native/device-sensor/tlv/limit",
    "/native/enable/last-resort",
    "/native/enable/secret/type",
    "/native/fabric/switching-mode/allow/truncated/threshold",
    "/native/facility-alarm/exceed-action",
    "/native/facility-alarm/severity",
    "/native/fhrp/version/vrrp",
    "/native/file/privilege",
    "/native/file/prompt",
    "/native/hw-switch/switch/switch-number/switch-number",
    "/native/iox/switch",
    "/native/l2protocol-tunnel/cos",
    "/native/l2protocol-tunnel/global/drop-threshold",
    "/native/mab/request/format/attribute/one/groupsize/case",
    "/native/mab/request/format/attribute/one/groupsize/separator",
    "/native/mab/request/format/attribute/two/type",
    "/native/network-clock/input-source-list/interface/CEM-ACR",
    "/native/network-clock/input-source-list/interface/Loopback",
    "/native/network-clock/input-source-list/interface/MFR",
    "/native/network-clock/input-source/interface/CEM-ACR",
    "/native/network-clock/input-source/interface/Loopback",
    "/native/network-clock/input-source/interface/MFR",
    "/native/network-policy-v2/profile-v2/profile-id",
    "/native/network-policy-v2/profile-v2/voice-signaling/vlan/dot1p/cos",
    "/native/network-policy-v2/profile-v2/voice-signaling/vlan/dot1p/dscp",
    "/native/network-policy-v2/profile-v2/voice-signaling/vlan/vlan-id-parameters/vlan-id",
    "/native/network-policy-v2/profile-v2/voice/vlan/dot1p/cos",
    "/native/network-policy-v2/profile-v2/voice/vlan/dot1p/dscp",
    "/native/network-policy-v2/profile-v2/voice/vlan/vlan-id-parameters/vlan-id",
    "/native/port-channel/load-balance/load-balance",
    "/native/rep/admin/vlan/name",
    "/native/service-group/group-id",
    "/native/stack-mac/persistent/timer",
    "/native/stack-power/switch/switch-id",
    "/native/standby/redirects-config/redirect-enable-disable/redirects",
    "/native/subscriber-config/policy/recording/rules-limit/rules/limit",
    "/native/subscriber-config/redundancy/bulk/limit/time",
    "/native/switch-global-config/switch/stack-speed",
    "/native/switch/number",
    "/native/switch/provision",
    "/native/tacacs-server/key/encryption",
}


def main() -> int:
    records = load_jsonl(CORPUS / "holdout_v90.jsonl")
    if not records:
        print("no holdout_v90.jsonl records found")
        return 1
    for r in records:
        if r.get("split") != "held_out_v90":
            print(f"ERROR {r['id']}: split is {r.get('split')}")
            return 1
        blob = r["prompt"] + r["completion"]
        rec_path = r["fact"].get("path", r["fact"].get("edited_path"))
        if rec_path not in CTX_INVARIANT_PATHS:
            if not any(tok in blob for tok in HOLDOUT_TOKENS):
                print(f"ERROR {r['id']}: missing holdout reservation "
                      f"token (HOLD90TAIL / 10.90.0.1 / 9000)")
                return 1
        for marker in TRAIN_MARKERS:
            if marker in blob:
                print(f"ERROR {r['id']}: uses train marker "
                      f"{marker}")
                return 1
    prior = prior_prompts({"holdout_v90.jsonl",
                           "train_v90_additions.jsonl",
                           "dev_v90_additions.jsonl"})
    errors = check_records(records, "holdout_v90",
                           {"prior files": prior})
    print(f"holdout_v90: {len(records)} checked, {errors} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
