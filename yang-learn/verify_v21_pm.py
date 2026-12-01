#!/usr/bin/env python3
"""Independent verifier for the v21 PM part (parts_v21/pm.jsonl).

Fresh checks: PM facts re-derived from pyang (wide load) and
compared field by field; zero prompt overlap with every earlier
file and with holdout_v21; no PM path used by any v1-v20 PM record;
train reservations (no reserved interface lists — Five/TwoGig from
v5, TwentyFiveGigE/HundredGigE from v6, BDI from v7, Ethernet from
v7/v8, BD-VIF from v8, Bundle/WPAN from v9,
Embedded-Service-Engine/Service-Engine from v10, Virtual-WPAN/AppNav-Compress from v11, L2LISP/Async from v12, GMPLS/LORAWAN from v13, SM/Group-Async from v14, AppNav-UnCompress/MFR from v15, Virtual-PPP/nve from v16, PRP-channel/HSR-ring from v17, Wlan-GigabitEthernet/vasileft from v18, vasiright/Ethernet-Internal from v19 (v20 and v21 add no new list: v20's holdout lists TwentyFiveGigE/BD-VIF were already reserved in v6/v8, and v21's TwoGigabitEthernet/Ethernet in v5 and v7/v8) — no
reserved-hash non-interface facts from either the v5 mod-17 slice
or the v6 mod-23 slice, no TEST-NET markers); interface paths only.
"""
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "coverage"))
import generate_coverage as GC
from schema_tools import leaf_facts, schema_path, DATA_KWS

CORPUS = HERE / "corpus"
BUNDLE = HERE.parent.parent / "bundles" / "xe-2621"
NO_TRAIN_LISTS = {"FiveGigabitEthernet", "TwoGigabitEthernet",
                  "TwentyFiveGigE", "HundredGigE", "BDI", "Ethernet",
                  "BD-VIF", "Bundle", "WPAN",
                  "Embedded-Service-Engine", "Service-Engine",
                  "Virtual-WPAN", "AppNav-Compress",
                  "L2LISP", "Async", "GMPLS", "LORAWAN",
                  "SM", "Group-Async",
                  "AppNav-UnCompress", "MFR",
                  "Virtual-PPP", "nve",
                  "PRP-channel", "HSR-ring",
                  "Wlan-GigabitEthernet", "vasileft",
                  "vasiright", "Ethernet-Internal"}
MARKERS = ("198.51.100.", "203.0.113.", "2001:db8", "HO-VRF",
           "holdout-topo", "HOLDOUT-ACL", "EVAL-EDGE")


def load_jsonl(p):
    return [json.loads(l) for l in Path(p).read_text().splitlines()
            if l.strip()] if Path(p).exists() else []


def reserved17(path: str) -> bool:
    return int(hashlib.sha256(path.encode()).hexdigest(), 16) % 17 == 0


def reserved6(path: str) -> bool:
    return (int(hashlib.sha256(path.encode()).hexdigest(), 16) % 23 == 0
            and not reserved17(path))


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v21" / "pm.jsonl")
    errors = []
    others = set()
    used_paths = set()
    names = ("train", "dev", "test", "benchmark",
             "train_v2_additions", "dev_v2_additions",
             "train_v3_additions", "dev_v3_additions",
             "train_v3_combined", "held_out_v3",
             "train_v4_additions", "dev_v4_additions",
             "holdout_v4", "train_v5_additions", "dev_v5_additions",
             "holdout_v5", "train_v6_additions", "dev_v6_additions",
             "holdout_v6", "train_v7_additions", "dev_v7_additions",
             "holdout_v7", "train_v8_additions", "dev_v8_additions",
             "holdout_v8", "train_v9_additions", "dev_v9_additions",
             "holdout_v9", "train_v10_additions", "dev_v10_additions",
             "holdout_v10", "holdout_v11",
             "train_v11_additions", "dev_v11_additions",
             "holdout_v12", "train_v12_additions",
             "dev_v12_additions", "holdout_v13",
             "train_v13_additions", "dev_v13_additions", "holdout_v14",
             "train_v14_additions", "dev_v14_additions", "holdout_v15",
             "train_v15_additions", "dev_v15_additions", "holdout_v16",
             "train_v16_additions", "dev_v16_additions", "holdout_v17",
             "train_v17_additions", "dev_v17_additions", "holdout_v18",
             "train_v18_additions", "dev_v18_additions", "holdout_v19",
             "train_v19_additions", "dev_v19_additions", "holdout_v20",
             "train_v20_additions", "dev_v20_additions", "holdout_v21")
    files = [CORPUS / f"{n}.jsonl" for n in names]
    files += [HERE / "held_out.jsonl", HERE / "records.jsonl"]
    files += sorted((CORPUS / "parts_v4").glob("*.jsonl"))
    files += sorted((CORPUS / "parts_v5").glob("*.jsonl"))
    files += sorted((CORPUS / "parts_v6").glob("*.jsonl"))
    files += sorted((CORPUS / "parts_v7").glob("*.jsonl"))
    files += sorted((CORPUS / "parts_v8").glob("*.jsonl"))
    files += sorted((CORPUS / "parts_v9").glob("*.jsonl"))
    files += sorted((CORPUS / "parts_v10").glob("*.jsonl"))
    files += sorted((CORPUS / "parts_v11").glob("*.jsonl"))
    files += sorted((CORPUS / "parts_v12").glob("*.jsonl"))
    files += sorted((CORPUS / "parts_v13").glob("*.jsonl"))
    files += sorted((CORPUS / "parts_v14").glob("*.jsonl"))
    files += sorted((CORPUS / "parts_v15").glob("*.jsonl"))
    files += sorted((CORPUS / "parts_v16").glob("*.jsonl"))
    files += sorted((CORPUS / "parts_v17").glob("*.jsonl"))
    files += sorted((CORPUS / "parts_v18").glob("*.jsonl"))
    files += sorted((CORPUS / "parts_v19").glob("*.jsonl"))
    files += sorted((CORPUS / "parts_v20").glob("*.jsonl"))
    files += [p for p in sorted((CORPUS / "parts_v21").glob("*.jsonl"))
              if p.name != "pm.jsonl"]
    for fn in files:
        for r in load_jsonl(fn):
            others.add(r["prompt"])
            if r["family"] == "path_meaning":
                used_paths.add(r["fact"].get("path"))
    seen = set()
    for r in records:
        if r["prompt"] in others:
            errors.append(f"{r['id']}: prompt overlaps another file")
        if r["prompt"] in seen:
            errors.append(f"{r['id']}: internal duplicate prompt")
        seen.add(r["prompt"])
        p = r["fact"]["path"]
        if p in used_paths:
            errors.append(f"{r['id']}: PM path already used: {p}")
        parts = p.split("/")
        if len(parts) > 3 and parts[2] == "interface":
            if parts[3] in NO_TRAIN_LISTS:
                errors.append(f"{r['id']}: reserved list {parts[3]}")
        else:
            errors.append(f"{r['id']}: non-interface PM path in v21")
            if reserved17(p) or reserved6(p):
                errors.append(f"{r['id']}: non-interface path in a "
                              f"reserved hash slice")
        blob = r["prompt"] + r["completion"]
        for mk in MARKERS:
            if mk in blob:
                errors.append(f"{r['id']}: reserved marker {mk}")
        if r.get("split") not in ("train", "dev"):
            errors.append(f"{r['id']}: bad split {r.get('split')}")

    wanted = {r["fact"]["path"] for r in records}
    ctx, _info, errs = GC.load_schema(BUNDLE)
    assert not errs, errs
    mod = ctx.get_module("Cisco-IOS-XE-native")
    facts = {}

    def visit(stmt):
        p = schema_path(stmt)
        if p in wanted:
            facts[p] = leaf_facts(stmt)

    def walk(stmt):
        for child in getattr(stmt, "i_children", []) or []:
            if child.keyword not in DATA_KWS:
                continue
            if child.keyword in ("leaf", "leaf-list"):
                visit(child)
            walk(child)

    for top in getattr(mod, "i_children", []) or []:
        if top.keyword in DATA_KWS:
            if top.keyword in ("leaf", "leaf-list"):
                visit(top)
            walk(top)
    for r in records:
        p = r["fact"]["path"]
        f = facts.get(p)
        if f is None:
            errors.append(f"{r['id']}: no fresh fact for {p}")
            continue
        expect = f["type"]
        if f["default"] is not None:
            expect += f" Default: {f['default']}."
        if f["description"]:
            expect += f" Meaning: {f['description']}"
        if r["completion"] != expect:
            errors.append(f"{r['id']}: completion mismatch at {p}")
        if r["fact"]["type"] != f["type"] or \
                r["fact"]["default"] != f["default"]:
            errors.append(f"{r['id']}: fact block mismatch at {p}")
    print(f"pm_v21: {len(records)} checked, {len(errors)} errors")
    for e in errors[:30]:
        print("  ERR", e)
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
