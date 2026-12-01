#!/usr/bin/env python3
"""Independent verifier for the v5 OSPFv3 IV part
(parts_v5/iv_o6.jsonl): raw yangson re-validation of every stored
instance (verdict, rejection class, expected node), plus train
domain checks (reserved pid 65000 / areas 50, 0.0.0.50 must not
appear except the deliberate out-of-range id cases)."""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "coverage"))
import gen_corpus as G

CORPUS = HERE / "corpus"
BUNDLE = HERE.parent.parent / "bundles" / "xe-2621"
LIBRARY = HERE / "scoped-library.json"
REJECTION = {"RawTypeError", "YangTypeError", "SchemaError",
             "SemanticError"}
TRAIN_PIDS = {1, 10, 100, 200}


def load_jsonl(p):
    return [json.loads(l) for l in Path(p).read_text().splitlines()
            if l.strip()] if Path(p).exists() else []


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v5" / "iv_o6.jsonl")
    errors = []
    idir = CORPUS / "instances_v5" / "iv5"
    files = sorted(p.name for p in idir.glob("*.json"))
    verdicts = G.run_validator(BUNDLE, LIBRARY, idir, files)
    for r in records:
        fn = Path(r["fact"]["instance_file"]).name
        v = verdicts.get(fn, {})
        intended = r["fact"]["intended_verdict"]
        if v.get("verdict") != intended:
            errors.append(f"{r['id']}: yangson {v.get('verdict')} "
                          f"!= intended {intended}")
        elif intended == "invalid":
            detail = v.get("detail") or ""
            m = re.match(r"(\w+Error)", detail)
            if not m or m.group(1) not in REJECTION:
                errors.append(f"{r['id']}: rejection class "
                              f"{detail[:40]}")
            elif r["fact"]["expected_node"] not in detail:
                errors.append(f"{r['id']}: expected node not in "
                              f"detail")
        inst = json.loads((idir / fn).read_text())
        proc = inst["Cisco-IOS-XE-native:native"]["router"][
            "Cisco-IOS-XE-ospfv3:ospfv3"][0]
        cls = r["fact"]["constraint_class"]
        if cls == "ospfv3_id_range":
            if proc["id"] not in TRAIN_PIDS | {0, 65536}:
                errors.append(f"{r['id']}: pid {proc['id']} outside "
                              f"train/tested set")
        elif proc["id"] not in TRAIN_PIDS:
            errors.append(f"{r['id']}: pid {proc['id']} not a train "
                          f"pid")
        for area in proc.get("area-config", []):
            if area["area-id"] in (50, "0.0.0.50"):
                errors.append(f"{r['id']}: reserved holdout area "
                              f"{area['area-id']} in train record")
    print(f"iv_o6_v5: {len(records)} checked, {len(errors)} errors")
    for e in errors[:30]:
        print("  ERR", e)
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
