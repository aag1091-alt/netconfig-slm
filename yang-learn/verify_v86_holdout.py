#!/usr/bin/env python3
"""Independent verification of holdout-v86 (fresh checker code).

Checks: split field is held_out_v86 on every record; every record whose class state differs between the train and
holdout contexts carries a v86 holdout reservation token (the
HOLD86SYS name, the 10.98.0.1 ip, or the 8600 pid dummy —
whichever its list keys draw); the 36 classes listed in
CTX_INVARIANT_PATHS below are context-invariant (their
chain-built state is identical under the train and holdout
contexts — plan section 2; computed by direct state comparison
under both contexts, 2026-12-05), so for those the reservation check is
waived and disjointness rests on the disjoint value pools + the
zero-overlap gate below;
no train-context marker (EXP86A / EXP86B / EXP86C) appears in any
record; zero prompt overlap vs every v1-v85 train/dev file,
holdout-v3-v85, bench v1, test and the yang-learn held_out /
records files; yangson re-validation of every on-disk instance
file against the record's intended verdict (+ expected node in
the rejection detail for invalids); yangson validity of every
SR/TE before/after file; independent apply-check for SR/TE.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_v86_common import (CORPUS, check_records, load_jsonl,
                               prior_prompts)

TRAIN_MARKERS = ("EXP86A", "EXP86B", "EXP86C")
HOLDOUT_TOKENS = ("HOLD86SYS", "10.98.0.1", "8600")
CTX_INVARIANT_PATHS = {
    "/native/archive/log/config/logging/size",
    "/native/archive/log/config/notify/syslog/contenttype",
    "/native/archive/maximum",
    "/native/archive/time-period",
    "/native/exception/crashinfo/buffersize",
    "/native/exception/crashinfo/maximum/files",
    "/native/memory/chunk/siblings/threshold",
    "/native/memory/free/low-watermark/IO",
    "/native/memory/free/low-watermark/processor",
    "/native/memory/reserve/critical/memory-range",
    "/native/memory/statistics/history/table",
    "/native/process/cpu/extended/history",
    "/native/process/cpu/statistics/limit/entry-percentage/entry-range",
    "/native/process/cpu/statistics/limit/entry-percentage/size",
    "/native/process/cpu/threshold/type/interrupt/rising/cpu-range/cpu-range",
    "/native/process/cpu/threshold/type/interrupt/rising/cpu-range/interval/cpu-range/cpu-range",
    "/native/process/cpu/threshold/type/interrupt/rising/cpu-range/interval/cpu-range/falling/cpu-range/cpu-range",
    "/native/process/cpu/threshold/type/interrupt/rising/cpu-range/interval/cpu-range/falling/cpu-range/interval",
    "/native/process/cpu/threshold/type/process/rising/cpu-range/cpu-range",
    "/native/process/cpu/threshold/type/process/rising/cpu-range/interval/cpu-range/cpu-range",
    "/native/process/cpu/threshold/type/process/rising/cpu-range/interval/cpu-range/falling/cpu-range/cpu-range",
    "/native/process/cpu/threshold/type/process/rising/cpu-range/interval/cpu-range/falling/cpu-range/interval",
    "/native/process/cpu/threshold/type/total/rising/cpu-range/cpu-range",
    "/native/process/cpu/threshold/type/total/rising/cpu-range/interval/cpu-range/cpu-range",
    "/native/process/cpu/threshold/type/total/rising/cpu-range/interval/cpu-range/falling/cpu-range/cpu-range",
    "/native/process/cpu/threshold/type/total/rising/cpu-range/interval/cpu-range/falling/cpu-range/interval",
    "/native/scheduler/allocate/interrupt-time",
    "/native/scheduler/allocate/process-time",
    "/native/scheduler/interval",
    "/native/scheduler/runtime/netinput",
    "/native/service/counters/max/age",
    "/native/service/heartbeat/fatal-count",
    "/native/service/heartbeat/interrupt-interval",
    "/native/service/heartbeat/interrupt-max",
    "/native/service/heartbeat/transmit-interval",
    "/native/service/heartbeat/warning-timeout",
}


def main() -> int:
    records = load_jsonl(CORPUS / "holdout_v86.jsonl")
    if not records:
        print("no holdout_v86.jsonl records found")
        return 1
    for r in records:
        if r.get("split") != "held_out_v86":
            print(f"ERROR {r['id']}: split is {r.get('split')}")
            return 1
        blob = r["prompt"] + r["completion"]
        rec_path = r["fact"].get("path", r["fact"].get("edited_path"))
        if rec_path not in CTX_INVARIANT_PATHS:
            if not any(tok in blob for tok in HOLDOUT_TOKENS):
                print(f"ERROR {r['id']}: missing holdout reservation "
                      f"token (HOLD86SYS / 10.98.0.1 / 8600)")
                return 1
        for marker in TRAIN_MARKERS:
            if marker in blob:
                print(f"ERROR {r['id']}: uses train marker "
                      f"{marker}")
                return 1
    prior = prior_prompts({"holdout_v86.jsonl",
                           "train_v86_additions.jsonl",
                           "dev_v86_additions.jsonl"})
    errors = check_records(records, "holdout_v86",
                           {"prior files": prior})
    print(f"holdout_v86: {len(records)} checked, {errors} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
