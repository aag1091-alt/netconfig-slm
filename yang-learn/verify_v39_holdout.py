#!/usr/bin/env python3
"""Independent verification of holdout-v39 (fresh checker code).

Checks: split field is held_out_v39 on every record; no TRAIN
name appears in any record; zero prompt overlap vs every
v1-v36 train/dev file, holdout-v3-v36, bench v1, test and the
yang-learn held_out / records files; yangson re-validation of
every on-disk instance file against the record's intended
verdict (+ expected node in the rejection detail for
invalids); yangson validity of every SR/TE before/after file;
independent apply-check for SR/TE.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_v39_common import (CORPUS, check_records, load_jsonl,
                               prior_prompts)

TRAIN_NAMES = ("IPSEC-CORE", "IPSEC-EDGE", "IPSEC-NEW",
               "IKEGRP-CORE", "IKEGRP-EDGE",
               "ISAPROF-CORE", "ISAPROF-EDGE",
               "DMAP-CORE", "DMAP-EDGE", "DMAP-NEW",
               "SSLAUTH-CORE", "SSLAUTH-EDGE",
               "SSLPROF-CORE", "SSLPROF-EDGE",
               "PKISRV-CORE", "PKISRV-EDGE",
               "TP-CORE", "TP-EDGE",
               "TOKEN-CORE", "TOKEN-EDGE",
               "GDOI-CORE", "GDOI-EDGE",
               "MAP-CORE", "MAP-EDGE")


def main() -> int:
    records = load_jsonl(CORPUS / "holdout_v39.jsonl")
    if not records:
        print("no holdout_v39.jsonl records found")
        return 1
    for r in records:
        if r.get("split") != "held_out_v39":
            print(f"ERROR {r['id']}: split is {r.get('split')}")
            return 1
        blob = r["prompt"] + r["completion"]
        for name in TRAIN_NAMES:
            if name in blob:
                print(f"ERROR {r['id']}: uses TRAIN name {name}")
                return 1
    prior = prior_prompts({"holdout_v39.jsonl",
                           "train_v39_additions.jsonl",
                           "dev_v39_additions.jsonl"})
    errors = check_records(records, "holdout_v39",
                           {"prior files": prior})
    print(f"holdout_v39: {len(records)} checked, {errors} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
