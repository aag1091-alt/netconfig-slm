#!/usr/bin/env python3
"""Independent verification of holdout-v67 (fresh checker code).

Checks: split field is held_out_v67 on every record; every record
whose class state differs between the train and holdout contexts
carries a v67 holdout reservation token (the HOLD67SR name, the
10.99.0.1 ip, or the 6700 pid dummy — whichever its list keys
draw); the 49 context-invariant classes (CTX_INVARIANT_PATHS
below: classes whose chain-built state is identical under the
train and holdout contexts — no list ancestor, or list keys
whose dummies are context-invariant, plan section 2)
produce identical states under both contexts, so for those, and
only those, the reservation check is waived and disjointness
rests on the disjoint value pools + the zero-overlap gate below;
no train-context marker (EXP67A / EXP67B / EXP67C) appears in any
record; zero prompt overlap vs every v1-v66 train/dev file,
holdout-v3-v66, bench v1, test and the yang-learn held_out /
records files; yangson re-validation of every on-disk instance
file against the record's intended verdict (+ expected node in
the rejection detail for invalids); yangson validity of every
SR/TE before/after file; independent apply-check for SR/TE.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_v67_common import (CORPUS, check_records, load_jsonl,
                               prior_prompts)

TRAIN_MARKERS = ("EXP67A", "EXP67B", "EXP67C")
HOLDOUT_TOKENS = ("HOLD67SR", "10.99.0.1", "6700")
CTX_INVARIANT_PATHS = {
    "/native/segment-routing/mpls/connected-prefix-sid-map/address-family/ipv4-algorithm/ipv4/algorithm/flex-algo-number",
    "/native/segment-routing/mpls/connected-prefix-sid-map/address-family/ipv4-algorithm/ipv4/algorithm/prefixes/absolute/range",
    "/native/segment-routing/mpls/connected-prefix-sid-map/address-family/ipv4-algorithm/ipv4/algorithm/prefixes/absolute/range-start",
    "/native/segment-routing/mpls/connected-prefix-sid-map/address-family/ipv4-algorithm/ipv4/algorithm/prefixes/index/range",
    "/native/segment-routing/mpls/connected-prefix-sid-map/address-family/ipv4-algorithm/ipv4/algorithm/prefixes/index/range-start",
    "/native/segment-routing/mpls/connected-prefix-sid-map/address-family/ipv4-strict-spf/ipv4/strict-spf/prefixes/absolute/range",
    "/native/segment-routing/mpls/connected-prefix-sid-map/address-family/ipv4-strict-spf/ipv4/strict-spf/prefixes/absolute/range-start",
    "/native/segment-routing/mpls/connected-prefix-sid-map/address-family/ipv4-strict-spf/ipv4/strict-spf/prefixes/index/range",
    "/native/segment-routing/mpls/connected-prefix-sid-map/address-family/ipv4-strict-spf/ipv4/strict-spf/prefixes/index/range-start",
    "/native/segment-routing/mpls/connected-prefix-sid-map/address-family/ipv4/prefixes/absolute/range",
    "/native/segment-routing/mpls/connected-prefix-sid-map/address-family/ipv4/prefixes/absolute/range-start",
    "/native/segment-routing/mpls/connected-prefix-sid-map/address-family/ipv4/prefixes/index/range",
    "/native/segment-routing/mpls/connected-prefix-sid-map/address-family/ipv4/prefixes/index/range-start",
    "/native/segment-routing/mpls/global-block/range-start",
    "/native/segment-routing/mpls/local-block/range-start",
    "/native/segment-routing/mpls/mapping-server/prefix-sid-map/address-family/ipv4-algorithm/ipv4/algorithm/flex-algo-number",
    "/native/segment-routing/mpls/mapping-server/prefix-sid-map/address-family/ipv4-algorithm/ipv4/algorithm/prefixes/absolute/range",
    "/native/segment-routing/mpls/mapping-server/prefix-sid-map/address-family/ipv4-algorithm/ipv4/algorithm/prefixes/absolute/range-start",
    "/native/segment-routing/mpls/mapping-server/prefix-sid-map/address-family/ipv4-algorithm/ipv4/algorithm/prefixes/index/range",
    "/native/segment-routing/mpls/mapping-server/prefix-sid-map/address-family/ipv4-algorithm/ipv4/algorithm/prefixes/index/range-start",
    "/native/segment-routing/mpls/mapping-server/prefix-sid-map/address-family/ipv4-strict-spf/ipv4/strict-spf/prefixes/absolute/range",
    "/native/segment-routing/mpls/mapping-server/prefix-sid-map/address-family/ipv4-strict-spf/ipv4/strict-spf/prefixes/absolute/range-start",
    "/native/segment-routing/mpls/mapping-server/prefix-sid-map/address-family/ipv4-strict-spf/ipv4/strict-spf/prefixes/index/range",
    "/native/segment-routing/mpls/mapping-server/prefix-sid-map/address-family/ipv4-strict-spf/ipv4/strict-spf/prefixes/index/range-start",
    "/native/segment-routing/mpls/mapping-server/prefix-sid-map/address-family/ipv4/prefixes/absolute/range",
    "/native/segment-routing/mpls/mapping-server/prefix-sid-map/address-family/ipv4/prefixes/absolute/range-start",
    "/native/segment-routing/mpls/mapping-server/prefix-sid-map/address-family/ipv4/prefixes/index/range",
    "/native/segment-routing/mpls/mapping-server/prefix-sid-map/address-family/ipv4/prefixes/index/range-start",
    "/native/segment-routing/srv6/encapsulation/hop-limit/count",
    "/native/segment-routing/srv6/encapsulation/mtu/value",
    "/native/segment-routing/srv6/explicit-sids/sid/behavior/behavior-type",
    "/native/segment-routing/srv6/sid/holdtime",
    "/native/segment-routing/traffic-eng/on-demand/candidate-paths/preference/constraints/association-group/disjointness/type",
    "/native/segment-routing/traffic-eng/on-demand/candidate-paths/preference/constraints/association-group/identifier",
    "/native/segment-routing/traffic-eng/on-demand/candidate-paths/preference/constraints/bandwidth",
    "/native/segment-routing/traffic-eng/on-demand/candidate-paths/preference/constraints/segments/algorithm",
    "/native/segment-routing/traffic-eng/on-demand/candidate-paths/preference/constraints/segments/dataplane",
    "/native/segment-routing/traffic-eng/on-demand/candidate-paths/preference/constraints/segments/type",
    "/native/segment-routing/traffic-eng/on-demand/candidate-paths/preference/dynamic/metric/margin/absolute",
    "/native/segment-routing/traffic-eng/on-demand/candidate-paths/preference/dynamic/metric/margin/relative",
    "/native/segment-routing/traffic-eng/on-demand/candidate-paths/preference/dynamic/metric/sid-limit",
    "/native/segment-routing/traffic-eng/on-demand/candidate-paths/preference/dynamic/metric/type",
    "/native/segment-routing/traffic-eng/on-demand/candidate-paths/preference/per-flow/forward-class/value/forward-class-value",
    "/native/segment-routing/traffic-eng/on-demand/candidate-paths/preference/per-flow/forward-class/value/color-option",
    "/native/segment-routing/traffic-eng/on-demand/candidate-paths/preference/preference",
    "/native/segment-routing/traffic-eng/on-demand/color",
    "/native/segment-routing/traffic-eng/on-demand/performance-measurement/delay-measurement-config/reverse-path/label",
    "/native/segment-routing/traffic-eng/pcc/pce/pce-ipv6-list/preference",
    "/native/segment-routing/traffic-eng/pcc/profile/id",
}


def main() -> int:
    records = load_jsonl(CORPUS / "holdout_v67.jsonl")
    if not records:
        print("no holdout_v67.jsonl records found")
        return 1
    for r in records:
        if r.get("split") != "held_out_v67":
            print(f"ERROR {r['id']}: split is {r.get('split')}")
            return 1
        blob = r["prompt"] + r["completion"]
        rec_path = r["fact"].get("path", r["fact"].get("edited_path"))
        if rec_path not in CTX_INVARIANT_PATHS:
            if not any(tok in blob for tok in HOLDOUT_TOKENS):
                print(f"ERROR {r['id']}: missing holdout reservation "
                      f"token (HOLD67SR / 10.99.0.1 / 6700)")
                return 1
        for marker in TRAIN_MARKERS:
            if marker in blob:
                print(f"ERROR {r['id']}: uses train marker "
                      f"{marker}")
                return 1
    prior = prior_prompts({"holdout_v67.jsonl",
                           "train_v67_additions.jsonl",
                           "dev_v67_additions.jsonl"})
    errors = check_records(records, "holdout_v67",
                           {"prior files": prior})
    print(f"holdout_v67: {len(records)} checked, {errors} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
