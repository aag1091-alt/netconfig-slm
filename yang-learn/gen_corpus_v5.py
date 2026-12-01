#!/usr/bin/env python3
"""Corpus v5 generator — BREADTH tranche 3.

Plan: yang-learn/CORPUS_V5_PLAN.md. Corpus v1–v4 files are FROZEN:
this file never writes to any earlier corpus file. New artifacts
only: corpus/parts_v5/*.jsonl, corpus/instances_v5/,
corpus/holdout_v5.jsonl, corpus/train_v5_additions.jsonl,
corpus/dev_v5_additions.jsonl, corpus/manifest_v5_addendum.json.

Facts ONLY from pyang (wide load, via gen_corpus_v4.wide_facts);
verdicts ONLY from yangson against the scoped library
(scoped-library.json, unmodified — blocker B1 stands: BGP/RIP are
PM-only). Intended labels yangson disagrees with are DROPPED, never
relabeled. Holdout-v5 reservations (plan §3) are fixed in this
file's constants and the holdout is generated BEFORE train parts.
"""
from __future__ import annotations

import hashlib
import ipaddress as _ipaddr
import json
import sys
from collections import Counter, defaultdict
from copy import deepcopy
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "coverage"))
import gen_corpus_v4 as V4          # noqa: E402
from gen_corpus_v2 import if_family, norm_path  # noqa: E402

CORPUS = HERE / "corpus"
PARTS = CORPUS / "parts_v5"
INST = CORPUS / "instances_v5"
HOLDOUT_FILE = CORPUS / "holdout_v5.jsonl"
ROOT = V4.ROOT
MODEL = V4.MODEL
V4.INST = INST  # validate4 writes instance files under instances_v5

load_jsonl = V4.load_jsonl

PRIOR_FILES = (
    [CORPUS / f"{n}.jsonl" for n in ("train", "dev", "test",
                                     "benchmark")]
    + [CORPUS / n for n in (
        "train_v2_additions.jsonl", "dev_v2_additions.jsonl",
        "train_v3_additions.jsonl", "dev_v3_additions.jsonl",
        "train_v3_combined.jsonl", "held_out_v3.jsonl",
        "train_v4_additions.jsonl", "dev_v4_additions.jsonl",
        "holdout_v4.jsonl")]
    + [HERE / "held_out.jsonl", HERE / "records.jsonl"]
    + sorted((CORPUS / "parts_v4").glob("*.jsonl")))


def part_files() -> list[Path]:
    return sorted(PARTS.glob("*.jsonl")) if PARTS.exists() else []


def all_files(exclude: Path | None = None) -> list[Path]:
    files = list(PRIOR_FILES) + part_files()
    if HOLDOUT_FILE.exists():
        files.append(HOLDOUT_FILE)
    return [f for f in files if exclude is None or f != exclude]


def all_prompts(exclude: Path | None = None) -> set[str]:
    out = set()
    for fn in all_files(exclude):
        for r in load_jsonl(fn):
            out.add(r["prompt"])
    return out


def pm_used_paths() -> set[str]:
    out = set()
    for fn in all_files():
        for r in load_jsonl(fn):
            if r["family"] == "path_meaning":
                p = r["fact"].get("path")
                if p:
                    out.add(p)
    return out


def dedupe(records, prompts):
    return V4.dedupe(records, prompts)


def assign_splits(records, quota: int) -> None:
    V4.assign_splits(records, quota)


def write_part(name: str, records: list[dict]) -> Path:
    PARTS.mkdir(parents=True, exist_ok=True)
    out = PARTS / f"{name}.jsonl"
    with out.open("w") as fh:
        for r in records:
            fh.write(json.dumps(r) + "\n")
    return out


def batch_guard(name: str, force: bool) -> bool:
    p = PARTS / f"{name}.jsonl"
    if p.exists() and not force:
        print(f"batch {name}: part file exists "
              f"({len(load_jsonl(p))} records) — skipping "
              f"(use --force to regenerate)")
        return False
    return True


def report(name: str, stats: dict) -> dict:
    print(f"{name}:", json.dumps(stats))
    return stats


# ------------------------------------------------------------ reservations
HOLDOUT_LISTS = {"FiveGigabitEthernet", "TwoGigabitEthernet"}
NO_TRAIN_LISTS = HOLDOUT_LISTS | {"TwentyFiveGigE", "HundredGigE"}
HO_PID = 65000
HO_AREAS = (50, "0.0.0.50")
TRAIN_PIDS = (1, 10, 100, 200)


def reserved_fact(path: str) -> bool:
    """Plan §3: sha256(path) mod 17 == 0 facts are holdout-reserved
    for non-interface PM."""
    return int(hashlib.sha256(path.encode()).hexdigest(), 16) % 17 == 0


def assert_train_clean(records, where: str) -> None:
    V4.assert_train_clean(records, where)
    for r in records:
        fact = r.get("fact", {})
        blob = r["prompt"] + "\n" + r["completion"]
        if f'"id": {HO_PID}' in blob or f'"id":{HO_PID}' in blob:
            raise SystemExit(f"RESERVATION VIOLATION in {where}: "
                             f"holdout pid in {r['id']}")


# ------------------------------------------------------------ PM records
def _pm_rec5(fact: dict, rid: str, revs: dict,
             origin: str = "generated_fact_v5") -> dict:
    completion = f"{fact['type']}"
    if fact["default"] is not None:
        completion += f" Default: {fact['default']}."
    if fact["description"]:
        completion += f" Meaning: {fact['description']}"
    return {
        "id": rid, "family": "path_meaning", "origin": origin,
        "scenario_group": f"pm5:{fact['path']}",
        "prompt": (f"In {MODEL}, what is the type of the leaf at "
                   f"{fact['path']}?"),
        "completion": completion,
        "fact": {"path": fact["path"], "type": fact["type"],
                 "default": fact["default"],
                 "answer": {"type": fact["type"],
                            "default": fact["default"]}},
        "source": {**fact["source"],
                   "revision": revs.get(fact["source"]["module"])},
        "validation": None}


_prio = V4._prio

FULL_CLASSES = {"aaa", "route-map", "line", "logging",
                "spanning-tree", "platform", "system"}
CAPS = {"policy": 400, "router/nhrp": 300, "router/router-eigrp": 300,
        "crypto": 250, "template": 250, "voice": 200,
        "dial-peer": 300, "router/bgp": 700}
COMBINED = (({"router/lisp", "router/lisp-list"}, "lisp", 300),
            ({"router/isis", "router/isis-container"}, "router_isis",
             300))
BGP_BASICS = {"bgp", "neighbor", "timers", "peer-group", "id"}


def _bucket(transp: str) -> str:
    parts = transp.split("/")
    seg = parts[2]
    if seg in ("ip", "ipv6", "router") and len(parts) > 3:
        return f"{seg}/{parts[3]}"
    return seg


def class5(fact: dict) -> str | None:
    """v5 PM class for a NON-interface fact (None = out of scope)."""
    t = fact["transp"]
    if t.startswith("/native/interface/"):
        return None
    bucket = _bucket(t)
    if bucket == "router/bgp":
        return "bgp_other"
    if bucket == "router/ospfv3":
        return "ospfv3_router"
    if bucket.startswith("ip/"):
        if bucket in ("ip/route", "ip/access-list") or \
                bucket.startswith("ip/dhcp"):
            return None
        return "ip_other"
    if bucket.startswith("ipv6/") or bucket == "ipv6":
        return "ipv6_top"
    for members, name, _cap in COMBINED:
        if bucket in members:
            return name
    if bucket in FULL_CLASSES:
        return bucket.replace("-", "_")
    if bucket in CAPS:
        return bucket.replace("/", "_").replace("-", "_")
    return "tail_" + bucket.replace("/", "_").replace("-", "_")


def _class_cap(cls: str, pool_size: int) -> int | None:
    if cls in ("ip_other", "ospfv3_router", "ipv6_top"):
        return None
    if cls in {c.replace("-", "_") for c in FULL_CLASSES}:
        return None
    if cls == "bgp_other":
        return CAPS["router/bgp"]
    if cls == "lisp":
        return 300
    if cls == "router_isis":
        return 300
    inv = {k.replace("/", "_").replace("-", "_"): k for k in CAPS}
    if cls in inv:
        return CAPS[inv[cls]]
    # long tail: all if small, else cap 150
    return None if pool_size <= 120 else 150


def _iface_child(transp: str) -> str:
    parts = transp.split("/")
    return parts[4] if len(parts) > 4 else "(direct)"


def gen_pm(force: bool = False) -> dict:
    if not batch_guard("pm", force):
        return {"skipped": True}
    facts = V4.wide_facts()
    revs = V4.mod_revisions()
    used = pm_used_paths()
    prompts = all_prompts(exclude=PARTS / "pm.jsonl")
    if (PARTS / "pm.jsonl").exists() and not force:
        pass
    # exclude own part's paths from `used` when regenerating
    own = PARTS / "pm.jsonl"
    if own.exists():
        for r in load_jsonl(own):
            if r["family"] == "path_meaning":
                used.discard(r["fact"].get("path"))

    iface_groups: dict[tuple, list[dict]] = defaultdict(list)
    singles: dict[str, list[dict]] = defaultdict(list)
    for f in facts.values():
        if f["source"]["module"].endswith("-obsolete"):
            continue
        if f["path"] in used:
            continue
        # ambiguous target: two conflicting leaf definitions share
        # this schema path (Cisco-IOS-XE-interfaces uint16
        # 30..600/default 300 vs Cisco-IOS-XE-atm uint32) — found
        # by verify_v5_pm.py; excluded, never arbitrated by hand
        if f["path"] == ("/native/interface/ATM-subinterface/ATM/"
                         "load-interval"):
            continue
        if f["transp"].startswith("/native/interface/"):
            if if_family(f["path"]) in NO_TRAIN_LISTS:
                continue
            iface_groups[(_iface_child(f["transp"]),
                          norm_path(f["transp"]), f["type"])].append(f)
        else:
            if reserved_fact(f["path"]):
                continue
            cls = class5(f)
            if cls is None:
                continue
            singles[cls].append(f)

    selected: list[dict] = []
    train_lists = V4.TRAIN_LISTS + V4.TRAIN_LISTS_EXTRA
    for (_child, _nt, _ty), group in sorted(iface_groups.items()):
        group.sort(key=lambda f: (
            0 if if_family(f["path"]) == "GigabitEthernet" else 1,
            hashlib.sha256(f["path"].encode()).hexdigest()))
        picked = [f for f in group
                  if if_family(f["path"]) in train_lists][:2]
        if len(picked) < 2:
            picked += [f for f in group
                       if f not in picked][:2 - len(picked)]
        selected.extend(picked)
    for cls, group in sorted(singles.items()):
        group.sort(key=lambda f: (_prio(f), f["path"]))
        cap = _class_cap(cls, len(group))
        selected.extend(group[:cap] if cap else group)
    selected.sort(key=lambda f: (f["transp"], f["path"]))

    records = [_pm_rec5(f, f"V5-PM-{i:04d}", revs)
               for i, f in enumerate(selected, 1)]
    records, n_dedup = dedupe(records, prompts)
    assert_train_clean(records, "pm")
    assign_splits(records, quota=160)
    write_part("pm", records)
    by_class = Counter()
    for f in selected:
        if f["transp"].startswith("/native/interface/"):
            by_class[f"iface/{_iface_child(f['transp'])}"] += 1
        else:
            by_class[class5(f) or "?"] += 1
    return report("pm", {
        "generated": len(selected), "deduped": n_dedup,
        "final": len(records), "by_class": dict(by_class),
        "distinct_paths": len({r["fact"]["path"] for r in records}),
        "splits": dict(Counter(r["split"] for r in records))})


# ------------------------------------------------------------ OSPFv3 states
OSPFV3Q = "Cisco-IOS-XE-ospfv3:ospfv3"
O6_LIST = "/native/router/ospfv3"
O6_AREA_LIST = "/native/router/ospfv3/area-config"
P_O6ID = "/native/router/ospfv3/id"
P_O6AREA = "/native/router/ospfv3/area-config/area-id"
P_O6COST = "/native/router/ospfv3/area-config/default-cost"
P_O6PKT = "/native/router/ospfv3/area-config/packet-size"


def _pretty(state) -> str:
    return json.dumps(state, indent=1)


def _o6_state(proc: dict) -> dict:
    return {ROOT: {"router": {OSPFV3Q: [proc]}}}


def _o6_proc(pid, areas=()) -> dict:
    p = {"id": pid}
    if areas:
        p["area-config"] = [dict(a) for a in areas]
    return p


def _iv_rec5(rid, cls, label, state, intended, violated, expected_node,
             path, facts, revs, group) -> dict:
    return {
        "id": rid, "family": "instance_validity",
        "origin": "template_instance_v5",
        "scenario_group": group,
        "prompt": (f"Is this configuration instance valid against "
                   f"{MODEL}? Answer valid or invalid, and if invalid "
                   f"name the single rule it breaks.\n\n"
                   f"Instance ({label}):\n{_pretty(state)}"),
        "completion": ("Valid." if intended == "valid"
                       else f"Invalid — {violated}."),
        "fact": {"instance_ref": rid, "intended_verdict": intended,
                 "violated_rule": violated,
                 "expected_node": expected_node,
                 "constraint_class": cls,
                 "instance_file": (f"instances_v5/iv5/"
                                   f"{rid}-inst.json"),
                 "path": path},
        "source": {"modules": V4.src_modules([path], facts, revs)},
        "validation": None,
        "_instance": state}


def _o6_iv_cases(pids, areas, group_prefix, id_start=0):
    """IV cases over the probed OSPFv3 classes (plan §2). pids/areas
    select the train or holdout domains."""
    cases = []

    def add(cls, label, proc, intended, violated, node, path):
        cases.append((cls, label, _o6_state(proc), intended, violated,
                      node, path))

    pid_a, pid_b = pids[0], pids[1 % len(pids)]
    area_a, area_b = areas[0], areas[1 % len(areas)]
    for bad in (0, 65536):
        add("ospfv3_id_range", f"OSPFv3 process {bad}",
            _o6_proc(bad), "invalid",
            f"ospfv3/id is uint16 range 1..65535; {bad} is outside "
            f"the range", "/id}", P_O6ID)
    for good in pids:
        add("ospfv3_id_range", f"OSPFv3 process {good}",
            _o6_proc(good, [{"area-id": area_a, "default-cost": 10}]),
            "valid", None, "/id}", P_O6ID)
    for bad in ("0.0.0.300", 4294967296):
        add("ospfv3_area_union", f"OSPFv3 area {bad}",
            _o6_proc(pid_a, [{"area-id": bad, "default-cost": 10}]),
            "invalid",
            "ospfv3 area-config/area-id is a union of uint32 range "
            "0..4294967295 and inet:ipv4-address; the value matches "
            "neither", "/area-id}", P_O6AREA)
    for good in areas:
        add("ospfv3_area_union", f"OSPFv3 area {good}",
            _o6_proc(pid_b, [{"area-id": good, "default-cost": 10}]),
            "valid", None, "/area-id}", P_O6AREA)
    for bad in (16777215, -1):
        add("ospfv3_cost_range", f"OSPFv3 area {area_a} default-cost "
            f"{bad}",
            _o6_proc(pid_a, [{"area-id": area_a, "default-cost": bad}]),
            "invalid",
            f"ospfv3 area-config/default-cost is uint32 range "
            f"0..16777214; {bad} is outside the range",
            "/default-cost}", P_O6COST)
    for good in (0, 16777214):
        add("ospfv3_cost_range", f"OSPFv3 area {area_a} default-cost "
            f"{good}",
            _o6_proc(pid_b, [{"area-id": area_a, "default-cost": good}]),
            "valid", None, "/default-cost}", P_O6COST)
    for bad in (100, 10001):
        add("ospfv3_pkt_range", f"OSPFv3 area {area_b} packet-size "
            f"{bad}",
            _o6_proc(pid_a, [{"area-id": area_b, "packet-size": bad}]),
            "invalid",
            f"ospfv3 area-config/packet-size is uint32 range "
            f"576..10000; {bad} is outside the range",
            "/packet-size}", P_O6PKT)
    for good in (576, 10000):
        add("ospfv3_pkt_range", f"OSPFv3 area {area_b} packet-size "
            f"{good}",
            _o6_proc(pid_b, [{"area-id": area_b, "packet-size": good}]),
            "valid", None, "/packet-size}", P_O6PKT)
    add("ospfv3_area0_cost", "OSPFv3 area 0 default-cost 10",
        _o6_proc(pid_a, [{"area-id": 0, "default-cost": 10}]),
        "invalid",
        "ospfv3 area-config/default-cost is allowed only in stub "
        "or nssa areas (when condition); area 0 is the backbone, "
        "so the member is not allowed",
        "/area-config[area-id=", P_O6COST)
    add("ospfv3_area0_cost", f"OSPFv3 area {area_a} default-cost 10",
        _o6_proc(pid_a, [{"area-id": area_a, "default-cost": 10}]),
        "valid", None, "/area-config[area-id=", P_O6COST)
    return cases


def gen_iv_o6(force: bool = False) -> dict:
    if not batch_guard("iv_o6", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    # two rounds over train domains for volume + prompt diversity
    rounds = [(TRAIN_PIDS, (1, "0.0.0.1")),
              ((10, 200, 1, 100), (2, "0.0.0.2"))]
    records = []
    for rnd, (pids, areas) in enumerate(rounds):
        for cls, label, state, intended, violated, node, path in \
                _o6_iv_cases(pids, areas, "iv5"):
            rid = f"V5-IV-{len(records) + 1:04d}"
            records.append(_iv_rec5(
                rid, cls, label, state, intended, violated, node,
                path, facts, revs, f"iv5:{cls}:g{rnd}"))
    kept, drops = V4.validate4(records, "iv5")
    kept, n_dedup = dedupe(kept, all_prompts(exclude=PARTS / "iv_o6.jsonl"))
    assert_train_clean(kept, "iv_o6")
    assign_splits(kept, quota=12)
    write_part("iv_o6", kept)
    return report("iv_o6", {
        "generated": len(records), "yangson_drops": drops,
        "deduped": n_dedup, "final": len(kept),
        "verdicts": dict(Counter(
            r["fact"]["intended_verdict"] for r in kept))})


# ---------------------------------------------------------------- SR/TE
def _srte_pair5(sr_id, te_id, template, variant, sentence, before,
                after, edits, edited_full, facts, revs):
    group = f"scen5:{template}:v{variant}"
    state_txt = _pretty(before)
    bmap, amap = V4._leaf_map(before), V4._leaf_map(after)
    changed = sorted(p for p in set(bmap) | set(amap)
                     if bmap.get(p) != amap.get(p))
    preserved = sorted(p for p in bmap
                       if p in amap and bmap[p] == amap[p])
    if edited_full in facts:
        src = {"modules": V4.src_modules([edited_full], facts, revs)}
    else:
        src = {"modules": V4.src_modules_any([edited_full], revs)}
    sr = {
        "id": sr_id, "family": "state_reconstruction",
        "origin": "template_instance_v5", "task_form": "full_state",
        "executable_on_device": False, "scenario_group": group,
        "prompt": (f"Apply this edit to the configuration state and "
                   f"return the full resulting state. Preserve every "
                   f"value the edit does not change.\n\nEdit: "
                   f"{sentence}\n\nState:\n{state_txt}"),
        "completion": _pretty(after),
        "fact": {"edited_path": edited_full,
                 "changed_paths": changed,
                 "preserved_paths": preserved,
                 "schema_only_reason": None,
                 "edits": edits,
                 "before_file": (f"instances_v5/srte5/"
                                 f"{sr_id}-before.json"),
                 "after_file": (f"instances_v5/srte5/"
                                f"{sr_id}-after.json")},
        "source": src, "validation": None,
        "_before": before, "_after": after}
    te = {
        "id": te_id, "family": "typed_edit",
        "origin": "template_instance_v5", "task_form": "edit_spec",
        "executable_on_device": False, "scenario_group": group,
        "prompt": (f"Return the typed edit that transforms the state "
                   f"below as instructed — the edit operations only, "
                   f"not the full state. Each edit names its target "
                   f"list and key. Preserve every value the edit does "
                   f"not touch.\n\nEdit: {sentence}\n\nState:\n"
                   f"{state_txt}"),
        "completion": _pretty({"edits": edits}),
        "fact": {"edits": edits, "edited_path": edited_full,
                 "before_file": (f"instances_v5/srte5/"
                                 f"{te_id}-before.json"),
                 "after_file": (f"instances_v5/srte5/"
                                f"{te_id}-after.json")},
        "source": src, "validation": None,
        "_before": before, "_after": after}
    return sr, te


def _o6_scenarios(pids, area_pairs):
    """(template, variant, sentence, before, after, edits, edited)"""
    out = []
    for v, (pid, (a1, a2)) in enumerate(zip(pids, area_pairs)):
        keys1 = {O6_LIST: {"id": pid},
                 O6_AREA_LIST: {"area-id": a1}}
        keys2 = {O6_LIST: {"id": pid},
                 O6_AREA_LIST: {"area-id": a2}}
        base = [{"area-id": a1, "default-cost": 10},
                {"area-id": a2, "default-cost": 20}]
        # set_default_cost on a1
        after = [{"area-id": a1, "default-cost": 50},
                 {"area-id": a2, "default-cost": 20}]
        out.append(("o6_set_cost", v,
                    f"Set the OSPFv3 default-cost of area {a1} in "
                    f"process {pid} from 10 to 50. Change nothing "
                    f"else.",
                    _o6_state(_o6_proc(pid, base)),
                    _o6_state(_o6_proc(pid, after)),
                    [V4._edit(P_O6COST, "set", O6_AREA_LIST,
                              {"area-id": a1}, keys1, old=10, new=50)],
                    P_O6COST))
        # add_area a3
        a3 = 3 + v
        after2 = base + [{"area-id": a3, "default-cost": 30}]
        out.append(("o6_add_area", v,
                    f"Add OSPFv3 area {a3} with default-cost 30 to "
                    f"process {pid}. Change nothing else.",
                    _o6_state(_o6_proc(pid, base)),
                    _o6_state(_o6_proc(pid, after2)),
                    [V4._edit(O6_AREA_LIST, "add_entry", O6_AREA_LIST,
                              {"area-id": a3}, keys1,
                              new={"area-id": a3, "default-cost": 30})],
                    P_O6AREA))
        # remove_area a2
        after3 = [{"area-id": a1, "default-cost": 10}]
        out.append(("o6_remove_area", v,
                    f"Remove OSPFv3 area {a2} from process {pid}. "
                    f"Change nothing else.",
                    _o6_state(_o6_proc(pid, base)),
                    _o6_state(_o6_proc(pid, after3)),
                    [V4._edit(O6_AREA_LIST, "remove_entry",
                              O6_AREA_LIST, {"area-id": a2}, keys2,
                              old={"area-id": a2, "default-cost": 20})],
                    P_O6AREA))
        # set_packet_size on a1
        after4 = [{"area-id": a1, "default-cost": 10,
                   "packet-size": 1500},
                  {"area-id": a2, "default-cost": 20}]
        out.append(("o6_set_pkt", v,
                    f"Set the OSPFv3 packet-size of area {a1} in "
                    f"process {pid} to 1500. Change nothing else.",
                    _o6_state(_o6_proc(pid, base)),
                    _o6_state(_o6_proc(pid, after4)),
                    [V4._edit(P_O6PKT, "set", O6_AREA_LIST,
                              {"area-id": a1}, keys1, new=1500)],
                    P_O6PKT))
    return out


def gen_srte_o6(force: bool = False) -> dict:
    if not batch_guard("srte_o6", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    scenarios = _o6_scenarios(TRAIN_PIDS, [(1, 2), (2, 3),
                                           (3, 1), ("0.0.0.1", 2)])
    records = []
    for template, variant, sentence, before, after, edits, edited in \
            scenarios:
        sr, te = _srte_pair5(
            f"V5-SR-{len(records) + 1:04d}",
            f"V5-TE-{len(records) + 2:04d}",
            template, variant, sentence, before, after, edits,
            edited, facts, revs)
        records += [sr, te]
    kept, drops = V4.validate4(records, "srte5",
                               applier=V4.apply_edit)
    kept, n_dedup = dedupe(kept, all_prompts(
        exclude=PARTS / "srte_o6.jsonl"))
    assert_train_clean(kept, "srte_o6")
    assign_splits(kept, quota=8)
    write_part("srte_o6", kept)
    return report("srte_o6", {
        "generated": len(records), "yangson_drops": drops,
        "deduped": n_dedup, "final": len(kept),
        "families": dict(Counter(r["family"] for r in kept))})


# ---------------------------------------------------------------- RS
SC_B = "/native/interface/GigabitEthernet/storm-control/broadcast/level/threshold/rising-threshold"
SC_BF = "/native/interface/GigabitEthernet/storm-control/broadcast/level/threshold/falling-threshold"
SC_M = "/native/interface/GigabitEthernet/storm-control/multicast/level/threshold/rising-threshold"
SC_U = "/native/interface/GigabitEthernet/storm-control/unicast/level/threshold/rising-threshold"
SLA_FREQ = "/native/ip/sla/entry/sla-param/icmp-echo-case/icmp-echo/frequency"
SLA_THRESH = "/native/ip/sla/entry/sla-param/icmp-echo-case/icmp-echo/threshold"
SLA_TIMEOUT = "/native/ip/sla/entry/sla-param/icmp-echo-case/icmp-echo/timeout"
SLA_NUM = "/native/ip/sla/entry/number"
NAT_PLEN = "/native/ip/nat/pool/prefix-choice/prefix-length/prefix-length"
NAT_START = "/native/ip/nat/pool/start-address"
RM_SEQ = "/native/route-map/route-map-seq/sequence"
VRRP_GID = "/native/interface/GigabitEthernet/vrrp/vrrp-group/group-id"
VRRP_ADDR = "/native/interface/GigabitEthernet/vrrp/vrrp-group/address-family/ipv4/address/primary/address"
VTY_LAST = "/native/line/vty/last"
VTY_LEVEL = "/native/line/vty/accounting/commands/enable-level"
V6_PREFIX = "/native/ipv6/route/ipv6-route-list/prefix"
V6_FWD = "/native/ipv6/route/ipv6-route-list/ipv6-fwd-list/fwd"
V6_INH = "/native/ipv6/route/ipv6-route-list/ipv6-fwd-list/interface-next-hop/ipv6-address"


def _rule(text, path, questions):
    return {"text": text, "paths": [path], "questions": questions}


def _capq(pid, ri, noun, vals, cap, fmt="{v}"):
    return [(f"{noun} is set to {fmt.format(v=v)} (scenario "
             f"{i + 1}). Is that allowed?",
             v <= cap,
             f"profile {pid} rule ({ri}) caps {noun} at {cap}; "
             f"{v} {'is within the cap' if v <= cap else 'exceeds it'}")
            for i, v in enumerate(vals)]


def _floorq(pid, ri, noun, vals, floor):
    return [(f"{noun} is set to {v} (scenario {i + 1}). Is that "
             f"allowed?", v >= floor,
             f"profile {pid} rule ({ri}) requires {noun} of at "
             f"least {floor}; {v} "
             f"{'meets it' if v >= floor else 'is below it'}")
            for i, v in enumerate(vals)]


def _netq(pid, ri, noun, ips, net):
    network = _ipaddr.ip_network(net)
    return [(f"{noun} is {ip}. Is that allowed?",
             _ipaddr.ip_address(ip) in network,
             f"profile {pid} rule ({ri}) requires {noun} in "
             f"{net}; {ip} "
             f"{'is in that range' if _ipaddr.ip_address(ip) in network else 'is outside it'}")
            for ip in ips]


def _rs_profiles5():
    P = []

    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})

    prof("P23", "OSPFv3 design standard", [
        _rule("OSPFv3 process ids must not exceed 100", P_O6ID,
              _capq("P23", 1, "The OSPFv3 process id",
                    [1, 5, 10, 50, 99, 100, 101, 200, 500, 1000,
                     65535, 2, 100, 150, 42], 100)),
        _rule("OSPFv3 area default-cost must not exceed 1000",
              P_O6COST,
              _capq("P23", 2, "The OSPFv3 area default-cost",
                    [0, 1, 10, 100, 999, 1000, 1001, 5000, 16777214,
                     50, 1000, 2000, 10, 100, 777], 1000)),
        _rule("OSPFv3 area packet-size must not exceed 1500",
              P_O6PKT,
              _capq("P23", 3, "The OSPFv3 area packet-size",
                    [576, 1000, 1280, 1400, 1499, 1500, 1501, 1600,
                     4470, 9000, 10000, 1200, 1500, 1480, 1550],
                    1500)),
        _rule("numeric OSPFv3 area ids must not exceed 10", P_O6AREA,
              _capq("P23", 4, "The numeric OSPFv3 area id",
                    [0, 1, 2, 3, 5, 9, 10, 11, 20, 50, 100, 255, 4,
                     10, 7], 10)),
    ])
    pairs = [(80, 20), (50, 49), (50, 50), (20, 30), (90, 10),
             (10, 10), (75, 74), (75, 75), (60, 0), (30, 45),
             (100, 99), (40, 40), (55, 54), (25, 26), (88, 1)]
    prof("P24", "storm-control policy", [
        _rule("broadcast storm-control rising threshold must not "
              "exceed 80 percent", SC_B,
              _capq("P24", 1, "The broadcast storm-control rising "
                    "threshold (percent)",
                    [0, 10, 25, 50, 75, 79, 80, 81, 90, 95, 100, 60,
                     80, 85, 20], 80)),
        _rule("multicast storm-control rising threshold must not "
              "exceed 50 percent", SC_M,
              _capq("P24", 2, "The multicast storm-control rising "
                    "threshold (percent)",
                    [0, 5, 10, 25, 49, 50, 51, 60, 75, 100, 30, 50,
                     55, 15, 45], 50)),
        _rule("unicast storm-control rising threshold must not "
              "exceed 50 percent", SC_U,
              _capq("P24", 3, "The unicast storm-control rising "
                    "threshold (percent)",
                    [0, 5, 15, 25, 40, 49, 50, 51, 65, 80, 100, 35,
                     50, 52, 45], 50)),
        _rule("the falling threshold must be below the rising "
              "threshold", SC_BF,
              [(f"Broadcast storm-control is configured with rising "
                f"threshold {r} and falling threshold {f}. Is that "
                f"allowed?", f < r,
                f"profile P24 rule (4) requires the falling "
                f"threshold to be below the rising threshold; "
                f"{f} {'is below' if f < r else 'is not below'} {r}")
               for r, f in pairs]),
    ])
    prof("P25", "IP SLA basics", [
        _rule("IP SLA icmp-echo frequency must be at least 60 "
              "seconds", SLA_FREQ,
              _floorq("P25", 1, "The IP SLA icmp-echo frequency "
                      "(seconds)",
                      [1, 5, 10, 30, 59, 60, 61, 120, 300, 3600, 45,
                       60, 90, 15, 600], 60)),
        _rule("IP SLA icmp-echo threshold must not exceed 5000 ms",
              SLA_THRESH,
              _capq("P25", 2, "The IP SLA icmp-echo threshold (ms)",
                    [0, 100, 1000, 4999, 5000, 5001, 10000, 60000,
                     250, 5000, 7500, 50, 4999, 3000, 5001], 5000)),
        _rule("IP SLA entry numbers must not exceed 9999", SLA_NUM,
              _capq("P25", 3, "The IP SLA entry number",
                    [1, 10, 100, 999, 9999, 10000, 50000, 2147483647,
                     5, 9999, 12345, 42, 9998, 10000, 777], 9999)),
        _rule("IP SLA icmp-echo timeout must not exceed 60000 ms",
              SLA_TIMEOUT,
              _capq("P25", 4, "The IP SLA icmp-echo timeout (ms)",
                    [0, 1000, 5000, 59999, 60000, 60001, 120000,
                     604800000, 30000, 60000, 61000, 2500, 59999,
                     45000, 70000], 60000)),
    ])
    prof("P26", "NAT and route-map basics", [
        _rule("NAT pool prefix-length must be at least 24", NAT_PLEN,
              _floorq("P26", 1, "The NAT pool prefix-length",
                      [1, 8, 16, 23, 24, 25, 28, 29, 30, 20, 24, 26,
                       12, 30, 27], 24)),
        _rule("route-map sequence numbers must not exceed 100",
              RM_SEQ,
              _capq("P26", 2, "The route-map sequence number",
                    [0, 10, 20, 50, 99, 100, 101, 200, 65535, 5, 100,
                     110, 30, 90, 100], 100)),
        _rule("NAT pool addresses must be in 10.0.0.0/8", NAT_START,
              _netq("P26", 3, "A NAT pool start address",
                    ["10.0.0.1", "10.1.0.1", "172.16.0.1",
                     "192.168.0.1", "10.255.0.1", "10.0.1.1",
                     "11.0.0.1", "10.0.0.254", "172.20.0.1",
                     "10.9.8.7", "192.168.1.1", "10.0.0.9",
                     "10.200.0.1", "8.8.4.4", "10.3.3.3"],
                    "10.0.0.0/8")),
        _rule("route-map sequence numbers must be multiples of 10",
              RM_SEQ,
              [(f"The route-map sequence number is set to {v}. Is "
                f"that allowed?", v % 10 == 0,
                f"profile P26 rule (4) requires route-map sequence "
                f"numbers to be multiples of 10; {v} "
                f"{'is one' if v % 10 == 0 else 'is not one'}")
               for v in [0, 10, 20, 15, 30, 40, 50, 55, 60, 70, 80,
                         90, 100, 105, 110]]),
    ])
    prof("P27", "gateway redundancy and line access", [
        _rule("VRRP group ids must not exceed 16", VRRP_GID,
              _capq("P27", 1, "The VRRP group id",
                    [1, 2, 5, 10, 15, 16, 17, 32, 100, 255, 3, 16,
                     20, 8, 16], 16)),
        _rule("VRRP virtual addresses must be in 10.0.0.0/8",
              VRRP_ADDR,
              _netq("P27", 2, "A VRRP virtual address",
                    ["10.0.0.254", "10.1.1.254", "172.16.0.254",
                     "192.168.0.254", "10.255.255.254", "10.0.1.1",
                     "11.0.0.254", "10.0.0.1", "172.31.0.1",
                     "10.20.30.40", "8.8.8.8", "10.0.1.254",
                     "169.254.0.254", "10.100.0.254", "192.168.1.1"],
                    "10.0.0.0/8")),
        _rule("the last vty line must not exceed 15", VTY_LAST,
              _capq("P27", 3, "The last vty line number",
                    [0, 1, 5, 9, 10, 14, 15, 16, 20, 33, 98, 4, 15,
                     17, 11], 15)),
        _rule("vty accounting enable-level must not exceed 7",
              VTY_LEVEL,
              _capq("P27", 4, "The vty accounting enable-level",
                    [0, 1, 3, 5, 7, 8, 10, 15, 2, 7, 9, 4, 6, 7, 12],
                    7)),
    ])
    ula = ["fd00::/64", "fd12:3456::/64", "fc00::/64", "fdff::/64",
           "2001:4860::/64", "fe80::/64", "fd00:1::/64", "3fff::/64",
           "fdab:cd00::/64", "2001:470::/64", "fc99::/64",
           "fd00:dead::/64", "64:ff9b::/64", "fd55::/64",
           "2001::/64"]
    prof("P28", "IPv6 addressing plan", [
        _rule("static IPv6 route prefixes must be within fd00::/8",
              V6_PREFIX,
              [(f"A static IPv6 route is configured for prefix {p}. "
                f"Is that allowed?",
                _ipaddr.ip_network(p).network_address in
                _ipaddr.ip_network("fd00::/8"),
                f"profile P28 rule (1) requires static IPv6 route "
                f"prefixes within fd00::/8; {p} "
                f"{'is within it' if _ipaddr.ip_network(p).network_address in _ipaddr.ip_network('fd00::/8') else 'is outside it'}")
               for p in ula]),
        _rule("static IPv6 route next hops must be link-local "
              "(fe80::/10)", V6_FWD,
              _netq("P28", 2, "A static IPv6 route next hop",
                    ["fe80::1", "fe80::250:56ff:fe00:1", "fd00::1",
                     "2001:4860::1", "febf::9", "fe90::2", "fe80::99",
                     "ff02::1", "fe80::a634:d9ff:fe07:1", "fd12::1",
                     "fe81::5", "2001::1", "fe80::254", "fec0::1",
                     "feaa::7"], "fe80::/10")),
        _rule("IPv6 interface next hops must be link-local "
              "(fe80::/10)", V6_INH,
              _netq("P28", 3, "An IPv6 interface next hop",
                    ["fe80::2", "fe80::1:1", "fd00::2", "fe80::77",
                     "2001:4860::2", "febf::1", "fe95::3", "fe80::b",
                     "ff02::2", "fdff::2", "fe82::8", "2001::2",
                     "fe80::253", "fec0::2", "feab::9"], "fe80::/10")),
        _rule("static IPv6 route prefix lengths must not exceed 64",
              V6_PREFIX,
              [(f"A static IPv6 route is configured for prefix "
                f"fd00:0:0:{i:x}::/{ln}. Is that allowed?",
                ln <= 64,
                f"profile P28 rule (4) caps static IPv6 route "
                f"prefix lengths at 64; /{ln} "
                f"{'is within the cap' if ln <= 64 else 'exceeds it'}")
               for i, ln in enumerate(
                   [48, 64, 65, 96, 128, 32, 64, 56, 72, 64, 80, 60,
                    64, 127, 52])]),
    ])
    return P


def _rs_profiles_holdout():
    P = []

    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})

    prof("P29", "OSPFv3 change control (reserved range)", [
        _rule("OSPFv3 process ids must be at least 1000", P_O6ID,
              _floorq("P29", 1, "The OSPFv3 process id",
                      [1, 100, 999, 1000, 1001, 5000, 65000, 999,
                       2000, 1000, 500, 10000, 1000, 42, 65535],
                      1000)),
        _rule("OSPFv3 area default-cost must be a multiple of 100",
              P_O6COST,
              [(f"The OSPFv3 area default-cost is set to {v} "
                f"(scenario {i + 1}). Is that allowed?",
                v % 100 == 0,
                f"profile P29 rule (2) requires OSPFv3 area "
                f"default-cost to be a multiple of 100; {v} "
                f"{'is one' if v % 100 == 0 else 'is not one'}")
               for i, v in enumerate(
                   [0, 100, 200, 150, 1000, 1050, 50, 300, 999,
                    10000, 250, 400, 100, 16777200, 16777214])]),
        _rule("OSPFv3 area packet-size must be exactly 1500",
              P_O6PKT,
              [(f"The OSPFv3 area packet-size is set to {v} "
                f"(scenario {i + 1}). Is that allowed?",
                v == 1500,
                f"profile P29 rule (3) requires OSPFv3 area "
                f"packet-size of exactly 1500; {v} "
                f"{'is 1500' if v == 1500 else 'is not 1500'}")
               for i, v in enumerate(
                   [576, 1500, 1499, 1501, 9000, 1500, 1280, 1500,
                    10000, 1400, 1500, 1600, 1500, 576, 1500])]),
        _rule("numeric OSPFv3 area ids must not exceed 50",
              P_O6AREA,
              _capq("P29", 4, "The numeric OSPFv3 area id",
                    [0, 1, 10, 49, 50, 51, 100, 25, 50, 60, 5, 50,
                     51, 33, 50], 50)),
    ])
    pairs = [(20, 10), (20, 19), (20, 20), (15, 16), (20, 0),
             (10, 10), (20, 18), (20, 21), (12, 11), (16, 16),
             (18, 17), (20, 25), (20, 1), (14, 15), (20, 17)]
    prof("P30", "storm-control strict (core ports)", [
        _rule("broadcast storm-control rising threshold must not "
              "exceed 20 percent", SC_B,
              _capq("P30", 1, "The broadcast storm-control rising "
                    "threshold (percent)",
                    [0, 5, 10, 19, 20, 21, 50, 80, 100, 15, 20, 25,
                     20, 30, 12], 20)),
        _rule("multicast storm-control rising threshold must not "
              "exceed 20 percent", SC_M,
              _capq("P30", 2, "The multicast storm-control rising "
                    "threshold (percent)",
                    [0, 5, 10, 19, 20, 21, 50, 80, 100, 15, 20, 25,
                     20, 30, 12], 20)),
        _rule("unicast storm-control rising threshold must not "
              "exceed 20 percent", SC_U,
              _capq("P30", 3, "The unicast storm-control rising "
                    "threshold (percent)",
                    [0, 5, 10, 19, 20, 21, 50, 80, 100, 15, 20, 25,
                     20, 30, 12], 20)),
        _rule("the falling threshold must be below the rising "
              "threshold", SC_BF,
              [(f"Broadcast storm-control is configured with rising "
                f"threshold {r} and falling threshold {f}. Is that "
                f"allowed?", f < r,
                f"profile P30 rule (4) requires the falling "
                f"threshold to be below the rising threshold; "
                f"{f} {'is below' if f < r else 'is not below'} {r}")
               for r, f in pairs]),
    ])
    return P


def _rs_records(profiles, id_prefix, group_prefix, facts, revs):
    records = []
    for prof in profiles:
        pid, title = prof["pid"], prof["title"]
        profile_txt = "; ".join(
            f"({i + 1}) {r['text']}"
            for i, r in enumerate(prof["rules"]))
        header = (f"Answer using the deployment profile below, "
                  f"which overrides the base schema where they "
                  f"differ.\n\nDeployment profile {pid} ({title}): "
                  f"{profile_txt}.\n\n")
        for ri, r in enumerate(prof["rules"], 1):
            for qi, (q, allowed, why) in enumerate(r["questions"]):
                rid = f"{id_prefix}-{len(records) + 1:04d}"
                records.append({
                    "id": rid, "family": "revised_schema",
                    "origin": "template_instance_v5",
                    "scenario_group": (f"{group_prefix}:{pid} rule "
                                       f"({ri}):g{qi // 5}"),
                    "prompt": header + q,
                    "completion": (f"{'Yes' if allowed else 'No'}. "
                                   f"{why}."),
                    "fact": {"profile_rule": f"{pid} rule ({ri})",
                             "answer": {
                                 "verdict": ("allowed" if allowed
                                             else "not_allowed"),
                                 "rule": f"{pid} rule ({ri})"}},
                    "source": {"modules": V4.src_modules(
                        r["paths"], facts, revs),
                        "profile": (f"{pid} (authored, embedded in "
                                    f"prompt)")},
                    "validation": {"tool": "none",
                                   "note": "profile rule, not base "
                                           "schema"}})
    return records


def gen_rs(force: bool = False) -> dict:
    if not batch_guard("rs", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = _rs_records(_rs_profiles5(), "V5-RS", "rs5",
                          facts, revs)
    records, n_dedup = dedupe(records, all_prompts(
        exclude=PARTS / "rs.jsonl"))
    assert_train_clean(records, "rs")
    assign_splits(records, quota=24)
    write_part("rs", records)
    return report("rs", {
        "generated": len(records) + n_dedup, "deduped": n_dedup,
        "final": len(records),
        "verdicts": dict(Counter(r["fact"]["answer"]["verdict"]
                                 for r in records))})


# ------------------------------------------------------------ holdout-v5
def gen_holdout(force: bool = False) -> dict:
    if HOLDOUT_FILE.exists() and not force:
        print(f"holdout: file exists "
              f"({len(load_jsonl(HOLDOUT_FILE))} records) — skipping")
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    used = pm_used_paths()
    out: list[dict] = []

    # (a) PM at holdout interface lists — all child segments, one new
    # concrete path per (segment, normalized fact, type) group
    groups: dict[tuple, list[dict]] = defaultdict(list)
    for f in facts.values():
        if f["source"]["module"].endswith("-obsolete"):
            continue
        if f["path"] in used:
            continue
        if if_family(f["path"]) in HOLDOUT_LISTS:
            groups[(_iface_child(f["transp"]), norm_path(f["transp"]),
                    f["type"])].append(f)
    picked = []
    for _key, group in sorted(groups.items()):
        group.sort(key=lambda f: hashlib.sha256(
            f["path"].encode()).hexdigest())
        picked.append(group[0])
    picked.sort(key=lambda f: (_prio(f), f["path"]))
    for f in picked[:90]:
        r = _pm_rec5(f, f"V5-HPM-{len([x for x in out if x['family'] == 'path_meaning']) + 1:03d}",
                     revs, origin="generated_fact_v5_holdout")
        r["scenario_group"] = f"hpm5:{f['path']}"
        r["split"] = "held_out_v5"
        out.append(r)

    # (b) PM from reserved non-interface facts (sha256 mod 17 == 0)
    singles: dict[str, list[dict]] = defaultdict(list)
    for f in facts.values():
        if f["source"]["module"].endswith("-obsolete"):
            continue
        if f["path"] in used or not reserved_fact(f["path"]):
            continue
        cls = class5(f)
        if cls is not None:
            singles[cls].append(f)
    n_b = 0
    for cls, group in sorted(singles.items()):
        group.sort(key=lambda f: (_prio(f), f["path"]))
        for f in group[:6]:
            if n_b >= 72:
                break
            r = _pm_rec5(f, f"V5-HPM-{len([x for x in out if x['family'] == 'path_meaning']) + 1:03d}",
                         revs, origin="generated_fact_v5_holdout")
            r["scenario_group"] = f"hpm5:{f['path']}"
            r["split"] = "held_out_v5"
            out.append(r)
            n_b += 1

    # (c) OSPFv3 IV on the reserved pid/areas
    iv_recs = []
    for cls, label, state, intended, violated, node, path in \
            _o6_iv_cases((HO_PID,), HO_AREAS, "hiv5"):
        rid = f"V5-HIV-{len(iv_recs) + 1:03d}"
        r = _iv_rec5(rid, cls, label, state, intended, violated,
                     node, path, facts, revs, f"hiv5:{cls}")
        r["origin"] = "template_instance_v5_holdout"
        r["fact"]["instance_file"] = (
            f"instances_v5/iv5_holdout/{rid}-inst.json")
        r["split"] = "held_out_v5"
        iv_recs.append(r)
    iv_kept, iv_drops = V4.validate4(iv_recs, "iv5_holdout")

    # (d) OSPFv3 SR/TE on the reserved pid/areas
    srte_recs = []
    for template, variant, sentence, before, after, edits, edited in \
            _o6_scenarios((HO_PID,), [(50, "0.0.0.50")]):
        sr, te = _srte_pair5(
            f"V5-HSR-{len(srte_recs) + 1:03d}",
            f"V5-HTE-{len(srte_recs) + 2:03d}",
            template, variant, sentence, before, after, edits,
            edited, facts, revs)
        for r in (sr, te):
            r["origin"] = "template_instance_v5_holdout"
            r["scenario_group"] = f"hscen5:{template}:v{variant}"
            for k in ("before_file", "after_file"):
                r["fact"][k] = r["fact"][k].replace(
                    "instances_v5/srte5/", "instances_v5/srte5_holdout/")
            r["split"] = "held_out_v5"
        srte_recs += [sr, te]
    srte_kept, srte_drops = V4.validate4(
        srte_recs, "srte5_holdout", applier=V4.apply_edit)

    # (e) RS P29/P30
    rs_recs = _rs_records(_rs_profiles_holdout(), "V5-HRS", "hrs5",
                          facts, revs)
    for r in rs_recs:
        r["origin"] = "template_instance_v5_holdout"
        r["split"] = "held_out_v5"

    out += iv_kept + srte_kept + rs_recs
    # zero-overlap gate against everything else
    prompts = all_prompts(exclude=HOLDOUT_FILE)
    kept, n_overlap = dedupe(out, prompts)
    if n_overlap:
        raise SystemExit(f"holdout overlap: {n_overlap} prompts "
                         f"collide with prior files")
    HOLDOUT_FILE.write_text(
        "".join(json.dumps(r) + "\n" for r in kept))
    return report("holdout", {
        "final": len(kept),
        "by_family": dict(Counter(r["family"] for r in kept)),
        "iv_drops": iv_drops, "srte_drops": srte_drops,
        "overlap_dropped": n_overlap})


# ------------------------------------------------------------ finalize
PART_NAMES = ("pm", "iv_o6", "srte_o6", "rs")


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v5 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v5]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v5 parts")
    train_add = sorted((r for r in all_v5 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v5 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v5_additions.jsonl", train_add),
                        ("dev_v5_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/tmp/v5cov/{out_name}")
        cov_out.parent.mkdir(parents=True, exist_ok=True)
        cmd = [sys.executable, str(HERE / "v3_coverage.py"),
               "--cache", str(V4.COV_CACHE),
               "--files"] + [str(f) for f in files] + \
              ["--out", str(cov_out)]
        subprocess.run(cmd, check=True, capture_output=True,
                       text=True)
        return json.loads(cov_out.read_text())

    base_files = [CORPUS / "train_v3_combined.jsonl",
                  CORPUS / "train_v4_additions.jsonl",
                  CORPUS / "dev_v4_additions.jsonl"]
    before = coverage(base_files, "before5.json")
    after = coverage(base_files + [CORPUS / "train_v5_additions.jsonl",
                                   CORPUS / "dev_v5_additions.jsonl"],
                     "after5.json")
    addendum = {
        "corpus": "v5 additions (tranche 3, BREADTH; train/dev only; "
                  "benchmark v1, corpora v1-v4 and holdouts v3/v4 "
                  "frozen, untouched; no new combined file — the v3 "
                  "combined train remains the checkpoint)",
        "generator": "gen_corpus_v5.py",
        "plan": "yang-learn/CORPUS_V5_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V5_LOG.md",
        "splits": {
            "train_additions": {
                "total": len(train_add),
                "by_family": dict(Counter(
                    r["family"] for r in train_add)),
                "by_part": {n: sum(
                    1 for r in parts[n] if r["split"] == "train")
                    for n in PART_NAMES}},
            "dev_additions": {
                "total": len(dev_add),
                "by_family": dict(Counter(
                    r["family"] for r in dev_add)),
                "by_part": {n: sum(
                    1 for r in parts[n] if r["split"] == "dev")
                    for n in PART_NAMES}}},
        "held_out_v5": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v5.jsonl",
            "overlap": "zero prompts shared with any v1-v5 "
                       "train/dev file, holdout-v3, holdout-v4 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v5_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": after["denominator"],
            "denominator_normalized": after[
                "normalized_denominator"],
            "before_v5_raw": before["covered_strict_count"],
            "before_v5_normalized": before[
                "covered_strict_normalized"],
            "with_v5_additions_raw": after["covered_strict_count"],
            "with_v5_additions_normalized": after[
                "covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note": "not computed in this build (same as v4): the "
                    "Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "PM facts via pyang (wide load); IV/SR/TE "
                      "verdicts via yangson against the scoped "
                      "library (unmodified), intended labels "
                      "yangson disagreed with dropped, never "
                      "relabeled; SR/TE additionally apply-checked "
                      "with the v4 transparent-path applier; RS "
                      "verdicts via in-generator predicates; every "
                      "batch independently verified by fresh checker "
                      "code (verify_v5_*.py); all additions "
                      "prompt-deduped against every earlier split, "
                      "part and holdout",
        "blockers": [
            "B1: Cisco-IOS-XE-bgp (and Cisco-IOS-XE-rip) are "
            "absent from the scoped yangson library, so no BGP/RIP "
            "instance could be arbitrated; BGP appears in v5 as "
            "PM facts only (expanded beyond v4's basics cap). "
            "Extending the library requires re-validating all "
            "prior verdicts and was NOT done.",
            "VRF_DEF_MUST: static routes under ip/route/vrf "
            "require a full /native/vrf definition subtree to "
            "satisfy a cross-tree must; VRF route variants remain "
            "out of IV/SR/TE scope.",
            "NO_RENDERER: no deterministic CLI renderer exists "
            "for the new v5 families (OSPFv3, storm-control, "
            "ip-other), so PV was skipped for them (v4 precedent: "
            "OSPF PV skipped on the same ground)."],
    }
    (CORPUS / "manifest_v5_addendum.json").write_text(
        json.dumps(addendum, indent=1) + "\n")
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "held_out_v5": len(holdout),
        "train_by_family": addendum["splits"]["train_additions"]
        ["by_family"],
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "pm": gen_pm, "iv_o6": gen_iv_o6,
           "srte_o6": gen_srte_o6, "rs": gen_rs}


def main() -> int:
    args = sys.argv[1:]
    force = "--force" in args
    names = [a for a in args if not a.startswith("--")]
    if not names or names == ["all"]:
        names = list(BATCHES) + ["finalize"]
    for name in names:
        if name == "finalize":
            gen_finalize()
        else:
            BATCHES[name](force=force)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
