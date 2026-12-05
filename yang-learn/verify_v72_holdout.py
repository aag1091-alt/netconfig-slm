#!/usr/bin/env python3
"""Independent verification of holdout-v72 (fresh checker code).

Checks: split field is held_out_v72 on every record; every record
whose class state differs between the train and holdout contexts
carries a v72 holdout reservation token (the HOLD72MN name, the
10.98.0.1 ip, or the 7200 pid dummy — whichever its list keys
draw); the 72 context-invariant classes (CTX_INVARIANT_PATHS
below: classes whose chain-built state is identical under the
train and holdout contexts — no list ancestor, or list keys
whose dummies are context-invariant, plan section 2)
produce identical states under both contexts, so for those, and
only those, the reservation check is waived and disjointness
rests on the disjoint value pools + the zero-overlap gate below;
no train-context marker (EXP72A / EXP72B / EXP72C) appears in any
record; zero prompt overlap vs every v1-v71 train/dev file,
holdout-v3-v71, bench v1, test and the yang-learn held_out /
records files; yangson re-validation of every on-disk instance
file against the record's intended verdict (+ expected node in
the rejection detail for invalids); yangson validity of every
SR/TE before/after file; independent apply-check for SR/TE.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_v72_common import (CORPUS, check_records, load_jsonl,
                               prior_prompts)

TRAIN_MARKERS = ("EXP72A", "EXP72B", "EXP72C")
HOLDOUT_TOKENS = ("HOLD72MN", "10.98.0.1", "7200")
CTX_INVARIANT_PATHS = {
    "/native/monitor/event-trace/crypto/ikev2/error/size",
    "/native/monitor/event-trace/crypto/ikev2/error/stacktrace/depth",
    "/native/monitor/event-trace/crypto/ikev2/event/size",
    "/native/monitor/event-trace/crypto/ikev2/event/stacktrace/depth",
    "/native/monitor/event-trace/crypto/ikev2/exception/size",
    "/native/monitor/event-trace/crypto/ikev2/exception/stacktrace/depth",
    "/native/monitor/event-trace/crypto/ipsec/error/size",
    "/native/monitor/event-trace/crypto/ipsec/error/stacktrace/depth",
    "/native/monitor/event-trace/crypto/ipsec/event/size",
    "/native/monitor/event-trace/crypto/ipsec/event/stacktrace/depth",
    "/native/monitor/event-trace/crypto/ipsec/exception/size",
    "/native/monitor/event-trace/crypto/ipsec/exception/stacktrace/depth",
    "/native/monitor/event-trace/dmvpn/crypto-options/crypto/size",
    "/native/monitor/event-trace/dmvpn/crypto-options/crypto/stacktrace/depth",
    "/native/monitor/event-trace/dmvpn/nhrp/error-options/error/size",
    "/native/monitor/event-trace/dmvpn/nhrp/error-options/error/stacktrace/depth",
    "/native/monitor/event-trace/dmvpn/nhrp/event-options/event/size",
    "/native/monitor/event-trace/dmvpn/nhrp/event-options/event/stacktrace/depth",
    "/native/monitor/event-trace/dmvpn/nhrp/exception-options/exception/size",
    "/native/monitor/event-trace/dmvpn/nhrp/exception-options/exception/stacktrace/depth",
    "/native/monitor/event-trace/dmvpn/tunnel-options/tunnel/size",
    "/native/monitor/event-trace/dmvpn/tunnel-options/tunnel/stacktrace/depth",
    "/native/monitor/event-trace/eigrp/perf-events-options/perf-events/rate-limiting",
    "/native/monitor/event-trace/eigrp/perf-events-options/perf-events/size",
    "/native/monitor/event-trace/eigrp/perf-events-options/perf-events/stacktrace/stacktrace_value",
    "/native/monitor/event-trace/flexvpn/crypto-options/crypto/size",
    "/native/monitor/event-trace/flexvpn/crypto-options/crypto/stacktrace/depth",
    "/native/monitor/event-trace/flexvpn/nhrp/error-options/error/size",
    "/native/monitor/event-trace/flexvpn/nhrp/error-options/error/stacktrace/depth",
    "/native/monitor/event-trace/flexvpn/nhrp/event-options/event/size",
    "/native/monitor/event-trace/flexvpn/nhrp/event-options/event/stacktrace/depth",
    "/native/monitor/event-trace/flexvpn/nhrp/exception-options/exception/size",
    "/native/monitor/event-trace/flexvpn/nhrp/exception-options/exception/stacktrace/depth",
    "/native/monitor/event-trace/flexvpn/tunnel-options/tunnel/size",
    "/native/monitor/event-trace/flexvpn/tunnel-options/tunnel/stacktrace/depth",
    "/native/monitor/event-trace/gdoi/coop/size",
    "/native/monitor/event-trace/gdoi/coop/stacktrace/depth",
    "/native/monitor/event-trace/gdoi/infra/size",
    "/native/monitor/event-trace/gdoi/infra/stacktrace/depth",
    "/native/monitor/event-trace/gdoi/registration/size",
    "/native/monitor/event-trace/gdoi/registration/stacktrace/depth",
    "/native/monitor/event-trace/gdoi/rekey/size",
    "/native/monitor/event-trace/gdoi/rekey/stacktrace/depth",
    "/native/monitor/event-trace/isis/adj-trace/adj/size",
    "/native/monitor/event-trace/isis/mfi-trace/mfi/size",
    "/native/monitor/event-trace/isis/sr-trace/sr/size",
    "/native/monitor/event-trace/tunnel/tunnel-options/size",
    "/native/monitor/event-trace/tunnel/tunnel-options/stacktrace/depth",
    "/native/monitor/session/destination/remote/vlan",
    "/native/monitor/session/filter/packet-type/direction",
    "/native/monitor/session/filter/packet-type/status",
    "/native/monitor/session/filter/vlan/id",
    "/native/monitor/session/id",
    "/native/monitor/session/source/remote/vlan",
    "/native/monitor/session/source/vlan-list/direction_set",
    "/native/monitor/session/source/vlan-list/vlan_set",
    "/native/monitor/session/source/vlan/direction",
    "/native/monitor/session/source/vlan/vlan",
    "/native/monitor/session/type/erspan-destination/destination/vlan",
    "/native/monitor/session/type/erspan-destination/source/erspan-id",
    "/native/monitor/session/type/erspan-source/destination/erspan-id",
    "/native/monitor/session/type/erspan-source/destination/ip/dscp",
    "/native/monitor/session/type/erspan-source/destination/ip/ttl",
    "/native/monitor/session/type/erspan-source/destination/mtu",
    "/native/monitor/session/type/erspan-source/filter/sgt",
    "/native/monitor/session/type/erspan-source/filter/vlan/vlan1",
    "/native/monitor/session/type/erspan-source/header-type",
    "/native/monitor/session/type/erspan-source/source/vlan/direction",
    "/native/monitor/session/type/erspan-source/source/vlan/vlan1",
    "/native/monitor/session/type/local/filter/vlan/vlan1",
    "/native/monitor/session/type/local/source/vlan/direction",
    "/native/monitor/session/type/local/source/vlan/vlan1",
}


def main() -> int:
    records = load_jsonl(CORPUS / "holdout_v72.jsonl")
    if not records:
        print("no holdout_v72.jsonl records found")
        return 1
    for r in records:
        if r.get("split") != "held_out_v72":
            print(f"ERROR {r['id']}: split is {r.get('split')}")
            return 1
        blob = r["prompt"] + r["completion"]
        rec_path = r["fact"].get("path", r["fact"].get("edited_path"))
        if rec_path not in CTX_INVARIANT_PATHS:
            if not any(tok in blob for tok in HOLDOUT_TOKENS):
                print(f"ERROR {r['id']}: missing holdout reservation "
                      f"token (HOLD72MN / 10.98.0.1 / 7200)")
                return 1
        for marker in TRAIN_MARKERS:
            if marker in blob:
                print(f"ERROR {r['id']}: uses train marker "
                      f"{marker}")
                return 1
    prior = prior_prompts({"holdout_v72.jsonl",
                           "train_v72_additions.jsonl",
                           "dev_v72_additions.jsonl"})
    errors = check_records(records, "holdout_v72",
                           {"prior files": prior})
    print(f"holdout_v72: {len(records)} checked, {errors} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
