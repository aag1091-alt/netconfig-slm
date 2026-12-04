#!/usr/bin/env python3
"""Independent verification of holdout-v65 (fresh checker code).

Checks: split field is held_out_v65 on every record; every record
whose class state differs between the train and holdout contexts
carries a v65 holdout reservation token (the HOLD65VPN name, the
10.99.0.1 ip, or the 6500 pid dummy — whichever its list keys
draw); the 73 context-invariant classes (CTX_INVARIANT_PATHS
below: classes whose chain-built state is identical under the
train and holdout contexts — no list ancestor, or list keys
whose dummies are context-invariant, plan section 2)
produce identical states under both contexts, so for those, and
only those, the reservation check is waived and disjointness
rests on the disjoint value pools + the zero-overlap gate below;
no train-context marker (EXP65A / EXP65B / EXP65C) appears in any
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
from verify_v65_common import (CORPUS, check_records, load_jsonl,
                               prior_prompts)

TRAIN_MARKERS = ("EXP65A", "EXP65B", "EXP65C")
HOLDOUT_TOKENS = ("HOLD65VPN", "10.99.0.1", "6500")
CTX_INVARIANT_PATHS = {
    "/native/mpls/discovery/vpn/interval",
    "/native/mpls/export/interval",
    "/native/mpls/ip/ttl-expiration/pop",
    "/native/mpls/label/protocol",
    "/native/mpls/label/range/min",
    "/native/mpls/label/range/static/min",
    "/native/mpls/ldp/enable2/atm/control-mode",
    "/native/mpls/ldp/enable2/backoff/initial",
    "/native/mpls/ldp/enable2/discovery/hello/holdtime",
    "/native/mpls/ldp/enable2/discovery/hello/interval",
    "/native/mpls/ldp/enable2/discovery/targeted-hello/holdtime",
    "/native/mpls/ldp/enable2/discovery/targeted-hello/interval",
    "/native/mpls/ldp/enable2/graceful-restart/timers/forwarding-holding",
    "/native/mpls/ldp/enable2/graceful-restart/timers/max-recovery",
    "/native/mpls/ldp/enable2/graceful-restart/timers/neighbor-liveness",
    "/native/mpls/ldp/enable2/holdtime",
    "/native/mpls/ldp/enable2/igp/sync/holddown",
    "/native/mpls/ldp/enable2/logging/password/configuration/rate-limit",
    "/native/mpls/ldp/enable2/logging/password/rollover/rate-limit",
    "/native/mpls/ldp/enable2/maxhops",
    "/native/mpls/ldp/enable2/password/fallback/encryption-type",
    "/native/mpls/ldp/enable2/password/option/seq-num/seq-num",
    "/native/mpls/ldp/enable2/password/rollover/duration",
    "/native/mpls/ldp/enable2/router-id/interface/CEM-ACR",
    "/native/mpls/ldp/enable2/router-id/interface/Loopback",
    "/native/mpls/ldp/enable2/router-id/interface/MFR",
    "/native/mpls/ldp/session/protection/duration/holdup-time",
    "/native/mpls/ldp/session/protection/for/duration/holdup-time",
    "/native/mpls/oam/echo/jitter",
    "/native/mpls/oam/echo/revision",
    "/native/mpls/prefix-map/access-list",
    "/native/mpls/prefix-map/cos-map",
    "/native/mpls/prefix-map/nr",
    "/native/mpls/traffic-eng/auto-bw/timers/frequency",
    "/native/mpls/traffic-eng/auto-tunnel/backup/config/unnumbered-interface/CEM-ACR",
    "/native/mpls/traffic-eng/auto-tunnel/backup/config/unnumbered-interface/Loopback",
    "/native/mpls/traffic-eng/auto-tunnel/backup/config/unnumbered-interface/MFR",
    "/native/mpls/traffic-eng/auto-tunnel/backup/srlg/exclude",
    "/native/mpls/traffic-eng/auto-tunnel/backup/timers/removal/unused/duration",
    "/native/mpls/traffic-eng/auto-tunnel/backup/timers/removal/unused/interval",
    "/native/mpls/traffic-eng/auto-tunnel/backup/tunnel-num/min-max/min",
    "/native/mpls/traffic-eng/auto-tunnel/mesh/tunnel-num/min-max/min",
    "/native/mpls/traffic-eng/auto-tunnel/p2p/config/unnumbered-interface/CEM-ACR",
    "/native/mpls/traffic-eng/auto-tunnel/p2p/config/unnumbered-interface/Loopback",
    "/native/mpls/traffic-eng/auto-tunnel/p2p/config/unnumbered-interface/MFR",
    "/native/mpls/traffic-eng/auto-tunnel/p2p/tunnel-num/min-max/min",
    "/native/mpls/traffic-eng/auto-tunnel/primary/config/unnumbered-interface/CEM-ACR",
    "/native/mpls/traffic-eng/auto-tunnel/primary/config/unnumbered-interface/Loopback",
    "/native/mpls/traffic-eng/auto-tunnel/primary/config/unnumbered-interface/MFR",
    "/native/mpls/traffic-eng/auto-tunnel/primary/timers/removal/rerouted",
    "/native/mpls/traffic-eng/auto-tunnel/primary/tunnel-num/min-max/min",
    "/native/mpls/traffic-eng/ds-te/bc-model",
    "/native/mpls/traffic-eng/ds-te/mode",
    "/native/mpls/traffic-eng/ds-te/te-classes/te-class/class-type/priority",
    "/native/mpls/traffic-eng/ds-te/te-classes/te-class/class-type/type",
    "/native/mpls/traffic-eng/ds-te/te-classes/te-class/te-idx",
    "/native/mpls/traffic-eng/fast-reroute/timers/promotion",
    "/native/mpls/traffic-eng/link-management/timers/bandwidth-hold",
    "/native/mpls/traffic-eng/link-management/timers/periodic-flooding",
    "/native/mpls/traffic-eng/path-option/list/identifier/path-option/explicit/identifier/pnum",
    "/native/mpls/traffic-eng/path-option/list/identifier/path-option/po-num",
    "/native/mpls/traffic-eng/path-option/list/identifier/pol-num",
    "/native/mpls/traffic-eng/path-selection/invalidation/value",
    "/native/mpls/traffic-eng/path-selection/metric",
    "/native/mpls/traffic-eng/path-selection/tiebreaker",
    "/native/mpls/traffic-eng/reoptimize/timers/delay/after-frr",
    "/native/mpls/traffic-eng/reoptimize/timers/delay/cleanup",
    "/native/mpls/traffic-eng/reoptimize/timers/delay/installation",
    "/native/mpls/traffic-eng/reoptimize/timers/frequency",
    "/native/mpls/traffic-eng/topology/holddown/sigerr",
    "/native/mpls/traffic-eng/trace/buffer-size/error",
    "/native/mpls/traffic-eng/trace/buffer-size/event",
    "/native/mpls/traffic-eng/trace/buffer-size/warning",
}


def main() -> int:
    records = load_jsonl(CORPUS / "holdout_v65.jsonl")
    if not records:
        print("no holdout_v65.jsonl records found")
        return 1
    for r in records:
        if r.get("split") != "held_out_v65":
            print(f"ERROR {r['id']}: split is {r.get('split')}")
            return 1
        blob = r["prompt"] + r["completion"]
        rec_path = r["fact"].get("path", r["fact"].get("edited_path"))
        if rec_path not in CTX_INVARIANT_PATHS:
            if not any(tok in blob for tok in HOLDOUT_TOKENS):
                print(f"ERROR {r['id']}: missing holdout reservation "
                      f"token (HOLD65VPN / 10.99.0.1 / 6500)")
                return 1
        for marker in TRAIN_MARKERS:
            if marker in blob:
                print(f"ERROR {r['id']}: uses train marker "
                      f"{marker}")
                return 1
    prior = prior_prompts({"holdout_v65.jsonl",
                           "train_v65_additions.jsonl",
                           "dev_v65_additions.jsonl"})
    errors = check_records(records, "holdout_v65",
                           {"prior files": prior})
    print(f"holdout_v65: {len(records)} checked, {errors} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
