#!/usr/bin/env python3
"""Independent verification for the composition DEV set (board #280).

Fresh checker code — it does NOT import the builder or
gen_corpus_v98. It reloads the shipped dev.jsonl and re-derives
everything:

1. prompt overlap: every dev prompt must be disjoint from every
   corpus split prompt (all corpus/*.jsonl EXCEPT the sealed
   holdout, which this script never opens) and internally unique;
2. reservation audit: every interface name and VLAN id appearing
   in a dev state must lie inside the RESERVATION.md reservation
   (targets 1/0/13-1/0/20; bystanders + 1/0/29 / 1/0/30; VLANs
   1000-1099 excl. 1002-1005);
3. disjointness vs the v98 train/dev splits, programmatically:
   interface names and VLAN ids extracted from those splits'
   stored instances must not intersect this set's;
4. disjointness vs the sealed holdout BY CONSTRUCTION: the
   holdout's documented reservation (CORPUS_V98_PLAN.md sec. 3:
   targets 1/0/23 / 1/0/24, bystanders 1/0/27 / 1/0/28, VLANs
   901-999) must not intersect this set's reservation. The
   holdout file itself is never read;
5. apply check: this file's own applier applies each record's
   fact.edits to the stored before-instance and must reproduce
   the stored after-instance exactly (canonical JSON equality);
6. preservation: this file's own leaf flattener recomputes the
   S->S' diff and it must equal the intended diff derived here
   from the edit set (removed must be empty);
7. yangson: validate_instances.py (yangson 1.7.9, scoped library
   unmodified) must return "valid" for every before- and
   after-instance;
8. consistency: completion edits == fact edits; edit_count 2-4;
   all 8 composition shapes present.

Writes VERIFICATION_REPORT.json. Exit 0 only if 0 errors.
"""
from __future__ import annotations

import json
import subprocess
import sys
from copy import deepcopy
from pathlib import Path

HERE = Path(__file__).resolve().parent          # composition_dev
SKILL = HERE.parent                             # skill-tranche
YANG = SKILL.parent                             # yang-learn
CORPUS = YANG / "corpus"
BUNDLE = YANG.parent.parent / "bundles" / "xe-2621"
LIBRARY = YANG / "scoped-library.json"
ROOT_KEY = "Cisco-IOS-XE-native:native"
SW = "Cisco-IOS-XE-switch"

DEV_FILE = HERE / "dev.jsonl"
REPORT = HERE / "VERIFICATION_REPORT.json"

DEV_TARGETS = {f"1/0/{i}" for i in range(13, 21)}
DEV_IFACES = DEV_TARGETS | {"1/0/29", "1/0/30"}
DEV_VLAN_LO, DEV_VLAN_HI = 1000, 1099
DEV_VLAN_EXCL = {1002, 1003, 1004, 1005}
# holdout reservation as DOCUMENTED in CORPUS_V98_PLAN.md sec. 3
# (the holdout file itself is never opened by this script)
HOLDOUT_TARGETS = {"1/0/23", "1/0/24"}
HOLDOUT_IFACES = {"1/0/23", "1/0/24", "1/0/27", "1/0/28"}
HOLDOUT_VLAN_LO, HOLDOUT_VLAN_HI = 901, 999

errors: list[str] = []
checks: dict[str, dict] = {}


def err(msg):
    errors.append(msg)
    print("ERROR:", msg)


def load_jsonl(p):
    return [json.loads(l) for l in p.read_text().splitlines() if l.strip()]


# ------------------------------------------------- state extraction
def interfaces_in(state):
    gi = (state[ROOT_KEY].get("interface", {})
          .get("GigabitEthernet", []))
    return {e["name"] for e in gi}


def vlans_in(obj, acc):
    if isinstance(obj, dict):
        for k, v in obj.items():
            leaf = k.rsplit(":", 1)[-1]
            if leaf == "vlan-id" and isinstance(v, (str, int)):
                acc.add(int(v))
            elif leaf == "vlan" and isinstance(v, int):
                acc.add(v)
            elif leaf == "vlans" and isinstance(v, str):
                for part in v.split(","):
                    part = part.strip()
                    if part:
                        acc.add(int(part))
            else:
                vlans_in(v, acc)
    elif isinstance(obj, list):
        for x in obj:
            vlans_in(x, acc)
    return acc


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


def main() -> int:
    dev = load_jsonl(DEV_FILE)
    print(f"composition dev: {len(dev)} records")
    report = {"set": "composition_dev", "records": len(dev)}

    # ---- 1. prompt overlap (sealed holdout never opened)
    prior = {}
    for p in sorted(CORPUS.glob("*.jsonl")):
        if p.name == "holdout_v98.jsonl":
            continue                    # sealed — do not open
        for r in load_jsonl(p):
            if "prompt" in r:
                prior[r["prompt"]] = p.name
    print(f"prior prompts (holdout excluded): {len(prior)}")
    seen = {}
    n_overlap = 0
    for r in dev:
        if r["prompt"] in prior:
            err(f"{r['id']}: prompt overlaps prior file "
                f"{prior[r['prompt']]}")
            n_overlap += 1
        if r["prompt"] in seen:
            err(f"{r['id']}: prompt duplicates {seen[r['prompt']]}")
            n_overlap += 1
        seen[r["prompt"]] = r["id"]
    checks["prompt_overlap"] = {"checked": len(dev),
                                "overlaps": n_overlap}

    # ---- load instances; gather this set's parameter universe
    dev_ifaces, dev_vlans = set(), set()
    inst_files = []
    states = {}
    for r in dev:
        bf = SKILL / r["fact"]["before_file"]
        af = SKILL / r["fact"]["after_file"]
        before = json.loads(bf.read_text())
        after = json.loads(af.read_text())
        states[r["id"]] = (before, after)
        inst_files += [bf, af]
        dev_ifaces |= interfaces_in(before) | interfaces_in(after)
        dev_vlans |= vlans_in(before, set()) | vlans_in(after, set())

    # ---- 2. reservation audit
    bad_if = sorted(dev_ifaces - DEV_IFACES)
    if bad_if:
        err(f"interfaces outside reservation: {bad_if}")
    bad_v = sorted(v for v in dev_vlans
                   if not (DEV_VLAN_LO <= v <= DEV_VLAN_HI)
                   or v in DEV_VLAN_EXCL)
    if bad_v:
        err(f"VLAN ids outside band: {bad_v}")
    for r in dev:
        t = r["fact"]["composition"]["target_interface"]
        if t not in DEV_TARGETS:
            err(f"{r['id']}: target {t} not in reserved targets")
    checks["reservation"] = {
        "interfaces_seen": sorted(dev_ifaces),
        "vlan_min": min(dev_vlans), "vlan_max": max(dev_vlans),
        "violations": len(bad_if) + len(bad_v)}

    # ---- 3. disjointness vs v98 train/dev splits (programmatic)
    tv_ifaces, tv_vlans, tv_prompts = set(), set(), set()
    for name in ("train_v98_additions.jsonl", "dev_v98_additions.jsonl"):
        for r in load_jsonl(CORPUS / name):
            tv_prompts.add(r["prompt"])
            b = json.loads((CORPUS / r["fact"]["before_file"])
                           .read_text())
            a = json.loads((CORPUS / r["fact"]["after_file"])
                           .read_text())
            tv_ifaces |= interfaces_in(b) | interfaces_in(a)
            tv_vlans |= vlans_in(b, set()) | vlans_in(a, set())
    inter = {
        "interfaces": sorted(dev_ifaces & tv_ifaces),
        "vlans": sorted(dev_vlans & tv_vlans),
        "prompts": sum(1 for r in dev if r["prompt"] in tv_prompts),
    }
    if inter["interfaces"] or inter["vlans"] or inter["prompts"]:
        err(f"train-split intersections: {inter}")
    checks["disjoint_vs_train_split"] = inter
    print(f"train/dev-v98 universe: {len(tv_ifaces)} interfaces, "
          f"{len(tv_vlans)} VLAN ids; intersections: {inter}")

    # ---- 4. holdout disjointness by construction (never read)
    h_inter = {
        "interfaces": sorted(DEV_IFACES & HOLDOUT_IFACES),
        "targets": sorted(DEV_TARGETS & HOLDOUT_TARGETS),
        "vlan_band_overlap": not (DEV_VLAN_HI < HOLDOUT_VLAN_LO
                                  or DEV_VLAN_LO > HOLDOUT_VLAN_HI),
    }
    if (h_inter["interfaces"] or h_inter["targets"]
            or h_inter["vlan_band_overlap"]):
        err(f"holdout reservation intersections: {h_inter}")
    checks["disjoint_vs_holdout_by_construction"] = h_inter

    # ---- 8. consistency + shapes
    shapes = set()
    for r in dev:
        comp = json.loads(r["completion"])
        if comp.get("edits") != r["fact"]["edits"]:
            err(f"{r['id']}: completion edits != fact edits")
        n = r["fact"]["composition"]["edit_count"]
        if not (2 <= n <= 4) or len(comp["edits"]) != n:
            err(f"{r['id']}: edit_count {n} inconsistent")
        shapes.add(r["fact"]["composition"]["shape"])
    if shapes != {"C4", "C3a", "C3b", "C3c",
                  "C2a", "C2b", "C2c", "C2d"}:
        err(f"shape coverage incomplete: {sorted(shapes)}")
    checks["consistency"] = {"shapes": sorted(shapes)}

    # ---- 5+6. apply + preservation
    n_ok = 0
    for r in dev:
        before, after = states[r["id"]]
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
            continue
        n_ok += 1
    checks["apply_and_preservation"] = {"pass": n_ok, "of": len(dev)}
    print(f"apply+preservation: {n_ok}/{len(dev)}")

    # ---- 7. yangson on every instance file
    verdicts = {}
    files = sorted({str(p) for p in inst_files})
    for i in range(0, len(files), 300):
        chunk = files[i:i + 300]
        out = subprocess.run(
            [sys.executable, str(YANG / "validate_instances.py"),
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
    checks["yangson"] = {"instances": len(verdicts),
                         "non_valid": len(bad)}
    print(f"yangson: {len(verdicts)} instances, {len(bad)} non-valid")

    report["checks"] = checks
    report["errors"] = errors
    report["verdict"] = "PASS" if not errors else "FAIL"
    REPORT.write_text(json.dumps(report, indent=1) + "\n")
    print(f"TOTAL: {len(dev)} records; errors: {len(errors)}")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
