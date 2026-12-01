#!/usr/bin/env python3
"""Independent verifier for holdout-v21 (corpus/holdout_v21.jsonl).

Fresh checks (no gen_corpus_v20 logic):
- ZERO prompt overlap with every v1-v20 corpus file/part/holdout,
  the v1-v20 train/dev additions and parts, and benchmark; internal
  uniqueness; split == held_out_v21; family == path_meaning only;
  no PM path used by any earlier PM record.
- PM facts re-derived from pyang (wide load) and compared field by
  field; every interface PM path must sit at the already-reserved
  TwoGigabitEthernet / Ethernet lists (fewest PM paths used so far
  among the already train-excluded lists for v21 — 45 distinct
  used paths each, all other paths unused).
"""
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
HO_LISTS = {"TwoGigabitEthernet", "Ethernet"}


def load_jsonl(p):
    return [json.loads(l) for l in Path(p).read_text().splitlines()
            if l.strip()] if Path(p).exists() else []


def fresh_facts(wanted: set) -> dict:
    ctx, _info, errs = GC.load_schema(BUNDLE)
    assert not errs, errs
    mod = ctx.get_module("Cisco-IOS-XE-native")
    out = {}

    def visit(stmt):
        p = schema_path(stmt)
        if p in wanted:
            out[p] = leaf_facts(stmt)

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
    return out


def main() -> int:
    records = load_jsonl(CORPUS / "holdout_v21.jsonl")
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
             "holdout_v10", "train_v11_additions", "dev_v11_additions",
             "holdout_v11", "train_v12_additions", "dev_v12_additions",
             "holdout_v12", "train_v13_additions", "dev_v13_additions",
             "holdout_v13",
             "train_v14_additions", "dev_v14_additions",
             "holdout_v14",
             "train_v15_additions", "dev_v15_additions",
             "holdout_v15",
             "train_v16_additions", "dev_v16_additions",
             "holdout_v16",
             "train_v17_additions", "dev_v17_additions",
             "holdout_v17",
             "train_v18_additions", "dev_v18_additions",
             "holdout_v18",
             "train_v19_additions", "dev_v19_additions",
             "holdout_v19",
             "train_v20_additions", "dev_v20_additions",
             "holdout_v20")
    for fn in names:
        for r in load_jsonl(CORPUS / f"{fn}.jsonl"):
            others.add(r["prompt"])
            if r["family"] == "path_meaning":
                used_paths.add(r["fact"].get("path"))
    for fn in ("held_out.jsonl", "records.jsonl"):
        for r in load_jsonl(HERE / fn):
            others.add(r["prompt"])
    for p in sorted((CORPUS / "parts_v4").glob("*.jsonl")) + \
            sorted((CORPUS / "parts_v5").glob("*.jsonl")) + \
            sorted((CORPUS / "parts_v6").glob("*.jsonl")) + \
            sorted((CORPUS / "parts_v7").glob("*.jsonl")) + \
            sorted((CORPUS / "parts_v8").glob("*.jsonl")) + \
            sorted((CORPUS / "parts_v9").glob("*.jsonl")) + \
            sorted((CORPUS / "parts_v10").glob("*.jsonl")) + \
            sorted((CORPUS / "parts_v11").glob("*.jsonl")) + \
            sorted((CORPUS / "parts_v12").glob("*.jsonl")) + \
            sorted((CORPUS / "parts_v13").glob("*.jsonl")) + \
            sorted((CORPUS / "parts_v14").glob("*.jsonl")) + \
            sorted((CORPUS / "parts_v15").glob("*.jsonl")) + \
            sorted((CORPUS / "parts_v16").glob("*.jsonl")) + \
            sorted((CORPUS / "parts_v17").glob("*.jsonl")) + \
            sorted((CORPUS / "parts_v18").glob("*.jsonl")) + \
            sorted((CORPUS / "parts_v19").glob("*.jsonl")) + \
            sorted((CORPUS / "parts_v20").glob("*.jsonl")) + \
            sorted((CORPUS / "parts_v21").glob("*.jsonl")):
        for r in load_jsonl(p):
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
        if r.get("split") != "held_out_v21":
            errors.append(f"{r['id']}: split != held_out_v21")
        if r["family"] != "path_meaning":
            errors.append(f"{r['id']}: non-PM family in v21 holdout")
        if r["fact"].get("path") in used_paths:
            errors.append(f"{r['id']}: PM path already used")

    pm = [r for r in records if r["family"] == "path_meaning"]
    facts = fresh_facts({r["fact"]["path"] for r in pm})
    for r in pm:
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
            errors.append(f"{r['id']}: completion mismatch")
        parts = p.split("/")
        if len(parts) > 3 and parts[2] == "interface":
            if parts[3] not in HO_LISTS:
                errors.append(f"{r['id']}: interface PM at "
                              f"non-reserved list {parts[3]}")
        else:
            errors.append(f"{r['id']}: non-interface PM in v20 "
                          f"holdout (interface-only tranche)")

    print(f"holdout_v21: {len(records)} checked, "
          f"{len(errors)} errors")
    for e in errors[:30]:
        print("  ERR", e)
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
