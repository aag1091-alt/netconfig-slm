#!/usr/bin/env python3
"""Independent verification of holdout-v258 (fresh checker code).

Checks: split field is held_out_v258 on every record; every record
carries the v258 holdout reservation (the interface name name 24 —
quoted form, so the train name 2 is not a substring match —
or the 10.99.58.1 ip / 9000 pid dummy, whichever its list keys
draw). CTX_INVARIANT_PATHS is EMPTY for v258 by construction:
every Multilink class chain passes through the
Multilink list whose key is the interface name, so every
chain-built state differs between the train contexts (1 ..
3) and the holdout context (name 24); no waiver is needed.
No train-context interface name (quoted "1" / "2" /
"3") appears in any record; zero prompt overlap vs every
prior train/dev file, holdout-v3..v241, bench v1, test and the
yang-learn held_out / records files; yangson re-validation of
every on-disk instance file against the record's intended
verdict (+ expected node in the rejection detail for invalids);
yangson validity of every SR/TE before/after file; independent
apply-check for SR/TE.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_v258_common import (CORPUS, check_records, load_jsonl,
                               prior_prompts)

TRAIN_MARKERS = ('"1"', '"2"', '"3"')
HOLDOUT_TOKENS = ('"name": 24', "10.99.58.1", "9000")
CTX_INVARIANT_PATHS: set = set()


def main() -> int:
    records = load_jsonl(CORPUS / "holdout_v258.jsonl")
    if not records:
        print("no holdout_v258.jsonl records found")
        return 1
    for r in records:
        if r.get("split") != "held_out_v258":
            print(f"ERROR {r['id']}: split is {r.get('split')}")
            return 1
        blob = r["prompt"] + r["completion"]
        rec_path = r["fact"].get("path", r["fact"].get("edited_path"))
        if rec_path not in CTX_INVARIANT_PATHS:
            if not any(tok in blob for tok in HOLDOUT_TOKENS):
                print(f"ERROR {r['id']}: missing holdout reservation "
                      f"token (name 24 / 10.99.58.1 / 9000)")
                return 1
        for marker in TRAIN_MARKERS:
            if marker in blob:
                print(f"ERROR {r['id']}: uses train marker "
                      f"{marker}")
                return 1
    prior = prior_prompts({"holdout_v258.jsonl",
                           "train_v258_additions.jsonl",
                           "dev_v258_additions.jsonl"})
    errors = check_records(records, "holdout_v258",
                           {"prior files": prior})
    print(f"holdout_v258: {len(records)} checked, {errors} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
