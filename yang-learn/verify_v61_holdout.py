#!/usr/bin/env python3
"""Independent verification of holdout-v61 (fresh checker code).

Checks: split field is held_out_v61 on every record; every record
whose class chain contains a list carries the v61 holdout
reservation (list key name "HOLD61MAP" — every list-bearing GO
class chain contains a name-keyed list, plan §2); the 35
no-list-ancestor classes (NO_LIST_PATHS below) have no list in
their chain, so their states carry no context dummy — for those,
and only those, the reservation check is waived and disjointness
rests on the disjoint value pools + the zero-overlap gate below;
no train-context marker (EXP61A / EXP61B / EXP61C) appears in any
record; zero prompt overlap vs every v1–v60 train/dev file,
holdout-v3–v60, bench v1, test and the yang-learn held_out /
records files; yangson re-validation of every on-disk instance
file against the record's intended verdict (+ expected node in
the rejection detail for invalids); yangson validity of every
SR/TE before/after file; independent apply-check for SR/TE.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_v61_common import (CORPUS, check_records, load_jsonl,
                               prior_prompts)

TRAIN_MARKERS = ("EXP61A", "EXP61B", "EXP61C")
NO_LIST_PATHS = {
    "/native/parameter-map/type/cws-tunnel/global/whitelist/download/interval",
    "/native/parameter-map/type/inspect-global-deprecate/inspect/global/log/flow-export/template/timeout-rate",
    "/native/parameter-map/type/inspect-global-deprecate/inspect/global/max-incomplete/half-open-sessions/aggressive-aging/high-percent",
    "/native/parameter-map/type/inspect-global-deprecate/inspect/global/max-incomplete/half-open-sessions/aggressive-aging/low-percent",
    "/native/parameter-map/type/inspect-global-deprecate/inspect/global/max-incomplete/half-open-sessions/number",
    "/native/parameter-map/type/inspect-global-deprecate/inspect/global/max-incomplete/icmp",
    "/native/parameter-map/type/inspect-global-deprecate/inspect/global/max-incomplete/tcp",
    "/native/parameter-map/type/inspect-global-deprecate/inspect/global/max-incomplete/udp",
    "/native/parameter-map/type/inspect-global-deprecate/inspect/global/per-box/aggressive-aging/high-percent",
    "/native/parameter-map/type/inspect-global-deprecate/inspect/global/per-box/aggressive-aging/low-percent",
    "/native/parameter-map/type/inspect-global-deprecate/inspect/global/per-box/max-incomplete/half-open-sessions/aggressive-aging/high-percent",
    "/native/parameter-map/type/inspect-global-deprecate/inspect/global/per-box/max-incomplete/half-open-sessions/aggressive-aging/low-percent",
    "/native/parameter-map/type/inspect-global-deprecate/inspect/global/per-box/max-incomplete/half-open-sessions/number",
    "/native/parameter-map/type/inspect-global-deprecate/inspect/global/per-box/max-incomplete/icmp",
    "/native/parameter-map/type/inspect-global-deprecate/inspect/global/per-box/max-incomplete/tcp",
    "/native/parameter-map/type/inspect-global-deprecate/inspect/global/per-box/max-incomplete/udp",
    "/native/parameter-map/type/inspect-global-deprecate/inspect/global/per-box/tcp/syn-flood/limit",
    "/native/parameter-map/type/inspect-global-deprecate/inspect/global/session/packet",
    "/native/parameter-map/type/inspect-global-deprecate/inspect/global/session/total",
    "/native/parameter-map/type/inspect-global-deprecate/inspect/global/tcp/syn-flood/limit",
    "/native/parameter-map/type/inspect-global/aggressive-aging/high-percent",
    "/native/parameter-map/type/inspect-global/aggressive-aging/low-percent",
    "/native/parameter-map/type/inspect-global/max-incomplete/half-open-sessions/aggressive-aging/high-percent",
    "/native/parameter-map/type/inspect-global/max-incomplete/half-open-sessions/aggressive-aging/low-percent",
    "/native/parameter-map/type/inspect-global/max-incomplete/half-open-sessions/number",
    "/native/parameter-map/type/inspect-global/max-incomplete/icmp",
    "/native/parameter-map/type/inspect-global/max-incomplete/tcp",
    "/native/parameter-map/type/inspect-global/max-incomplete/udp",
    "/native/parameter-map/type/inspect-global/tcp/syn-flood/limit",
    "/native/parameter-map/type/webauth-global/webauth/global/http/port",
    "/native/parameter-map/type/webauth-global/webauth/global/max-http-conns",
    "/native/parameter-map/type/webauth-global/webauth/global/sleeping-client/timeout",
    "/native/parameter-map/type/webauth-global/webauth/global/timeout/fin-wait/msec",
    "/native/parameter-map/type/webauth-global/webauth/global/timeout/init-state/sec",
    "/native/parameter-map/type/webauth-global/webauth/global/watch-list/dynamic-expiry-timeout",
}


def main() -> int:
    records = load_jsonl(CORPUS / "holdout_v61.jsonl")
    if not records:
        print("no holdout_v61.jsonl records found")
        return 1
    for r in records:
        if r.get("split") != "held_out_v61":
            print(f"ERROR {r['id']}: split is {r.get('split')}")
            return 1
        blob = r["prompt"] + r["completion"]
        rec_path = r["fact"].get("path", r["fact"].get("edited_path"))
        if rec_path not in NO_LIST_PATHS:
            if '"name": "HOLD61MAP"' not in blob:
                print(f"ERROR {r['id']}: missing holdout reservation "
                      f"name HOLD61MAP")
                return 1
        for marker in TRAIN_MARKERS:
            if marker in blob:
                print(f"ERROR {r['id']}: uses train marker "
                      f"{marker}")
                return 1
    prior = prior_prompts({"holdout_v61.jsonl",
                           "train_v61_additions.jsonl",
                           "dev_v61_additions.jsonl"})
    errors = check_records(records, "holdout_v61",
                           {"prior files": prior})
    print(f"holdout_v61: {len(records)} checked, {errors} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
