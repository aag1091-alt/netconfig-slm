#!/usr/bin/env python3
"""Independent verification for corpus v98 (composition tranche 1).

Fresh checker code — it does NOT import gen_corpus_v98. It reloads
the three shipped files and re-derives everything:

1. prompt overlap: every v98 prompt (holdout, train, dev) must be
   disjoint from every earlier split/holdout/benchmark prompt and
   from the other v98 files;
2. reservation audit: holdout targets are 1/0/23 / 1/0/24 only and
   every VLAN id appearing in a holdout state or edit is in
   901-999; train/dev targets and VLAN ids stay out of that space;
3. apply check: this file's own applier applies each record's
   fact.edits to the stored before-instance and must reproduce the
   stored after-instance exactly (canonical JSON equality);
4. preservation: this file's own leaf flattener recomputes the
   S->S' diff and it must equal the intended diff derived here from
   the edit set (removed must be empty);
5. yangson: validate_instances.py (yangson 1.7.9, scoped library
   unmodified) must return "valid" for every before- and
   after-instance.

Exit 0 and "0 errors" only if all checks pass.
"""
from __future__ import annotations

import json
import subprocess
import sys
from copy import deepcopy
from pathlib import Path

HERE = Path(__file__).resolve().parent
CORPUS = HERE / "corpus"
BUNDLE = HERE.parent.parent / "bundles" / "xe-2621"
LIBRARY = HERE / "scoped-library.json"
ROOT_KEY = "Cisco-IOS-XE-native:native"
SW = "Cisco-IOS-XE-switch"

FILES = {"holdout": CORPUS / "holdout_v98.jsonl",
         "train": CORPUS / "train_v98_additions.jsonl",
         "dev": CORPUS / "dev_v98_additions.jsonl"}

errors: list[str] = []


def err(msg):
    errors.append(msg)
    print("ERROR:", msg)


def load_jsonl(p):
    return [json.loads(l) for l in p.read_text().splitlines() if l.strip()]


# ------------------------------------------------------- own applier
def find_key(node, seg, parent_key=None):
    if seg in node:
        return seg
    hits = [k for k in node if k.rsplit(":", 1)[-1] == seg]
    if len(hits) == 1:
        return hits[0]
    if not hits:
        if parent_key and ":" in parent_key:
            return parent_key.split(":")[0] + ":" + seg
        prefs = {k.split(":")[0] for k in node if ":" in k}
        if len(prefs) == 1:
            return f"{prefs.pop()}:{seg}"
    raise KeyError(f"cannot resolve {seg!r} among {sorted(node)}")


def apply_mine(state, edits):
    st = deepcopy(state)
    root = st[ROOT_KEY]
    for e in edits:
        segs = [s for s in e["path"].split("/") if s][1:]
        if e["op"] == "add_entry":
            node, pk = root, None
            for seg in segs[:-1]:
                k = find_key(node, seg, pk)
                node, pk = node[k], k
            lk = find_key(node, segs[-1], pk)
            node.setdefault(lk, []).append(deepcopy(e["new"]))
            continue
        key = e["target"]["key"]
        node, pk = root, None
        for seg in segs[:-1]:
            if isinstance(node, list):
                node = next(x for x in node
                            if all(x.get(k) == v
                                   for k, v in key.items()))
            k = find_key(node, seg, pk)
            node = node.setdefault(k, {})
            pk = k
        if isinstance(node, list):
            node = next(x for x in node
                        if all(x.get(k) == v for k, v in key.items()))
        node[find_key(node, segs[-1], pk)] = deepcopy(e["new"])
    return st


# ---------------------------------------------------- own leaf diff
def flatten_mine(state):
    out = {}
    stack = [(state, "")]
    while stack:
        node, prefix = stack.pop()
        if isinstance(node, dict):
            if not node:
                out[prefix] = {}
                continue
            for k in sorted(node, reverse=True):
                stack.append((node[k],
                              f"{prefix}/{k}" if prefix else k))
        elif isinstance(node, list):
            for i in range(len(node) - 1, -1, -1):
                elem = node[i]
                tag = i
                if isinstance(elem, dict):
                    for kk in ("name", "vlan-id"):
                        if kk in elem and not isinstance(
                                elem[kk], (dict, list)):
                            tag = elem[kk]
                            break
                stack.append((elem, f"{prefix}[{tag}]"))
        else:
            out[prefix] = node
    return out


def diff_mine(before, after):
    b, a = flatten_mine(before), flatten_mine(after)
    return (
        sorted((p, json.dumps(a[p], sort_keys=True))
               for p in a if p not in b),
        sorted((p, json.dumps(b[p], sort_keys=True))
               for p in b if p not in a),
        sorted((p, json.dumps(b[p], sort_keys=True),
                json.dumps(a[p], sort_keys=True))
               for p in a if p in b and a[p] != b[p]))


def intended_mine(edits, target):
    gi = (f"{ROOT_KEY}/interface/GigabitEthernet[{target}]"
          f"/switchport-config/switchport")
    added, modified = [], []
    for e in edits:
        if e["op"] == "add_entry":
            v = e["new"]["vlan-id"]
            added.append((f"{ROOT_KEY}/vlan/Cisco-IOS-XE-vlan:"
                          f"configuration-entry[{v}]/vlan-id",
                          json.dumps(v)))
        else:
            seg = ("access" if e["path"].endswith(
                "/access/vlan/vlan") else "voice")
            p = f"{gi}/{SW}:{seg}/{SW}:vlan/{SW}:vlan"
            if e["old"] is None:
                added.append((p, json.dumps(e["new"])))
            else:
                modified.append((p, json.dumps(e["old"]),
                                 json.dumps(e["new"])))
    return sorted(added), [], sorted(modified)


def vlans_in(obj, acc):
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k == "vlan-id" and isinstance(v, str):
                acc.add(int(v))
            else:
                vlans_in(v, acc)
    elif isinstance(obj, list):
        for x in obj:
            vlans_in(x, acc)
    return acc


def main():
    splits = {name: load_jsonl(p) for name, p in FILES.items()}
    for name, recs in splits.items():
        print(f"{name}: {len(recs)} records")

    # 1. overlap
    prior = {}
    for p in sorted(CORPUS.glob("*.jsonl")):
        if "_v98" in p.name:
            continue
        for r in load_jsonl(p):
            if "prompt" in r:
                prior[r["prompt"]] = p.name
    print(f"prior prompts: {len(prior)}")
    seen98 = {}
    for name, recs in splits.items():
        for r in recs:
            pr = r["prompt"]
            if pr in prior:
                err(f"{r['id']}: prompt overlaps prior file "
                    f"{prior[pr]}")
            if pr in seen98:
                err(f"{r['id']}: prompt overlaps v98 record "
                    f"{seen98[pr]}")
            seen98[pr] = r["id"]
    # completions must also be internally consistent: parse + edits
    for name, recs in splits.items():
        for r in recs:
            comp = json.loads(r["completion"])
            if comp.get("edits") != r["fact"]["edits"]:
                err(f"{r['id']}: completion edits != fact edits")
            n = r["fact"]["composition"]["edit_count"]
            if not (2 <= n <= 4) or len(comp["edits"]) != n:
                err(f"{r['id']}: edit_count {n} inconsistent")

    # 2. reservations
    for r in splits["holdout"]:
        c = r["fact"]["composition"]
        if c["target_interface"] not in ("1/0/23", "1/0/24"):
            err(f"{r['id']}: holdout target "
                f"{c['target_interface']} not reserved")
        before = json.loads((CORPUS / r["fact"]["before_file"])
                            .read_text())
        vs = vlans_in(before, set())
        vs |= {c["data_vlan"]} | ({c["voice_vlan"]}
                                  if c["voice_vlan"] else set())
        bad = [v for v in vs if not (901 <= v <= 999)]
        if bad:
            err(f"{r['id']}: holdout VLAN ids outside 901-999: {bad}")
    for name in ("train", "dev"):
        for r in splits[name]:
            c = r["fact"]["composition"]
            if c["target_interface"] in ("1/0/23", "1/0/24"):
                err(f"{r['id']}: {name} uses holdout target "
                    f"{c['target_interface']}")
            for v in (c["data_vlan"], c["voice_vlan"]):
                if v is not None and v >= 900:
                    err(f"{r['id']}: {name} VLAN {v} in holdout band")

    # 3+4. apply + preservation, 5. yangson (collected below)
    inst_files = []
    for name, recs in splits.items():
        for r in recs:
            bf, af = (CORPUS / r["fact"]["before_file"],
                      CORPUS / r["fact"]["after_file"])
            before = json.loads(bf.read_text())
            after = json.loads(af.read_text())
            inst_files += [bf, af]
            try:
                applied = apply_mine(before, r["fact"]["edits"])
            except Exception as e:  # noqa: BLE001
                err(f"{r['id']}: independent applier failed: {e}")
                continue
            if json.dumps(applied, sort_keys=True) != json.dumps(
                    after, sort_keys=True):
                err(f"{r['id']}: applied state != stored after state")
                continue
            got = diff_mine(before, after)
            want = intended_mine(r["fact"]["edits"],
                                 r["fact"]["composition"]
                                 ["target_interface"])
            if got != want:
                err(f"{r['id']}: diff != intended diff")
    print(f"apply+preservation checked on "
          f"{sum(len(v) for v in splits.values())} records")

    # 5. yangson on every instance file
    verdicts = {}
    files = sorted({str(p) for p in inst_files})
    for i in range(0, len(files), 300):
        chunk = files[i:i + 300]
        out = subprocess.run(
            [sys.executable, str(HERE / "validate_instances.py"),
             "--bundle", str(BUNDLE), "--library", str(LIBRARY),
             *chunk], capture_output=True, text=True)
        if out.returncode != 0:
            err(f"validator failed: {out.stderr[:300]}")
            break
        for line in out.stdout.splitlines():
            v = json.loads(line)
            verdicts[v["file"]] = v["verdict"]
    bad = {f: v for f, v in verdicts.items() if v != "valid"}
    if bad:
        err(f"yangson non-valid instances: {bad}")
    print(f"yangson: {len(verdicts)} instances, "
          f"{len(bad)} non-valid")

    total = sum(len(v) for v in splits.values())
    print(f"TOTAL v98 records checked: {total}; errors: {len(errors)}")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
