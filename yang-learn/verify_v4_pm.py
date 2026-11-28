#!/usr/bin/env python3
"""Independent verifier for the v4 PM batch (parts_v4/pm.jsonl).

Fresh checker code (v3 discipline): re-derives every record's fact
from pyang over the wide load and compares type/default verbatim;
re-checks prompt format, completion construction, prompt uniqueness
against every earlier corpus file, and the plan's reservations.
Does not import gen_corpus_v4.
"""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "coverage"))
import generate_coverage as GC
from schema_tools import leaf_facts, schema_path, DATA_KWS

CORPUS = HERE / "corpus"
BUNDLE = HERE.parent.parent / "bundles" / "xe-2621"
MODEL = ("the IOS XE 26.2.1 native YANG model (Catalyst 9300 / cat9k "
         "module set)")
NO_TRAIN_LISTS = {"FiveGigabitEthernet", "TwoGigabitEthernet",
                  "TwentyFiveGigE", "HundredGigE"}
MARKERS = ("198.51.100.", "203.0.113.", "2001:db8", "HO-VRF",
           "holdout-topo", "HOLDOUT-ACL", "EVAL-EDGE")


def load_jsonl(p):
    return [json.loads(l) for l in Path(p).read_text().splitlines()
            if l.strip()] if Path(p).exists() else []


def main() -> int:
    part = CORPUS / "parts_v4" / "pm.jsonl"
    records = load_jsonl(part)
    errors = []

    # fresh pyang facts over the wide load
    ctx, _info, errs = GC.load_schema(BUNDLE)
    assert not errs, errs
    mod = ctx.get_module("Cisco-IOS-XE-native")
    fresh = {}

    def walk(stmt):
        for ch in getattr(stmt, "i_children", []) or []:
            if ch.keyword not in DATA_KWS:
                continue
            if ch.keyword in ("leaf", "leaf-list"):
                fresh[schema_path(ch)] = leaf_facts(ch)
            walk(ch)

    for top in getattr(mod, "i_children", []) or []:
        if top.keyword in DATA_KWS:
            if top.keyword in ("leaf", "leaf-list"):
                fresh[schema_path(top)] = leaf_facts(top)
            walk(top)

    prior_prompts = set()
    for fn in ("train", "dev", "test", "benchmark",
               "train_v2_additions", "dev_v2_additions",
               "train_v3_additions", "dev_v3_additions",
               "held_out_v3"):
        for r in load_jsonl(CORPUS / f"{fn}.jsonl"):
            prior_prompts.add(r["prompt"])
    for fn in ("held_out.jsonl", "records.jsonl"):
        for r in load_jsonl(HERE / fn):
            prior_prompts.add(r["prompt"])

    seen_ids, seen_prompts = set(), set()
    for r in records:
        rid = r["id"]
        if rid in seen_ids:
            errors.append(f"{rid}: duplicate id")
        seen_ids.add(rid)
        if r["prompt"] in seen_prompts:
            errors.append(f"{rid}: duplicate prompt in part")
        if r["prompt"] in prior_prompts:
            errors.append(f"{rid}: prompt collides with prior corpus")
        seen_prompts.add(r["prompt"])
        f = r["fact"]
        p = f["path"]
        want_prompt = (f"In {MODEL}, what is the type of the leaf "
                       f"at {p}?")
        if r["prompt"] != want_prompt:
            errors.append(f"{rid}: prompt format mismatch")
        src = fresh.get(p)
        if src is None:
            errors.append(f"{rid}: path not in pyang tree: {p}")
            continue
        if src["type"] != f["type"]:
            errors.append(f"{rid}: type mismatch: record "
                          f"{f['type']!r} vs pyang {src['type']!r}")
        if src["default"] != f["default"]:
            errors.append(f"{rid}: default mismatch")
        want_completion = src["type"]
        if src["default"] is not None:
            want_completion += f" Default: {src['default']}."
        if src["description"]:
            want_completion += f" Meaning: {src['description']}"
        if r["completion"] != want_completion:
            errors.append(f"{rid}: completion mismatch")
        m = re.match(r"^/native/interface/([^/]+)/", p)
        if m and m.group(1) in NO_TRAIN_LISTS:
            errors.append(f"{rid}: reserved interface list {m.group(1)}")
        blob = r["prompt"] + r["completion"]
        for marker in MARKERS:
            if marker in blob:
                errors.append(f"{rid}: reserved marker {marker}")
        if r.get("split") not in ("train", "dev"):
            errors.append(f"{rid}: bad split {r.get('split')}")
        if r["source"]["module"] != src["source"]["module"]:
            errors.append(f"{rid}: source module mismatch")
    print(f"checked {len(records)} PM records; "
          f"{len(errors)} errors")
    for e in errors[:30]:
        print("ERR:", e)
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
