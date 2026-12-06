"""Corpus v98 generator — COMPOSITION tranche 1 (cross-family,
access-port family). Plan: yang-learn/CORPUS_V98_PLAN.md (committed
before this generator ran). Corpus v1-v97 files are FROZEN: this
file never writes to any earlier corpus file. New artifacts only:
corpus/parts_v98/*.jsonl, corpus/instances_v98/,
corpus/holdout_v98.jsonl, corpus/train_v98_additions.jsonl,
corpus/dev_v98_additions.jsonl, corpus/manifest_v98_addendum.json,
corpus/BUILD_V98_LOG.md.

Records are family typed_edit / task_form edit_spec with the exact
scaffold of every earlier TE record, except the completion carries
a MULTI-EDIT typed change (2-4 edits) against a populated starting
state — the access-port composition the Dec 5, 2026 probes proved
(data/plan_slice/probes/access-port-preservation/ and
access-port-workflow/): add_entry on /native/vlan/configuration-entry,
set on the target port's access (data) VLAN leaf, set on its voice
VLAN leaf. Starting states always carry bystanders that must survive
untouched (an already-correct access port, an existing trunk).

Facts ONLY from pyang (the three leaf paths, their defining modules
and revisions are read from the wide pyang load at runtime and
asserted — a path the facts do not carry aborts the build);
verdicts ONLY from yangson against the scoped library
(scoped-library.json, unmodified — blocker B1 stands), arbitrated
through V4.validate4. S' is produced by applying the record's edits
to S with the probe-proven applier conventions (copied below); the
flattened leaf diff S->S' must equal exactly the intended diff
derived from the edit set — any mismatch is a preservation DROP,
never a repair. Intended labels yangson disagrees with are likewise
DROPPED, never relabeled.

Holdout-v98 (plan section 3) is generated BEFORE train/dev, from a
disjoint parameter space (target interfaces 1/0/23 / 1/0/24 only,
VLAN ids 901-999), and every v98 prompt is deduped against every
earlier split, holdout v3-v97 and the frozen benchmark v1.
"""
from __future__ import annotations

import json
import random
import sys
from copy import deepcopy
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "coverage"))
import gen_corpus_v4 as V4          # noqa: E402

CORPUS = HERE / "corpus"
PARTS = CORPUS / "parts_v98"
INST = CORPUS / "instances_v98"
HOLDOUT_FILE = CORPUS / "holdout_v98.jsonl"
TRAIN_FILE = CORPUS / "train_v98_additions.jsonl"
DEV_FILE = CORPUS / "dev_v98_additions.jsonl"
STATS_FILE = PARTS / "stats_v98.json"
BUNDLE = V4.BUNDLE
V4.INST = INST  # validate4 writes instance files under instances_v98

load_jsonl = V4.load_jsonl

# ------------------------------------------------------------- paths
P_VLAN_ENTRY = "/native/vlan/configuration-entry"
P_VLAN_ID = "/native/vlan/configuration-entry/vlan-id"
P_ACCESS = ("/native/interface/GigabitEthernet/switchport-config"
            "/switchport/access/vlan/vlan")
P_VOICE = ("/native/interface/GigabitEthernet/switchport-config"
           "/switchport/voice/vlan/vlan")
P_GI = "/native/interface/GigabitEthernet"

# ------------------------------------------------------- reservations
HOLDOUT_TARGETS = ["1/0/23", "1/0/24"]
HOLDOUT_IFACES = ["1/0/23", "1/0/24", "1/0/27", "1/0/28"]
HOLDOUT_VLANS = list(range(901, 1000))
TRAIN_TARGETS = [f"1/0/{i}" for i in range(1, 13)] + ["1/0/25", "1/0/26"]
TRAIN_IFACES = TRAIN_TARGETS + ["1/0/27", "1/0/28"]
TRAIN_VLANS = list(range(10, 900))

# shape -> (add D entry, add V entry, set access, set voice,
#           access start, voice start)
SHAPE_SPEC = {
    "C4":  (True,  True,  True,  True,  "wrong",   None),
    "C3a": (False, True,  True,  True,  "wrong",   None),
    "C3b": (True,  False, True,  True,  "wrong",   None),
    "C3c": (True,  True,  False, True,  "correct", None),
    "C2a": (False, False, True,  True,  "wrong",   None),
    "C2b": (False, True,  False, True,  "correct", None),
    "C2c": (True,  False, True,  False, "wrong",   None),
    "C2d": (False, False, True,  True,  "wrong",   "wrong"),
}
SHAPES = list(SHAPE_SPEC)
HOLDOUT_PER_SHAPE = 15
TRAIN_PER_SHAPE = 56
DEV_PER_SHAPE = 4


# ------------------------------------------------------------ prompts
def prior_files() -> list[Path]:
    return [p for p in sorted(CORPUS.glob("*.jsonl"))
            if "_v98" not in p.name]


def all_prior_prompts() -> set[str]:
    prompts: set[str] = set()
    for p in prior_files():
        for r in load_jsonl(p):
            if "prompt" in r:
                prompts.add(r["prompt"])
    return prompts


# ------------------------------------------------- schema facts (pyang)
def composition_facts() -> dict:
    """The three leaf paths' defining modules + revisions, from the
    pyang wide load. Abort (plan-time NO-GO) if a path is absent."""
    facts = V4.wide_facts()
    revs = V4.mod_revisions()
    by_transp = {}
    for full, f in facts.items():
        by_transp.setdefault(f.get("transp"), f)
    out = {}
    for t in (P_ACCESS, P_VOICE, P_VLAN_ID):
        f = by_transp.get(t)
        if f is None:
            raise SystemExit(f"plan-time NO-GO: pyang facts do not "
                             f"carry {t}")
        m = f["source"]["module"]
        out[t] = {"module": m, "revision": revs.get(m)}
    return out


def src_for(paths: list[str], facts: dict) -> dict:
    by_mod: dict[str, dict] = {}
    for p in paths:
        f = facts[p]
        by_mod.setdefault(f["module"],
                          {"revision": f["revision"], "paths": []})
        by_mod[f["module"]]["paths"].append(p)
    return {"modules": [{"module": m, "revision": v["revision"],
                         "paths": sorted(v["paths"])}
                        for m, v in sorted(by_mod.items())]}


# ------------------------------------------------------- state builders
SW = "Cisco-IOS-XE-switch"


def access_iface(name, access_vlan, voice_vlan):
    sp = {f"{SW}:mode": {f"{SW}:access": {}}}
    if access_vlan is not None:
        sp[f"{SW}:access"] = {f"{SW}:vlan": {f"{SW}:vlan": access_vlan}}
    if voice_vlan is not None:
        sp[f"{SW}:voice"] = {f"{SW}:vlan": {f"{SW}:vlan": voice_vlan}}
    return {"name": name, "switchport-config": {"switchport": sp}}


def trunk_iface(name, allowed, native):
    sp = {f"{SW}:mode": {f"{SW}:trunk": {}},
          f"{SW}:trunk": {
              f"{SW}:allowed": {f"{SW}:vlan": {f"{SW}:vlans": allowed}},
              f"{SW}:native": {f"{SW}:vlan": {f"{SW}:vlan-id": native}}}}
    return {"name": name, "switchport-config": {"switchport": sp}}


def build_state(ifaces, entry_vlans):
    return {"Cisco-IOS-XE-native:native": {
        "interface": {"GigabitEthernet": ifaces},
        "vlan": {"Cisco-IOS-XE-vlan:configuration-entry":
                 [{"vlan-id": str(v)} for v in sorted(entry_vlans)]}}}


# ------------------------------------------------------------- edits
def add_entry_edit(vlan_id):
    key = {"vlan-id": str(vlan_id)}
    return {"target": {"list": P_VLAN_ENTRY, "key": key},
            "keys": {P_VLAN_ENTRY: key},
            "path": P_VLAN_ENTRY, "op": "add_entry",
            "new": {"vlan-id": str(vlan_id)}}


def set_edit(path, name, old, new):
    key = {"name": name}
    return {"target": {"list": P_GI, "key": key},
            "keys": {P_GI: key},
            "path": path, "op": "set", "old": old, "new": new}


# ------------------------------------------- applier + diff (probe conv.)
LIST_KEYS = ("name", "vlan-id")


def _resolve_child(node, seg, parent_key):
    if seg in node:
        return seg
    for k in node:
        if k.endswith(":" + seg):
            return k
    prefix = ""
    if parent_key and ":" in parent_key:
        prefix = parent_key.split(":")[0] + ":"
    else:
        prefs = {k.split(":")[0] + ":" for k in node if ":" in k}
        if len(prefs) == 1:
            prefix = prefs.pop()
    return prefix + seg


def _select_entry(lst, key):
    for entry in lst:
        if all(entry.get(k) == v for k, v in key.items()):
            return entry
    raise KeyError(f"no list entry matching {key}")


def apply_edits(state, edits):
    state = deepcopy(state)
    root = state["Cisco-IOS-XE-native:native"]
    for e in edits:
        segs = [s for s in e["path"].split("/") if s][1:]
        op = e["op"]
        tgt = e.get("target", {})
        if op == "add_entry":
            node, parent_key = root, None
            for seg in segs[:-1]:
                k = _resolve_child(node, seg, parent_key)
                node, parent_key = node[k], k
            lk = _resolve_child(node, segs[-1], parent_key)
            lst = node.setdefault(lk, [])
            lst.append(deepcopy(e["new"]))
            continue
        node, parent_key = root, None
        for seg in segs[:-1]:
            if isinstance(node, list):
                node = _select_entry(node, tgt["key"])
            k = _resolve_child(node, seg, parent_key)
            if k not in node:
                node[k] = {}
            node, parent_key = node[k], k
        if isinstance(node, list):
            node = _select_entry(node, tgt["key"])
        leaf_key = _resolve_child(node, segs[-1], parent_key)
        if op == "set":
            node[leaf_key] = deepcopy(e["new"])
        else:
            raise ValueError(f"unsupported op {op!r}")
    return state


def _flatten(node, prefix, out):
    if isinstance(node, dict):
        if not node:
            out[prefix] = {}
            return
        for key in sorted(node):
            _flatten(node[key], f"{prefix}/{key}" if prefix else key, out)
    elif isinstance(node, list):
        for i, elem in enumerate(node):
            tag = None
            if isinstance(elem, dict):
                for k in LIST_KEYS:
                    if k in elem and not isinstance(elem[k], (dict, list)):
                        tag = str(elem[k])
                        break
            _flatten(elem, f"{prefix}[{tag if tag is not None else i}]",
                     out)
    else:
        out[prefix] = node


def leaf_map(state):
    out: dict = {}
    _flatten(state, "", out)
    return out


def compute_diff(before, after):
    b, a = leaf_map(before), leaf_map(after)
    return {
        "added": [{"path": p, "value": a[p]}
                  for p in sorted(a) if p not in b],
        "removed": [{"path": p, "value": b[p]}
                    for p in sorted(b) if p not in a],
        "modified": [{"path": p, "from": b[p], "to": a[p]}
                     for p in sorted(a) if p in b and a[p] != b[p]],
    }


def intended_diff(edits, target_name):
    """The diff the edit set is supposed to produce, and nothing else."""
    added, modified = [], []
    gi = (f"Cisco-IOS-XE-native:native/interface/GigabitEthernet"
          f"[{target_name}]/switchport-config/switchport")
    for e in edits:
        if e["op"] == "add_entry":
            v = e["new"]["vlan-id"]
            added.append({
                "path": ("Cisco-IOS-XE-native:native/vlan/"
                         f"Cisco-IOS-XE-vlan:configuration-entry[{v}]"
                         "/vlan-id"),
                "value": v})
        elif e["path"] in (P_ACCESS, P_VOICE):
            seg = "access" if e["path"] == P_ACCESS else "voice"
            p = f"{gi}/{SW}:{seg}/{SW}:vlan/{SW}:vlan"
            if e["old"] is None:
                added.append({"path": p, "value": e["new"]})
            else:
                modified.append({"path": p, "from": e["old"],
                                 "to": e["new"]})
    return {"added": sorted(added, key=lambda x: x["path"]),
            "removed": [],
            "modified": sorted(modified, key=lambda x: x["path"])}


def diffs_equal(a, b):
    return (a["added"] == b["added"] and a["removed"] == b["removed"]
            and a["modified"] == b["modified"])


# --------------------------------------------------------- instructions
def instruction(shape, name, D, V, missing, variant):
    if len(missing) == 2:
        mid = [
            f" VLANs {missing[0]} and {missing[1]} do not exist yet "
            f"— create their configuration entries.",
            f" Create the configuration entries for VLANs "
            f"{missing[0]} and {missing[1]} first — they are not "
            f"defined yet.",
            f" VLANs {missing[0]} and {missing[1]} are not defined "
            f"yet — create their configuration entries."][variant]
    elif len(missing) == 1:
        mid = [
            f" VLAN {missing[0]} does not exist yet — create its "
            f"configuration entry.",
            f" Create the configuration entry for VLAN {missing[0]} "
            f"first — it is not defined yet.",
            f" VLAN {missing[0]} is not defined yet — create its "
            f"configuration entry."][variant]
    else:
        mid = ""
    if shape == "C2c":
        base = [
            f"Configure GigabitEthernet{name} as an access port "
            f"with data VLAN {D}.",
            f"Set up GigabitEthernet{name} for a PC: data (access) "
            f"VLAN {D}.",
            f"On GigabitEthernet{name}, set the access (data) VLAN "
            f"to {D}."][variant]
    elif shape in ("C3c", "C2b"):
        base = [
            f"GigabitEthernet{name} already has the correct data "
            f"VLAN {D}. Give it voice VLAN {V}.",
            f"Set up the phone side of GigabitEthernet{name}: its "
            f"data VLAN is already {D}; set the voice VLAN to {V}.",
            f"On GigabitEthernet{name}, leave the data VLAN at {D} "
            f"and set the voice VLAN to {V}."][variant]
    else:
        base = [
            f"Configure GigabitEthernet{name} as an access port "
            f"with data VLAN {D} and voice VLAN {V}.",
            f"Set up GigabitEthernet{name} for a desk phone and PC: "
            f"data (access) VLAN {D}, voice VLAN {V}.",
            f"On GigabitEthernet{name}, set the access (data) VLAN "
            f"to {D} and the voice VLAN to {V}."][variant]
    return base + mid + " Change nothing else."


# ---------------------------------------------------------- scenarios
def draw_scenario(rng, shape, targets, ifaces_pool, vlan_band):
    """One composition scenario, or None on constraint failure."""
    add_d, add_v, set_a, set_v, a_start, v_start = SHAPE_SPEC[shape]
    name = rng.choice(targets)
    others = [i for i in ifaces_pool if i != name]
    rng.shuffle(others)
    used: set[int] = set()

    def draw_vlan():
        for _ in range(200):
            v = rng.choice(vlan_band)
            if v not in used:
                used.add(v)
                return v
        return None

    D = draw_vlan()
    V = draw_vlan() if set_v or add_v else None
    if D is None or (set_v and V is None):
        return None
    # bystanders: already-correct access port + trunk (+ optional 2nd)
    bd, bv = draw_vlan(), draw_vlan()
    if bd is None or bv is None:
        return None
    entries = {bd, bv}
    bystanders = [access_iface(others[0], bd, bv)]
    extra = draw_vlan()
    allowed = sorted({bd, bv} | ({extra} if extra is not None else set()))
    entries |= set(allowed)
    bystanders.append(trunk_iface(others[1],
                                  ",".join(map(str, allowed)), bd))
    if rng.random() < 0.4 and len(others) > 2:
        b2d = draw_vlan()
        if b2d is None:
            return None
        bystanders.append(access_iface(others[2], b2d, None))
        entries.add(b2d)
    # target start values
    if a_start == "correct":
        start_access = D
    elif rng.random() < 0.65:
        start_access = draw_vlan()      # wrong value present
        if start_access is None:
            return None
        entries.add(start_access)       # referenced VLANs have entries
    else:
        start_access = None             # no access VLAN leaf yet
    start_voice = None
    if v_start == "wrong":
        start_voice = draw_vlan()
        if start_voice is None:
            return None
        entries.add(start_voice)
    # edit set, dependency order: entries first, then sets
    edits, missing = [], []
    if add_d:
        edits.append(add_entry_edit(D))
        missing.append(D)
    else:
        entries.add(D)
    if set_v or add_v:
        if add_v:
            edits.append(add_entry_edit(V))
            missing.append(V)
        else:
            entries.add(V)
    if set_a:
        edits.append(set_edit(P_ACCESS, name, start_access, D))
    if set_v:
        edits.append(set_edit(P_VOICE, name, start_voice, V))
    target = access_iface(name, start_access, start_voice)
    state = build_state([target] + bystanders, entries)
    return {"shape": shape, "name": name, "D": D, "V": V,
            "missing": missing, "edits": edits, "state": state,
            "bystanders": [b["name"] for b in bystanders]}


# ------------------------------------------------------------- records
SCAFFOLD = ("Return the typed edit that transforms the state below "
            "as instructed — the edit operations only, not the full "
            "state. Each edit names its target list and key. Preserve "
            "every value the edit does not touch.\n\nEdit: {sent}\n\n"
            "State:\n{state}")


def pretty(obj):
    return json.dumps(obj, indent=1)


def make_record(rid, scen, variant, facts, split, origin, inst_subdir):
    state = scen["state"]
    edits = scen["edits"]
    after = apply_edits(state, edits)
    sent = instruction(scen["shape"], scen["name"], scen["D"],
                       scen["V"], scen["missing"], variant)
    touched = sorted({P_VLAN_ID if e["op"] == "add_entry" else e["path"]
                      for e in edits})
    rec = {
        "id": rid, "family": "typed_edit", "origin": origin,
        "task_form": "edit_spec", "executable_on_device": False,
        "scenario_group": f"comp98:{scen['shape']}:v{variant}",
        "prompt": SCAFFOLD.format(sent=sent, state=pretty(state)),
        "completion": pretty({"edits": edits}),
        "fact": {
            "edits": edits,
            "edited_paths": touched,
            "before_file": f"instances_v98/{inst_subdir}/{rid}-before.json",
            "after_file": f"instances_v98/{inst_subdir}/{rid}-after.json",
            "composition": {
                "shape": scen["shape"], "edit_count": len(edits),
                "target_interface": scen["name"],
                "data_vlan": scen["D"], "voice_vlan": scen["V"],
                "created_entries": [str(v) for v in scen["missing"]],
                "bystanders": scen["bystanders"]}},
        "source": src_for(touched, facts),
        "validation": None, "split": split,
        "_before": state, "_after": after}
    return rec


# ---------------------------------------------------------------- build
def batch_guard(name, force):
    f = PARTS / f"{name}.jsonl"
    if f.exists() and not force:
        print(f"part {name} exists — refusing to overwrite "
              f"(pass --force)")
        return False
    return True


def write_part(name, records):
    PARTS.mkdir(parents=True, exist_ok=True)
    f = PARTS / f"{name}.jsonl"
    with f.open("w") as fh:
        for r in records:
            fh.write(json.dumps(r) + "\n")
    return f


def gen_part(name, per_shape, targets, ifaces_pool, vlan_band, seed,
             id_prefix, id_width, split, origin, inst_subdir, facts,
             prior_prompts, force):
    if not batch_guard(name, force):
        return None
    rng = random.Random(seed)
    records, drops = [], Counter()
    seen = set(prior_prompts)
    seq = 0
    for shape in SHAPES:
        made, tries = 0, 0
        while made < per_shape and tries < per_shape * 40:
            tries += 1
            scen = draw_scenario(rng, shape, targets, ifaces_pool,
                                 vlan_band)
            if scen is None:
                drops["scenario-constraints"] += 1
                continue
            seq += 1
            rid = f"{id_prefix}-{seq:0{id_width}d}"
            rec = make_record(rid, scen, (seq - 1) % 3, facts, split,
                              origin, inst_subdir)
            actual = compute_diff(rec["_before"], rec["_after"])
            want = intended_diff(scen["edits"], scen["name"])
            if not diffs_equal(actual, want):
                drops["preservation-mismatch"] += 1
                print(f"  DROP {rid}: preservation mismatch")
                continue
            if rec["prompt"] in seen:
                drops["prompt-dupe"] += 1
                continue
            seen.add(rec["prompt"])
            records.append(rec)
            made += 1
        print(f"  {shape}: {made} candidates ({tries} tries)")
    kept, vstats = V4.validate4(records, inst_subdir,
                                applier=apply_edits)
    for k, v in vstats["drop_reasons"].items():
        drops[f"yangson-{k}"] += v
    write_part(name, kept)
    stats = {"part": name, "kept": len(kept),
             "by_shape": dict(Counter(
                 r["fact"]["composition"]["shape"] for r in kept)),
             "by_edit_count": dict(Counter(
                 str(r["fact"]["composition"]["edit_count"])
                 for r in kept)),
             "drops": dict(drops), "yangson_dropped": vstats["dropped"]}
    print(f"part {name}: kept {len(kept)}, drops {dict(drops)}")
    return stats


def main():
    args = sys.argv[1:]
    force = "--force" in args
    cmd = next((a for a in args if not a.startswith("--")), "all")
    facts = composition_facts()
    print("schema facts OK:", {p: f["module"] for p, f in facts.items()})
    prior = all_prior_prompts()
    print(f"prior prompts loaded: {len(prior)}")
    stats = {}
    if STATS_FILE.exists():
        stats = json.loads(STATS_FILE.read_text())
    if cmd in ("holdout", "all"):
        s = gen_part("holdout", HOLDOUT_PER_SHAPE, HOLDOUT_TARGETS,
                     HOLDOUT_IFACES, HOLDOUT_VLANS, 9801, "V98-HTE", 3,
                     "held_out_v98", "template_composition_v98_holdout",
                     "comp98_holdout", facts, prior, force)
        if s:
            stats["holdout"] = s
            kept = load_jsonl(PARTS / "holdout.jsonl")
            with HOLDOUT_FILE.open("w") as fh:
                for r in kept:
                    fh.write(json.dumps(r) + "\n")
            print(f"wrote {HOLDOUT_FILE.name}: {len(kept)}")
    if cmd in ("train", "all"):
        if HOLDOUT_FILE.exists():
            for r in load_jsonl(HOLDOUT_FILE):
                prior.add(r["prompt"])
        s = gen_part("train", TRAIN_PER_SHAPE, TRAIN_TARGETS,
                     TRAIN_IFACES, TRAIN_VLANS, 9802, "V98-TE", 4,
                     "train", "template_composition_v98", "comp98",
                     facts, prior, force)
        if s:
            stats["train_pool"] = s
            pool = load_jsonl(PARTS / "train.jsonl")
            dev, train = [], []
            by_shape: dict[str, list] = {}
            for r in pool:
                by_shape.setdefault(
                    r["fact"]["composition"]["shape"], []).append(r)
            for shape, rs in sorted(by_shape.items()):
                dev.extend(rs[:DEV_PER_SHAPE])
                train.extend(rs[DEV_PER_SHAPE:])
            for r in dev:
                r["split"] = "dev"
            with TRAIN_FILE.open("w") as fh:
                for r in sorted(train, key=lambda r: r["id"]):
                    fh.write(json.dumps(r) + "\n")
            with DEV_FILE.open("w") as fh:
                for r in sorted(dev, key=lambda r: r["id"]):
                    fh.write(json.dumps(r) + "\n")
            stats["train_file"] = len(train)
            stats["dev_file"] = len(dev)
            print(f"wrote train {len(train)} / dev {len(dev)}")
    PARTS.mkdir(parents=True, exist_ok=True)
    STATS_FILE.write_text(json.dumps(stats, indent=1))
    print("stats:", json.dumps(stats))


if __name__ == "__main__":
    main()
