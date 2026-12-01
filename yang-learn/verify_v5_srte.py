#!/usr/bin/env python3
"""Independent verifier for the v5 OSPFv3 SR/TE part
(parts_v5/srte_o6.jsonl): yangson re-validates every before/after
state; edits are re-applied with the independent applier from
verify_v4_srte and compared to the after-states; SR completions
must equal the after-states; changed/preserved path accounting is
recomputed from the states."""
import json
import sys
from copy import deepcopy
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "coverage"))
import gen_corpus as G
from verify_v4_srte import apply_edits

CORPUS = HERE / "corpus"
BUNDLE = HERE.parent.parent / "bundles" / "xe-2621"
LIBRARY = HERE / "scoped-library.json"


def load_jsonl(p):
    return [json.loads(l) for l in Path(p).read_text().splitlines()
            if l.strip()] if Path(p).exists() else []


def leaf_map(state) -> dict:
    out = {}

    def walk(node, path):
        if isinstance(node, dict):
            for k, v in node.items():
                walk(v, f"{path}/{k}")
        elif isinstance(node, list):
            if node and all(not isinstance(x, (dict, list))
                            for x in node):
                out[path] = node
            for i, v in enumerate(node):
                walk(v, f"{path}[{i}]")
        else:
            out[path] = node

    root = next(iter(state))
    walk(state[root], f"/{root}")
    return out


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v5" / "srte_o6.jsonl")
    errors = []
    idir = CORPUS / "instances_v5" / "srte5"
    files = sorted(p.name for p in idir.glob("*.json"))
    verdicts = G.run_validator(BUNDLE, LIBRARY, idir, files)
    for r in records:
        bf = Path(r["fact"]["before_file"]).name
        af = Path(r["fact"]["after_file"]).name
        for fn in (bf, af):
            if verdicts.get(fn, {}).get("verdict") != "valid":
                errors.append(f"{r['id']}: {fn} not yangson-valid")
        before = json.loads((idir / bf).read_text())
        after = json.loads((idir / af).read_text())
        try:
            applied = apply_edits(deepcopy(before),
                                  r["fact"]["edits"])
            if applied != after:
                errors.append(f"{r['id']}: independent apply != "
                              f"after-state")
        except Exception as e:
            errors.append(f"{r['id']}: independent apply error {e}")
        if r["family"] == "state_reconstruction":
            if json.loads(r["completion"]) != after:
                errors.append(f"{r['id']}: SR completion != "
                              f"after-state")
            bmap, amap = leaf_map(before), leaf_map(after)
            changed = sorted(p for p in set(bmap) | set(amap)
                             if bmap.get(p) != amap.get(p))
            preserved = sorted(p for p in bmap
                               if p in amap and bmap[p] == amap[p])
            if r["fact"]["changed_paths"] != changed:
                errors.append(f"{r['id']}: changed_paths mismatch")
            if r["fact"]["preserved_paths"] != preserved:
                errors.append(f"{r['id']}: preserved_paths mismatch")
    print(f"srte_o6_v5: {len(records)} checked, "
          f"{len(errors)} errors")
    for e in errors[:30]:
        print("  ERR", e)
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
