#!/usr/bin/env python3
"""Independent verifier for v4 SR/TE batches.

Fresh checker code: re-validates before/after instances with yangson
directly; applies each record's edits with an applier written here
(not the generator's); checks SR completion == after-state, TE
completion == the edit spec, prompt/state embedding, changed and
preserved path accounting, prompt uniqueness, and reservations.
Usage: verify_v4_srte.py [part ...]
"""
import json
import sys
from copy import deepcopy
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
CORPUS = HERE / "corpus"
BUNDLE = HERE.parent.parent / "bundles" / "xe-2621"
LIBRARY = HERE / "scoped-library.json"
MARKERS = ("198.51.100.", "203.0.113.", "2001:db8", "HO-VRF",
           "holdout-topo", "HOLDOUT-ACL", "EVAL-EDGE")


def load_jsonl(p):
    return [json.loads(l) for l in Path(p).read_text().splitlines()
            if l.strip()] if Path(p).exists() else []


def yangson_verdicts(files):
    from yangson import DataModel
    dm = DataModel.from_file(str(LIBRARY), [str(BUNDLE)])
    out = {}
    for fn in files:
        try:
            inst = dm.from_raw(json.loads(Path(fn).read_text()))
            inst.validate()
            out[fn] = "valid"
        except Exception:
            out[fn] = "invalid"
    return out


def pick(node, seg):
    if seg in node:
        return node[seg]
    for k in node:
        if k.endswith(":" + seg):
            return node[k]
    raise KeyError(seg)


def apply_edits(state, edits):
    """Verifier-side applier: independent implementation. Missing
    intermediate children are created on navigation for set/add_entry
    ({} for containers, [] for a list being added to) — the same
    documented semantics the edit spec implies."""
    root = next(iter(state))
    for e in edits:
        segs = [s for s in e["path"].split("/") if s][1:]
        keys = e.get("keys", {})
        op = e["op"]
        node = state[root]
        acc = "/native"
        todo = segs if op in ("add_entry", "remove_entry") \
            else segs[:-1]
        for idx, seg in enumerate(todo):
            if isinstance(node, list):
                k = keys[acc]
                node = next(x for x in node
                            if all(x.get(a) == b
                                   for a, b in k.items()))
            try:
                node = pick(node, seg)
            except KeyError:
                if op not in ("set", "add_entry"):
                    raise
                last = idx == len(todo) - 1
                node[seg] = [] if (last and op == "add_entry") else {}
                node = node[seg]
            acc += "/" + seg
        if op == "add_entry":
            assert isinstance(node, list), acc
            node.append(e["new"])
        elif op == "remove_entry":
            assert isinstance(node, list), acc
            k = keys.get(e["path"]) or e["target"]["key"]
            node[:] = [x for x in node
                       if not all(x.get(a) == b
                                  for a, b in k.items())]
        else:
            if isinstance(node, list):
                k = keys[acc]
                node = next(x for x in node
                            if all(x.get(a) == b
                                   for a, b in k.items()))
            if op == "set":
                node[segs[-1]] = e["new"]
            elif op == "unset":
                node.pop(segs[-1], None)
            else:
                raise ValueError(op)
    return state


def leaf_map(state):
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
    parts = sys.argv[1:] or ["srte_ip", "srte_acl_ospf"]
    records = []
    for name in parts:
        records += load_jsonl(CORPUS / "parts_v4" / f"{name}.jsonl")
    errors = []
    files = []
    for r in records:
        files.append(str(CORPUS / r["fact"]["before_file"]))
        files.append(str(CORPUS / r["fact"]["after_file"]))
    verdicts = yangson_verdicts(files)

    prior_prompts = set()
    for fn in ("train", "dev", "test", "benchmark",
               "train_v2_additions", "dev_v2_additions",
               "train_v3_additions", "dev_v3_additions",
               "held_out_v3", "holdout_v4"):
        for r in load_jsonl(CORPUS / f"{fn}.jsonl"):
            prior_prompts.add(r["prompt"])
    for fn in ("held_out.jsonl", "records.jsonl"):
        for r in load_jsonl(HERE / fn):
            prior_prompts.add(r["prompt"])
    for name in ("pm", "iv_ip", "iv_route"):
        for r in load_jsonl(CORPUS / "parts_v4" / f"{name}.jsonl"):
            prior_prompts.add(r["prompt"])

    seen = set()
    for r in records:
        rid = r["id"]
        if r["prompt"] in seen or r["prompt"] in prior_prompts:
            errors.append(f"{rid}: prompt collision")
        seen.add(r["prompt"])
        before = json.loads(
            Path(CORPUS / r["fact"]["before_file"]).read_text())
        after = json.loads(
            Path(CORPUS / r["fact"]["after_file"]).read_text())
        for tag, st in (("before", before), ("after", after)):
            fn = str(CORPUS / r["fact"][f"{tag}_file"])
            if verdicts[fn] != "valid":
                errors.append(f"{rid}: {tag} state not yangson-valid")
        if json.dumps(before, indent=1) not in r["prompt"]:
            errors.append(f"{rid}: prompt does not embed before "
                          f"state verbatim")
        try:
            applied = apply_edits(deepcopy(before),
                                  r["fact"]["edits"])
            if applied != after:
                errors.append(f"{rid}: independent apply != after")
        except Exception as exc:
            errors.append(f"{rid}: independent apply failed: {exc}")
        if r["family"] == "state_reconstruction":
            if r["completion"] != json.dumps(after, indent=1):
                errors.append(f"{rid}: SR completion != after state")
            bmap, amap = leaf_map(before), leaf_map(after)
            changed = sorted(p for p in set(bmap) | set(amap)
                             if bmap.get(p) != amap.get(p))
            preserved = sorted(p for p in bmap
                               if p in amap and bmap[p] == amap[p])
            if r["fact"]["changed_paths"] != changed:
                errors.append(f"{rid}: changed_paths mismatch")
            if r["fact"]["preserved_paths"] != preserved:
                errors.append(f"{rid}: preserved_paths mismatch")
        else:
            want = json.dumps({"edits": r["fact"]["edits"]},
                              indent=1)
            if r["completion"] != want:
                errors.append(f"{rid}: TE completion != edit spec")
        blob = r["prompt"] + r["completion"]
        for marker in MARKERS:
            if marker in blob:
                errors.append(f"{rid}: reserved marker {marker}")
    print(f"checked {len(records)} SR/TE records; "
          f"{len(errors)} errors")
    for e in errors[:30]:
        print("ERR:", e)
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
