#!/usr/bin/env python3
"""Independent verification of holdout-v124 (fresh checker code).

Checks: split field is held_out_v124 on every record; every record
carries the v124 holdout reservation (the interface name 1/0/24 —
quoted form, so the train name 1/0/2 is not a substring match —
or the 10.124.0.1 ip / 9000 pid dummy, whichever its list keys
draw). CTX_INVARIANT_PATHS is EMPTY for v124 by construction:
every FiftyGigabitEthernet class chain passes through the
FiftyGigabitEthernet list whose key is the interface name, so every
chain-built state differs between the train contexts (1/0/1 ..
1/0/3) and the holdout context (1/0/24); no waiver is needed.
No train-context interface name (quoted "1/0/1" / "1/0/2" /
"1/0/3") appears in any record; zero prompt overlap vs every
prior train/dev file, holdout-v3..v123, bench v1, test and the
yang-learn held_out / records files; yangson re-validation of
every on-disk instance file against the record's intended
verdict (+ expected node in the rejection detail for invalids);
yangson validity of every SR/TE before/after file; independent
apply-check for SR/TE.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_v124_common import (CORPUS, check_records, load_jsonl,
                               prior_prompts)

TRAIN_MARKERS = ('"1/0/1"', '"1/0/2"', '"1/0/3"')
HOLDOUT_TOKENS = ('"1/0/24"', "10.124.0.1", "9000")
CTX_INVARIANT_PATHS: set = set()


def main() -> int:
    records = load_jsonl(CORPUS / "holdout_v124.jsonl")
    if not records:
        print("no holdout_v124.jsonl records found")
        return 1
    for r in records:
        if r.get("split") != "held_out_v124":
            print(f"ERROR {r['id']}: split is {r.get('split')}")
            return 1
        blob = r["prompt"] + r["completion"]
        rec_path = r["fact"].get("path", r["fact"].get("edited_path"))
        if rec_path not in CTX_INVARIANT_PATHS:
            if not any(tok in blob for tok in HOLDOUT_TOKENS):
                print(f"ERROR {r['id']}: missing holdout reservation "
                      f"token (1/0/24 / 10.124.0.1 / 9000)")
                return 1
        for marker in TRAIN_MARKERS:
            if marker in blob:
                print(f"ERROR {r['id']}: uses train marker "
                      f"{marker}")
                return 1
    prior = prior_prompts({"holdout_v124.jsonl",
                           "train_v124_additions.jsonl",
                           "dev_v124_additions.jsonl"})
    errors = check_records(records, "holdout_v124",
                           {"prior files": prior})
    print(f"holdout_v124: {len(records)} checked, {errors} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
