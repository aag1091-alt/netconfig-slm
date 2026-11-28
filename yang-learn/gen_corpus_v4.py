#!/usr/bin/env python3
"""Corpus v4 generator — BREADTH tranches (tranche 2).

Plan: yang-learn/CORPUS_V4_PLAN.md. Corpus v3 is a FROZEN CHECKPOINT:
this file never writes to any v1/v2/v3 corpus file. New artifacts only:
corpus/parts_v4/*.jsonl, corpus/instances_v4/, corpus/holdout_v4.jsonl,
corpus/train_v4_additions.jsonl, corpus/dev_v4_additions.jsonl,
corpus/manifest_v4_addendum.json.

Facts ONLY from pyang (wide load — the closure load in schema_tools
cannot see augment-only modules such as Cisco-IOS-XE-bgp; verdicts are
unaffected). Verdicts ONLY from yangson against the scoped library
(scoped-library.json, unmodified). Intended labels yangson disagrees
with are DROPPED, never relabeled.

v4 validator extension (documented in the plan): SemanticError is an
accepted rejection class for instance_validity when the yangson detail
cites the expected node (must/when violations surface as
SemanticError; the arbiter is still yangson).

Reservations (plan section 4) are enforced by construction and by
assert_train_clean(): interface lists FiveGigabitEthernet /
TwoGigabitEthernet are holdout-only; TwentyFiveGigE / HundredGigE are
excluded from all v4 train; TEST-NET-2/3 + 2001:db8 value domains,
HO-VRF, holdout-topo, HOLDOUT-ACL, EVAL-EDGE, OSPF pid 65100 and RS
profiles P21/P22 never appear in train/dev parts.
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from collections import Counter, defaultdict
from copy import deepcopy
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "coverage"))
import gen_corpus as G            # noqa: E402  (run_validator)
import gen_records as GR          # noqa: E402  (MODEL)
import generate_coverage as GC    # noqa: E402  (wide pyang load)
from gen_corpus_v2 import if_family, norm_path  # noqa: E402
from schema_tools import leaf_facts, schema_path, DATA_KWS  # noqa: E402

CORPUS = HERE / "corpus"
PARTS = CORPUS / "parts_v4"
INST = CORPUS / "instances_v4"
BUNDLE = HERE.parent.parent / "bundles" / "xe-2621"
LIBRARY = HERE / "scoped-library.json"
ROOT = G.ROOT
MODEL = GR.MODEL
COV_CACHE = Path.home() / "workspace" / "v3cov-cache" / "cov_cache.json"
FACTS_CACHE = (Path.home() / "workspace" / "v3cov-cache"
               / "facts_wide_v4.json")
HOLDOUT_FILE = CORPUS / "holdout_v4.jsonl"

V1_FILES = [CORPUS / f"{n}.jsonl"
            for n in ("train", "dev", "test", "benchmark")]
V2_FILES = [CORPUS / "train_v2_additions.jsonl",
            CORPUS / "dev_v2_additions.jsonl"]
V3_FILES = [CORPUS / "train_v3_additions.jsonl",
            CORPUS / "dev_v3_additions.jsonl",
            CORPUS / "held_out_v3.jsonl"]
EXTRA_FILES = [HERE / "held_out.jsonl", HERE / "records.jsonl"]

REJECTION4 = {"RawTypeError", "YangTypeError", "SchemaError",
              "SemanticError"}

# ------------------------------------------------------------ reservations
HOLDOUT_LISTS = {"FiveGigabitEthernet", "TwoGigabitEthernet"}
LEGACY_HOLDOUT_LISTS = {"TwentyFiveGigE", "HundredGigE"}
NO_TRAIN_LISTS = HOLDOUT_LISTS | LEGACY_HOLDOUT_LISTS
TRAIN_LISTS = ["GigabitEthernet", "TenGigabitEthernet",
               "FortyGigabitEthernet", "FastEthernet",
               "AppGigabitEthernet", "FiftyGigabitEthernet",
               "TwoHundredGigE", "FourHundredGigE", "Loopback"]
TESTNET_MARKERS = ("198.51.100.", "203.0.113.", "2001:db8",
                   "HO-VRF", "holdout-topo", "HOLDOUT-ACL", "EVAL-EDGE")


def load_jsonl(path: Path) -> list[dict]:
    if not path.exists():
        return []
    return [json.loads(l) for l in path.read_text().splitlines()
            if l.strip()]


def part_files() -> list[Path]:
    return sorted(PARTS.glob("*.jsonl")) if PARTS.exists() else []


def existing_files() -> list[Path]:
    files = V1_FILES + V2_FILES + V3_FILES + EXTRA_FILES + part_files()
    if HOLDOUT_FILE.exists():
        files.append(HOLDOUT_FILE)
    return files


def all_prompts(files=None, exclude: Path | None = None) -> set[str]:
    out = set()
    for fn in (files or existing_files()):
        if exclude is not None and fn == exclude:
            continue
        for r in load_jsonl(fn):
            out.add(r["prompt"])
    return out


def pm_used_paths(exclude: Path | None = None) -> set[str]:
    out = set()
    for fn in existing_files():
        if exclude is not None and fn == exclude:
            continue
        for r in load_jsonl(fn):
            if r["family"] == "path_meaning":
                p = r["fact"].get("path")
                if p:
                    out.add(p)
    return out


def dedupe(records, prompts):
    kept, dropped = [], 0
    for r in records:
        if r["prompt"] in prompts:
            dropped += 1
            continue
        prompts.add(r["prompt"])
        kept.append(r)
    return kept, dropped


def assign_splits(records, quota: int) -> None:
    """Deterministic group-ordered split (v3 discipline): sha256 of
    scenario_group; whole groups to dev until the quota is met."""
    groups: dict[str, list[dict]] = defaultdict(list)
    for r in records:
        groups[r["scenario_group"]].append(r)
    order = sorted(groups, key=lambda g: hashlib.sha256(
        g.encode()).hexdigest())
    dev_n = 0
    for g in order:
        split = "dev" if dev_n < quota else "train"
        for r in groups[g]:
            r["split"] = split
        if split == "dev":
            dev_n += len(groups[g])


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


def assert_train_clean(records, where: str) -> None:
    """Reservation enforcement for train/dev records."""
    for r in records:
        blob = r["prompt"] + "\n" + r["completion"]
        for marker in TESTNET_MARKERS:
            if marker in blob:
                raise SystemExit(
                    f"RESERVATION VIOLATION in {where}: {marker} "
                    f"in {r['id']}")
        fact = r.get("fact", {})
        fpath = fact.get("path") or fact.get("edited_path") or ""
        try:
            fam = if_family(fpath)
        except Exception:
            fam = None
        if fam in NO_TRAIN_LISTS:
            raise SystemExit(
                f"RESERVATION VIOLATION in {where}: list {fam} "
                f"in {r['id']}")


# ------------------------------------------------------------ wide facts
def _eligible() -> tuple[set, dict]:
    cache = json.loads(COV_CACHE.read_text())
    eligible = {p for p, e in cache["leaves"].items()
                if e["config"] and e["status"] != "obsolete"}
    return eligible, cache["stmt_index"]


def _constrained(f: dict) -> bool:
    t = f["type"]
    return (any(k in t for k in
                ("range", "enumeration", "pattern", "union"))
            or f["default"] is not None or f["when"] or f["must"]
            or f["kind"] == "leaf-list")


def wide_facts() -> dict:
    """path -> leaf_facts dict (+transp). Facts ONLY from pyang, wide
    load; eligible leaves only; constrained facts only (the PM/IV
    supply). Cached under ~/workspace/v3cov-cache (derived data; the
    bundle pin makes it reproducible)."""
    if FACTS_CACHE.exists():
        return json.loads(FACTS_CACHE.read_text())
    eligible, stmt_index = _eligible()
    ctx, info, errs = GC.load_schema(BUNDLE)
    if errs:
        raise SystemExit(f"wide load errors: {errs}")
    mod = ctx.get_module("Cisco-IOS-XE-native")
    facts: dict[str, dict] = {}

    def visit(stmt):
        p = schema_path(stmt)
        ent = stmt_index.get(p)
        if ent and ent[1] in eligible:
            f = leaf_facts(stmt)
            if _constrained(f):
                f["transp"] = ent[1]
                facts[p] = f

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
    FACTS_CACHE.write_text(json.dumps(facts))
    return facts


def mod_revisions() -> dict:
    """module name -> revision, from the wide load (for record
    provenance). Cached alongside the facts."""
    rev_file = FACTS_CACHE.with_name("mod_rev_v4.json")
    if rev_file.exists():
        return json.loads(rev_file.read_text())
    ctx, _info, _errs = GC.load_schema(BUNDLE)
    revs: dict[str, str | None] = {}
    for (name, _rev), stmt in ctx.modules.items():
        if name not in revs:
            r = stmt.search_one("revision")
            revs[name] = r.arg if r is not None else None
    rev_file.write_text(json.dumps(revs))
    return revs


def src_modules(paths: list[str], facts: dict, revs: dict) -> list[dict]:
    """RS/PV-style source block: module + revision + paths, grouped."""
    by_mod: dict[str, list[str]] = defaultdict(list)
    for p in paths:
        f = facts.get(p)
        if f is None:
            raise SystemExit(f"no fact for source path {p}")
        by_mod[f["source"]["module"]].append(p)
    return [{"module": m, "revision": revs.get(m), "paths": sorted(ps)}
            for m, ps in sorted(by_mod.items())]


# ------------------------------------------------------------ validation
def _chunks(seq, n):
    for i in range(0, len(seq), n):
        yield seq[i:i + n]


def validate4(records: list[dict], subdir: str,
              applier=None) -> tuple[list[dict], dict]:
    """Yangson arbitration for IV / SR / TE / PV records.

    Records carry private keys: _instance (IV/PV), _before/_after
    (SR/TE). Intended labels yangson disagrees with are DROPPED and
    counted, never relabeled. SR/TE additionally require the
    independent apply-check (applier(before, fact.edits) == after)
    when an applier is supplied."""
    inst_dir = INST / subdir
    inst_dir.mkdir(parents=True, exist_ok=True)
    jobs: dict[str, list] = {}   # filename -> [record, role]
    for r in records:
        rid = r["id"]
        if "_instance" in r:
            fn = f"{rid}-inst.json"
            (inst_dir / fn).write_text(
                json.dumps(r["_instance"], indent=1))
            jobs[fn] = [r, "instance"]
        if "_before" in r:
            fn = f"{rid}-before.json"
            (inst_dir / fn).write_text(
                json.dumps(r["_before"], indent=1))
            jobs[fn] = [r, "before"]
            fn = f"{rid}-after.json"
            (inst_dir / fn).write_text(
                json.dumps(r["_after"], indent=1))
            jobs[fn] = [r, "after"]
    verdicts: dict[str, dict] = {}
    for chunk in _chunks(sorted(jobs), 400):
        verdicts.update(G.run_validator(BUNDLE, LIBRARY, inst_dir,
                                        chunk))
    kept, drops = [], Counter()
    by_id: dict[str, dict] = {}
    for fn, (r, role) in jobs.items():
        by_id.setdefault(r["id"], {})[role] = verdicts[fn]
    for r in records:
        rid = r["id"]
        got = by_id.get(rid, {})
        fam = r["family"]
        ok, why = True, None
        if fam == "instance_validity":
            v = got.get("instance", {})
            intended = r["fact"]["intended_verdict"]
            if v.get("verdict") != intended:
                ok, why = False, f"verdict:{v.get('verdict')}"
            elif intended == "invalid":
                detail = v.get("detail") or ""
                m = re.match(r"(\w+Error)", detail)
                if not m or m.group(1) not in REJECTION4:
                    ok, why = False, f"class:{detail[:40]}"
                elif r["fact"]["expected_node"] not in detail:
                    ok, why = False, "node-mismatch"
            if ok:
                val = {"tool": "yangson", "verdict": v["verdict"],
                       "verdict_kind": ("accepted" if intended == "valid"
                                        else "expected_rejection"),
                       "detail": v.get("detail")}
                if intended == "invalid":
                    val["expected_node"] = r["fact"]["expected_node"]
                r["validation"] = val
        elif fam in ("state_reconstruction", "typed_edit"):
            vb = got.get("before", {}).get("verdict")
            va = got.get("after", {}).get("verdict")
            if vb != "valid":
                ok, why = False, f"before:{vb}"
            elif va != "valid":
                ok, why = False, f"after:{va}"
            elif applier is not None:
                try:
                    applied = applier(deepcopy(r["_before"]),
                                      r["fact"]["edits"])
                    if applied != r["_after"]:
                        ok, why = False, "apply-mismatch"
                except Exception as e:  # applier failure = drop
                    ok, why = False, f"apply-error:{e}"
            if ok:
                r["validation"] = {"tool": "yangson",
                                   "verdict": "valid",
                                   "verdict_kind": "accepted",
                                   "detail": None}
        elif fam == "paired_view":
            v = got.get("instance", {})
            if v.get("verdict") != "valid":
                ok, why = False, f"verdict:{v.get('verdict')}"
            elif r["fact"].get("round_trip") != "pass":
                ok, why = False, "round-trip"
            if ok:
                r["validation"] = {
                    "tool": "yangson+ciscoconfparse2-round-trip",
                    "verdict": "valid", "round_trip": "pass"}
        if ok:
            kept.append(r)
        else:
            drops[why.split(":")[0]] += 1
            drops[f"detail:{why}"] += 0  # keep counter shape simple
            print(f"  DROP {rid}: {why}")
    for r in kept:
        for k in ("_instance", "_before", "_after"):
            r.pop(k, None)
    return kept, {"dropped": sum(v for k, v in drops.items()
                                 if not k.startswith("detail:")),
                  "drop_reasons": {k: v for k, v in drops.items()
                                   if not k.startswith("detail:")}}


# ------------------------------------------------------------ applier
def _list_keys() -> dict:
    """transparent list path -> key leaf names, from the cov cache
    stmt_index kinds plus pyang (wide) — the cache has kinds only, so
    keys come from a small pyang pass cached with the facts."""
    key_file = FACTS_CACHE.with_name("list_keys_v4.json")
    if key_file.exists():
        return json.loads(key_file.read_text())
    _eligible_set, stmt_index = _eligible()
    ctx, _i, _e = GC.load_schema(BUNDLE)
    mod = ctx.get_module("Cisco-IOS-XE-native")
    out: dict[str, list[str]] = {}

    def walk(stmt):
        for child in getattr(stmt, "i_children", []) or []:
            if child.keyword not in DATA_KWS:
                continue
            if child.keyword == "list":
                p = schema_path(child)
                ent = stmt_index.get(p)
                if ent:
                    k = child.search_one("key")
                    out[ent[1]] = (k.arg.split() if k is not None
                                   else [])
            walk(child)

    for top in getattr(mod, "i_children", []) or []:
        if top.keyword in DATA_KWS:
            walk(top)
    key_file.write_text(json.dumps(out))
    return out


LIST_KEYS: dict = {}


def _select(lst: list, key: dict, acc: str) -> dict:
    entry = next((e for e in lst
                  if all(e.get(k) == v for k, v in key.items())), None)
    if entry is None:
        raise KeyError(f"no entry at {acc} for {key}")
    return entry


def _child(node: dict, seg: str):
    """Dict child by transparent segment, tolerating a qualified
    member name (e.g. 'Cisco-IOS-XE-acl:extended')."""
    if seg in node:
        return node[seg]
    for k in node:
        if k.endswith(":" + seg):
            return node[k]
    return None


def apply_edit(state: dict, edits: list[dict]) -> dict:
    """Generic transparent-path applier (generator-side; batch
    verifiers re-implement it independently).

    Edit: {target: {list, key}, keys: {list_path: {leaf: value}},
           path, op: set|unset|add_entry|remove_entry, old, new}.
    Navigation walks the transparent path; whenever the current node
    is a list, the entry is selected by edit['keys'][<list path>]."""
    if not LIST_KEYS:
        LIST_KEYS.update(_list_keys())
    root_key = next(iter(state))
    for edit in edits:
        segs = [s for s in edit["path"].split("/") if s][1:]  # drop native
        keys = edit.get("keys", {})
        op = edit["op"]
        walk = segs if op in ("add_entry", "remove_entry") else segs[:-1]
        node = state[root_key]
        acc = "/native"
        for seg in walk:
            if isinstance(node, list):
                node = _select(node, keys[acc], acc)
            if not isinstance(node, dict):
                raise TypeError(f"scalar at {acc}")
            nxt = acc + "/" + seg
            child = _child(node, seg)
            if child is None:
                if op in ("set", "add_entry"):
                    child = [] if nxt in LIST_KEYS else {}
                    node[seg] = child
                else:
                    raise KeyError(f"missing {nxt}")
            node = child
            acc = nxt
        if op in ("add_entry", "remove_entry"):
            if not isinstance(node, list):
                raise TypeError(f"{op} target is not a list at {acc}")
            if op == "add_entry":
                node.append(edit["new"])
            else:
                key = keys.get(edit["path"]) or \
                    edit["target"]["key"]
                node[:] = [e for e in node
                           if not all(e.get(k) == v
                                      for k, v in key.items())]
        else:
            if isinstance(node, list):
                node = _select(node, keys[acc], acc)
            leaf = segs[-1]
            if op == "set":
                node[leaf] = edit["new"]
            elif op == "unset":
                node.pop(leaf, None)
            else:
                raise ValueError(op)
    return state


# ---------------------------------------------------------------- PM
def _prio(f: dict) -> int:
    t = f["type"]
    return (0 if (f["when"] or f["must"]) else
            1 if "pattern" in t else
            2 if "union" in t else
            3 if ("range" in t or "enumeration" in t) else 4)


def _pm_rec(fact: dict, rid: str, revs: dict) -> dict:
    completion = f"{fact['type']}"
    if fact["default"] is not None:
        completion += f" Default: {fact['default']}."
    if fact["description"]:
        completion += f" Meaning: {fact['description']}"
    return {
        "id": rid, "family": "path_meaning",
        "origin": "generated_fact_v4",
        "scenario_group": f"pm4:{fact['path']}",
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


# subtree caps for non-interface PM (normalized-fact counts; plan §5)
PM_CAPS = {"ospfv3": 350, "bgp_basics": 300, "aaa": 200,
           "route_map": 200, "line": 200, "ipv6_top": 200}
PM_SKIP_PREFIXES = ("/native/router/ospf/",)  # obsolete module tree
TRAIN_LISTS_EXTRA = ["Port-channel", "Vlan", "Tunnel"]


def _pm_subtree(fact: dict) -> str | None:
    t = fact["transp"]
    if any(t.startswith(p) for p in PM_SKIP_PREFIXES):
        return None
    if t.startswith("/native/interface/"):
        parts = t.split("/")
        seg = parts[4] if len(parts) > 4 else ""
        if seg == "ip":
            return "iface_ip"
        if seg == "ipv6":
            return "iface_ipv6"
        if len(parts) == 5:
            return "iface_admin"
        return None  # other interface subtrees: not batch 1
    if t.startswith("/native/ip/route"):
        return "route"
    if t.startswith("/native/router/router-ospf"):
        return "ospf"
    if t.startswith("/native/router/ospfv3"):
        return "ospfv3"
    if t.startswith("/native/router/bgp"):
        seg = t.split("/")[4] if len(t.split("/")) > 4 else ""
        return "bgp_basics" if seg in ("bgp", "neighbor", "timers",
                                       "peer-group", "id") else None
    if t.startswith("/native/ip/access-list"):
        return "acl"
    if t.startswith("/native/ntp"):
        return "ntp"
    if t.startswith("/native/snmp-server"):
        return "snmp"
    if t.startswith("/native/aaa"):
        return "aaa"
    if t.startswith("/native/vrf"):
        return "vrf"
    if t.startswith("/native/route-map"):
        return "route_map"
    if t.startswith("/native/line"):
        return "line"
    if t.startswith("/native/ip/dhcp"):
        return "dhcp"
    if t.startswith("/native/ipv6"):
        return "ipv6_top"
    return None


def gen_pm(force: bool = False) -> dict:
    if not batch_guard("pm", force):
        return {"skipped": True}
    facts = wide_facts()
    revs = mod_revisions()
    used = pm_used_paths(exclude=PARTS / "pm.jsonl")
    prompts = all_prompts(exclude=PARTS / "pm.jsonl")

    # group interface facts by normalized transp + type
    iface_groups: dict[tuple, list[dict]] = defaultdict(list)
    singles: dict[str, list[dict]] = defaultdict(list)
    for f in facts.values():
        if f["source"]["module"].endswith("-obsolete"):
            continue
        sub = _pm_subtree(f)
        if sub is None or f["path"] in used:
            continue
        if sub.startswith("iface"):
            lst = if_family(f["path"])
            if lst in NO_TRAIN_LISTS:
                continue
            norm_t = norm_path(f["transp"])
            iface_groups[(sub, norm_t, f["type"])].append(f)
        else:
            singles[sub].append(f)

    selected: list[dict] = []
    # interface facts: up to 2 train lists per normalized fact,
    # GigabitEthernet preferred, then hash rotation for spread
    for (sub, _nt, _ty), group in sorted(iface_groups.items()):
        group.sort(key=lambda f: (
            0 if if_family(f["path"]) == "GigabitEthernet" else 1,
            hashlib.sha256(f["path"].encode()).hexdigest()))
        picked = [f for f in group
                  if if_family(f["path"]) in TRAIN_LISTS
                  or if_family(f["path"]) in TRAIN_LISTS_EXTRA][:2]
        if len(picked) < 2:  # fill from any other non-reserved list
            picked += [f for f in group
                       if f not in picked][:2 - len(picked)]
        selected.extend(picked)
    # non-interface facts: prio order, caps per plan
    for sub, group in sorted(singles.items()):
        group.sort(key=lambda f: (_prio(f), f["path"]))
        cap = PM_CAPS.get(sub)
        selected.extend(group[:cap] if cap else group)
    selected.sort(key=lambda f: (f["transp"], f["path"]))

    records = [_pm_rec(f, f"V4-PM-{i:04d}", revs)
               for i, f in enumerate(selected, 1)]
    records, n_dedup = dedupe(records, prompts)
    assert_train_clean(records, "pm")
    assign_splits(records, quota=120)
    write_part("pm", records)
    by_sub = Counter(_pm_subtree(f) or "?" for f in selected)
    return report("pm", {
        "generated": len(selected), "deduped": n_dedup,
        "final": len(records),
        "by_subtree": dict(by_sub),
        "distinct_paths": len({r["fact"]["path"] for r in records}),
        "splits": dict(Counter(r["split"] for r in records))})


# ---------------------------------------------------------------- IV
def _pretty(state) -> str:
    return json.dumps(state, indent=1)


def _iv_rec(rid, cls, label, state, intended, violated, expected_node,
            path, facts, revs, group) -> dict:
    return {
        "id": rid, "family": "instance_validity",
        "origin": "template_instance_v4",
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
                 "instance_file": f"instances_v4/iv/{rid}-inst.json",
                 "path": path},
        "source": {"modules": src_modules([path], facts, revs)},
        "validation": None,
        "_instance": state}


def _if_state(lst, name, ip=None, ipv6=None, sw=False) -> dict:
    e = {"name": name, "switchport-conf": {"switchport": sw}}
    if ip is not None:
        e["ip"] = ip
    if ipv6 is not None:
        e["ipv6"] = ipv6
    return {ROOT: {"interface": {lst: [e]}}}


def _addr_ip(primary=None, secondary=(), mtu=None, helper=(),
             unnumbered=None) -> dict:
    ip: dict = {}
    if primary or secondary:
        a: dict = {}
        if primary:
            a["primary"] = {"address": primary[0], "mask": primary[1]}
        if secondary:
            a["secondary"] = [{"address": x, "mask": m,
                               "secondary": [None]}
                              for x, m in secondary]
        ip["address"] = a
    if unnumbered:
        ip["unnumbered"] = unnumbered
    if mtu is not None:
        ip["mtu"] = mtu
    if helper:
        ip["helper-address"] = [{"address": h} for h in helper]
    return ip


P_ADDR = ("/native/interface/GigabitEthernet/ip/address-choice/address/"
          "address/address-choice/fixed-case/primary/address")
P_MASK = ("/native/interface/GigabitEthernet/ip/address-choice/address/"
          "address/address-choice/fixed-case/primary/mask")
P_SEC = ("/native/interface/GigabitEthernet/ip/address-choice/address/"
         "address/address-choice/fixed-case/secondary/address")
P_MTU = "/native/interface/GigabitEthernet/ip/mtu"
P_HELP = "/native/interface/GigabitEthernet/ip/helper-address/address"
P_UNNUM = ("/native/interface/GigabitEthernet/ip/address-choice/"
           "unnumbered/unnumbered")
P_V6PFX = ("/native/interface/GigabitEthernet/ipv6/address/"
           "prefix-list/prefix")
P_V6LL = ("/native/interface/GigabitEthernet/ipv6/address/"
          "link-local-address/address")

IV_LISTS = ["GigabitEthernet", "TenGigabitEthernet",
            "FortyGigabitEthernet", "FastEthernet"]
IV_SUBNETS = [(10, 10), (10, 20), (172, 16), (192, 168), (10, 30),
              (172, 17)]


def _iv_ip_cases() -> list[dict]:
    cases = []

    def add(cls, label, state, intended, violated, node, path):
        cases.append({"cls": cls, "label": label, "state": state,
                      "intended": intended, "violated": violated,
                      "node": node, "path": path})

    for i, lst in enumerate(IV_LISTS):
        for j, (a, b) in enumerate(IV_SUBNETS[:3]):
            name = f"1/0/{i * 3 + j + 1}"
            good = (f"{a}.{b}.{j + 2}.1", "255.255.255.0")
            bad_addr = ["10.0.0.300", "10.0.0", "300.1.1.1"][j]
            add("addr_pattern", f"primary address {bad_addr}",
                _if_state(lst, name, ip=_addr_ip(
                    primary=(bad_addr, "255.255.255.0"))),
                "invalid",
                f"ip/address/primary/address is inet:ipv4-address; "
                f"'{bad_addr}' is not a valid IPv4 address",
                "/ip/address/primary/address", P_ADDR)
            if j == 0:
                add("addr_pattern", f"primary address {good[0]}",
                    _if_state(lst, name, ip=_addr_ip(primary=good)),
                    "valid", None, "/ip/address/primary/address",
                    P_ADDR)
            bad_mask = ["255.255.255.300", "255.255.255",
                        "255.255.255.0.0"][j]
            add("mask_pattern", f"primary mask {bad_mask}",
                _if_state(lst, name, ip=_addr_ip(
                    primary=(good[0], bad_mask))),
                "invalid",
                f"ip/address/primary/mask is inet:ipv4-address; "
                f"'{bad_mask}' is not a valid IPv4 address",
                "/ip/address/primary/mask", P_MASK)
            add("mask_pattern", f"primary mask 255.255.255.0, "
                f"mtu 1500",
                _if_state(lst, name, ip=_addr_ip(primary=good,
                                                 mtu=1500)),
                "valid", None, "/ip/address/primary/mask", P_MASK)
            bad_sec = f"{a}.{b}.{j + 2}.300"
            add("sec_pattern", f"secondary address {bad_sec}",
                _if_state(lst, name, ip=_addr_ip(
                    primary=good,
                    secondary=[(bad_sec, "255.255.255.0")])),
                "invalid",
                f"ip/address/secondary/address is inet:ipv4-address; "
                f"'{bad_sec}' is not a valid IPv4 address",
                "/secondary", P_SEC)
            if j == 1:
                add("sec_pattern", "secondary address in range",
                    _if_state(lst, name, ip=_addr_ip(
                        primary=good,
                        secondary=[(f"{a}.{b}.{j + 2}.2",
                                    "255.255.255.0")])),
                    "valid", None, "/secondary", P_SEC)
            bad_mtu = [67, 18001, 0][j]
            add("mtu_range", f"ip mtu {bad_mtu}",
                _if_state(lst, name, ip=_addr_ip(primary=good,
                                                 mtu=bad_mtu)),
                "invalid",
                f"ip/mtu is uint16 range 68..18000; {bad_mtu} is "
                f"outside the range",
                "/ip/mtu", P_MTU)
            if j == 2:
                add("mtu_range", "ip mtu 9000",
                    _if_state(lst, name, ip=_addr_ip(primary=good,
                                                     mtu=9000)),
                    "valid", None, "/ip/mtu", P_MTU)
            bad_help = f"{a}.{b}.0.300"
            add("helper_pattern", f"helper-address {bad_help}",
                _if_state(lst, name, ip=_addr_ip(
                    primary=good, helper=[bad_help])),
                "invalid",
                f"ip/helper-address/address is inet:ipv4-address; "
                f"'{bad_help}' is not a valid IPv4 address",
                "/helper-address", P_HELP)
            if j == 0:
                add("helper_pattern", "helper-address in range",
                    _if_state(lst, name, ip=_addr_ip(
                        primary=good, helper=[f"{a}.{b}.0.5"])),
                    "valid", None, "/helper-address", P_HELP)
            add("must_switchport",
                f"routed address with switchport still enabled on "
                f"{lst} {name}",
                _if_state(lst, name, ip=_addr_ip(primary=good),
                          sw=True),
                "invalid",
                "ip/address has a must constraint: to configure an "
                "IP address, switchport must be set to false first",
                "/ip/address/primary/address", P_ADDR)
            add("must_switchport",
                f"routed address with switchport disabled on "
                f"{lst} {name}",
                _if_state(lst, name, ip=_addr_ip(
                    primary=good,
                    secondary=[(f"{a}.{b}.{j + 2}.2",
                                "255.255.255.0")])),
                "valid", None, "/ip/address/primary/address", P_ADDR)
            add("choice_address",
                f"fixed address and ip unnumbered both set on "
                f"{lst} {name}",
                _if_state(lst, name, ip=_addr_ip(
                    primary=good,
                    unnumbered="GigabitEthernet1/0/24")),
                "invalid",
                "ip/address-choice allows only one case: a fixed "
                "address and unnumbered cannot both be present",
                "unnumbered", P_UNNUM)
            add("choice_address",
                f"ip unnumbered only on {lst} {name}",
                _if_state(lst, name, ip=_addr_ip(
                    unnumbered="GigabitEthernet1/0/24")),
                "valid", None, "unnumbered", P_UNNUM)
            bad_pfx = ["fd00:20:1::/129", "fd00:zz::/64",
                       "fd00:20:1/64"][j]
            add("v6_prefix_pattern", f"ipv6 prefix {bad_pfx}",
                _if_state(lst, name, ipv6={"address": {
                    "prefix-list": [{"prefix": bad_pfx}]}}),
                "invalid",
                f"ipv6/address/prefix-list/prefix is "
                f"inet:ipv6-prefix; '{bad_pfx}' is not a valid "
                f"IPv6 prefix",
                "/prefix-list", P_V6PFX)
            if j == 1:
                add("v6_prefix_pattern", "ipv6 prefix fd00:20:1::/64",
                    _if_state(lst, name, ipv6={"address": {
                        "prefix-list": [
                            {"prefix": "fd00:20:1::/64"}]}}),
                    "valid", None, "/prefix-list", P_V6PFX)
            add("v6_prefix_pattern",
                f"ipv6 prefix fd00:30:{j + 1}::/64",
                _if_state(lst, name, ipv6={"address": {
                    "prefix-list": [
                        {"prefix": f"fd00:30:{j + 1}::/64"}]}}),
                "valid", None, "/prefix-list", P_V6PFX)
            bad_ll = ["fe80::1::2", "fe80:zz::1", "fe80::1/128"][j]
            add("v6_linklocal_pattern", f"link-local {bad_ll}",
                _if_state(lst, name, ipv6={"address": {
                    "link-local-address": [
                        {"address": bad_ll, "link-local": [None]}]}}),
                "invalid",
                f"ipv6/address/link-local-address/address is "
                f"inet:ipv6-address; '{bad_ll}' is not a valid "
                f"IPv6 address",
                "/link-local-address", P_V6LL)
            if j == 2:
                add("v6_linklocal_pattern", "link-local fe80::1",
                    _if_state(lst, name, ipv6={"address": {
                        "link-local-address": [
                            {"address": "fe80::1",
                             "link-local": [None]}]}}),
                    "valid", None, "/link-local-address", P_V6LL)
            add("v6_linklocal_pattern",
                f"link-local fe80::{j + 5}",
                _if_state(lst, name, ipv6={"address": {
                    "link-local-address": [
                        {"address": f"fe80::{j + 5}",
                         "link-local": [None]}]}}),
                "valid", None, "/link-local-address", P_V6LL)
    return cases


def gen_iv_ip(force: bool = False) -> dict:
    if not batch_guard("iv_ip", force):
        return {"skipped": True}
    facts, revs = wide_facts(), mod_revisions()
    cases = _iv_ip_cases()
    records = []
    per_cls: Counter = Counter()
    for c in cases:
        per_cls[c["cls"]] += 1
        n = per_cls[c["cls"]]
        rid = f"V4-IV-{len(records) + 1:04d}"
        records.append(_iv_rec(
            rid, c["cls"], c["label"], c["state"], c["intended"],
            c["violated"], c["node"], c["path"], facts, revs,
            f"iv4:{c['cls']}:g{n // 3}"))
    kept, vstats = validate4(records, "iv")
    kept, n_dedup = dedupe(kept, all_prompts(
        exclude=PARTS / "iv_ip.jsonl"))
    assert_train_clean(kept, "iv_ip")
    assign_splits(kept, quota=40)
    write_part("iv_ip", kept)
    return report("iv_ip", {
        "generated": len(records), **vstats, "deduped": n_dedup,
        "final": len(kept),
        "by_class": dict(Counter(r["fact"]["constraint_class"]
                                 for r in kept)),
        "verdicts": dict(Counter(r["fact"]["intended_verdict"]
                                 for r in kept))})


# ------------------------------------------------------- IV routing/ACL
EXT = "Cisco-IOS-XE-acl:extended"
STD = "Cisco-IOS-XE-acl:standard"
OSPFQ = "Cisco-IOS-XE-ospf:router-ospf"
P_RPFX = "/native/ip/route/ip-route-interface-forwarding-list/prefix"
P_RMASK = "/native/ip/route/ip-route-interface-forwarding-list/mask"
P_RFWD = ("/native/ip/route/ip-route-interface-forwarding-list/"
          "fwd-list/fwd")
P_RMET = ("/native/ip/route/ip-route-interface-forwarding-list/"
          "fwd-list/metric")
P_RTAG = ("/native/ip/route/ip-route-interface-forwarding-list/"
          "fwd-list/tag")
P_OPID = "/native/router/router-ospf/ospf/process-id/id"
P_ORID = "/native/router/router-ospf/ospf/process-id/router-id"
P_ONIP = "/native/router/router-ospf/ospf/process-id/network/ip"
P_ONWC = "/native/router/router-ospf/ospf/process-id/network/wildcard"
P_OAREA = "/native/router/router-ospf/ospf/process-id/network/area"
P_ASEQ = "/native/ip/access-list/extended/access-list-seq-rule/sequence"
P_AACT = ("/native/ip/access-list/extended/access-list-seq-rule/"
          "ace-rule/action")
P_APRO = ("/native/ip/access-list/extended/access-list-seq-rule/"
          "ace-rule/protocol")
P_APORT = ("/native/ip/access-list/extended/access-list-seq-rule/"
           "ace-rule/dst-port-choice/dst-eq-case/dst-eq")
P_AMASK = ("/native/ip/access-list/extended/access-list-seq-rule/"
           "ace-rule/source-choice/ipv4-prefix-case/mask")
P_SMASK = ("/native/ip/access-list/standard/access-list-seq-rule/"
           "deny-permit/permit/permit/std-ace/source-choice/"
           "ipv4-prefix-case/mask")


def _route_state(entries, vrf=None) -> dict:
    rl = {"ip-route-interface-forwarding-list": entries}
    if vrf:
        return {ROOT: {"ip": {"route": {"vrf": [
            {"name": vrf, **rl}]}}}}
    return {ROOT: {"ip": {"route": rl}}}


def _route_entry(prefix, mask, fwd, **fwd_extra) -> dict:
    fe = {"fwd": fwd}
    fe.update(fwd_extra)
    return {"prefix": prefix, "mask": mask, "fwd-list": [fe]}


def _ospf_state(proc) -> dict:
    return {ROOT: {"router": {OSPFQ: {"ospf": {
        "process-id": [proc]}}}}}


def _acl_state(rules, name="EDGE-IN", std=False) -> dict:
    key = STD if std else EXT
    return {ROOT: {"ip": {"access-list": {key: [
        {"name": name, "access-list-seq-rule": rules}]}}}}


def _ace(**kw) -> dict:
    return {"sequence": kw.pop("seq", "10"), "ace-rule": kw}


def _iv_route_cases() -> list[dict]:
    cases = []

    def add(cls, label, state, intended, violated, node, path):
        cases.append({"cls": cls, "label": label, "state": state,
                      "intended": intended, "violated": violated,
                      "node": node, "path": path})

    pools = [("10.1.0.0", "255.255.0.0", "10.0.0.1"),
             ("10.2.0.0", "255.255.0.0", "10.0.0.2"),
             ("172.16.0.0", "255.240.0.0", "172.16.0.1"),
             ("192.168.0.0", "255.255.0.0", "192.168.0.1"),
             ("10.3.0.0", "255.255.0.0", "10.0.0.3"),
             ("10.4.0.0", "255.255.0.0", "10.0.0.4"),
             ("172.18.0.0", "255.255.0.0", "172.18.0.1"),
             ("192.168.1.0", "255.255.0.0", "192.168.1.1")]
    for i, (pfx, mask, fwd) in enumerate(pools):
        vrf = None  # VRF route variants dropped: the vrf[name] must
        # ("create ipv4 vrf first") requires a full /native/vrf
        # definition subtree — reason code VRF_DEF_MUST, see log.
        bad = ["999.1.1.1", "10.0.0.0.0", "10.0.0",
               "10.0.0.0/16"][i % 4]
        add("route_prefix_pattern", f"route prefix {bad}",
            _route_state([_route_entry(bad, mask, fwd)], vrf),
            "invalid",
            f"route prefix is inet:ipv4-address; '{bad}' is not a "
            f"valid IPv4 address",
            "/prefix}", P_RPFX)
        badm = ["255.255.0.300", "255.255.0", "0.0.0.0.0",
                "255.255.255.300"][i % 4]
        add("route_mask_pattern", f"route mask {badm}",
            _route_state([_route_entry(pfx, badm, fwd)], vrf),
            "invalid",
            f"route mask is inet:ipv4-address; '{badm}' is not a "
            f"valid IPv4 address",
            "/mask}", P_RMASK)
        # NOTE: no invalid fwd cases exist — fwd is union
        # {enumeration {Null0}, inet:ipv4-address, string}; the free
        # string branch accepts any value (reason UNCONSTRAINED_UNION).
        if i % 2 == 0:
            add("route_fwd_pattern", "next hop Null0",
                _route_state([_route_entry(pfx, mask, "Null0")], vrf),
                "valid", None, "/fwd}", P_RFWD)
        if i % 3 == 0:
            add("route_prefix_pattern", f"route prefix {pfx}",
                _route_state([_route_entry(pfx, mask, fwd)], vrf),
                "valid", None, "/prefix}", P_RPFX)
        badmet = [0, 256][i % 2]
        add("route_metric_range", f"route metric {badmet}",
            _route_state([_route_entry(pfx, mask, fwd,
                                       metric=badmet)], vrf),
            "invalid",
            f"fwd-list/metric is uint8 range 1..255; {badmet} is "
            f"outside the range",
            "/metric}", P_RMET)
        if i == 0:
            add("route_metric_range", "route metric 10",
                _route_state([_route_entry(pfx, mask, fwd, metric=10)]),
                "valid", None, "/metric}", P_RMET)
            add("route_tag_range", "route tag 0",
                _route_state([_route_entry(pfx, mask, fwd, tag=0)]),
                "invalid",
                "fwd-list/tag is uint32 range 1..4294967295; 0 is "
                "outside the range",
                "/tag}", P_RTAG)
            add("route_tag_range", "route tag 100",
                _route_state([_route_entry(pfx, mask, fwd, tag=100)]),
                "valid", None, "/tag}", P_RTAG)
        if i == 5:
            add("route_tag_range", "route tag 4294967296",
                _route_state([_route_entry(pfx, mask, fwd,
                                           tag=4294967296)]),
                "invalid",
                "fwd-list/tag is uint32 range 1..4294967295; "
                "4294967296 is outside the range",
                "/tag}", P_RTAG)
    for i, badpid in enumerate([0, 65536]):
        add("ospf_pid_range", f"OSPF process {badpid}",
            _ospf_state({"id": badpid,
                         "network": [{"ip": "10.0.0.0",
                                      "wildcard": "0.0.0.255",
                                      "area": 0}]}),
            "invalid",
            f"ospf/process-id/id is uint16 range 1..65535; {badpid} "
            f"is outside the range",
            "/id}", P_OPID)
    add("ospf_pid_range", "OSPF process 1",
        _ospf_state({"id": 1, "router-id": "1.1.1.1",
                     "network": [{"ip": "10.0.0.0",
                                  "wildcard": "0.0.0.255",
                                  "area": 0}]}),
        "valid", None, "/id}", P_OPID)
    for goodpid in (10, 100):
        add("ospf_pid_range", f"OSPF process {goodpid}",
            _ospf_state({"id": goodpid,
                         "network": [{"ip": "10.1.0.0",
                                      "wildcard": "0.0.255.255",
                                      "area": 1}]}),
            "valid", None, "/id}", P_OPID)
    for i, badrid in enumerate(["999.1.1.1", "1.1.1", "1.1.1.1.1"]):
        add("ospf_rid_pattern", f"OSPF router-id {badrid}",
            _ospf_state({"id": 1, "router-id": badrid}),
            "invalid",
            f"ospf router-id is inet:ipv4-address; '{badrid}' is "
            f"not a valid IPv4 address",
            "/router-id}", P_ORID)
    add("ospf_rid_pattern", "OSPF router-id 10.255.0.1",
        _ospf_state({"id": 1, "router-id": "10.255.0.1"}),
        "valid", None, "/router-id}", P_ORID)
    for i, (badip, badwc) in enumerate(
            [("10.0.0.300", "0.0.0.255"), ("10.0.0.0", "0.0.0.300")]):
        proc = {"id": 10, "network": [{"ip": badip, "wildcard": badwc,
                                       "area": 0}]}
        cls = "ospf_network_pattern" if i == 0 else \
            "ospf_wildcard_pattern"
        node = "/ip}" if i == 0 else "/wildcard}"
        path = P_ONIP if i == 0 else P_ONWC
        leaf = "ip" if i == 0 else "wildcard"
        val = badip if i == 0 else badwc
        add(cls, f"OSPF network {badip} {badwc}",
            _ospf_state(proc), "invalid",
            f"ospf network/{leaf} is inet:ipv4-address; '{val}' is "
            f"not a valid IPv4 address",
            node, path)
    for i, badarea in enumerate([4294967296, "0.0.0.300"]):
        add("ospf_area_union", f"OSPF network area {badarea}",
            _ospf_state({"id": 100, "network": [
                {"ip": "10.1.0.0", "wildcard": "0.0.255.255",
                 "area": badarea}]}),
            "invalid",
            "ospf network/area is a union of uint32 range "
            "0..4294967295 and inet:ipv4-address; the value matches "
            "neither",
            "/area}", P_OAREA)
    for good_area in (0, "0.0.0.1"):
        add("ospf_area_union", f"OSPF network area {good_area}",
            _ospf_state({"id": 100, "network": [
                {"ip": "10.1.0.0", "wildcard": "0.0.255.255",
                 "area": good_area}]}),
            "valid", None, "/area}", P_OAREA)
    acl_variants = [("EDGE-IN", "10"), ("EDGE-OUT", "20"),
                    ("WEB-FILTER", "10"), ("MGMT-ACCESS", "30"),
                    ("BLOCK-LIST", "40"), ("GUEST-IN", "10"),
                    ("DMZ-IN", "50"), ("VPN-IN", "20")]
    for i, (nm, seq) in enumerate(acl_variants):
        base = {"action": "permit", "protocol": "tcp",
                "ipv4-address": "10.0.0.0", "mask": "0.0.0.255",
                "dst-any": [None], "dst-eq": 443}
        badseq = ["0", "2147483648"][i % 2]
        add("acl_seq_range", f"ACL {nm} sequence {badseq}",
            _acl_state([_ace(seq=badseq, **base)], name=nm),
            "invalid",
            f"access-list-seq-rule/sequence is uint64 range "
            f"1..2147483647; {badseq} is outside the range",
            "/sequence}", P_ASEQ)
        if i == 0:
            add("acl_seq_range", f"ACL {nm} sequence {seq}",
                _acl_state([_ace(seq=seq, **base)], name=nm),
                "valid", None, "/sequence}", P_ASEQ)
        if i == 2:
            add("acl_port_range", f"ACL {nm} dst port 443",
                _acl_state([_ace(seq=seq, **base)], name=nm),
                "valid", None, "/dst-eq}", P_APORT)
        if i == 3:
            add("acl_action_enum", f"ACL {nm} action permit",
                _acl_state([_ace(seq=seq, **base)], name=nm),
                "valid", None, "/action}", P_AACT)
        if i == 5:
            add("acl_mask_pattern", f"ACL {nm} source mask in range",
                _acl_state([_ace(seq=seq, **base)], name=nm),
                "valid", None, "/mask}", P_AMASK)
        if i == 6:
            add("acl_proto_union", f"ACL {nm} protocol tcp",
                _acl_state([_ace(seq=seq, **base)], name=nm),
                "valid", None, "/protocol}", P_APRO)
        add("acl_action_enum", f"ACL {nm} action permitx",
            _acl_state([_ace(seq=seq, **{**base,
                                         "action": "permitx"})],
                       name=nm),
            "invalid",
            "ace-rule/action is an enumeration of permit and deny; "
            "'permitx' is not a member",
            "/action}", P_AACT)
        add("acl_proto_union", f"ACL {nm} protocol tcpp",
            _acl_state([_ace(seq=seq, **{**base,
                                         "protocol": "tcpp"})],
                       name=nm),
            "invalid",
            "ace-rule/protocol is a union of protocol names and "
            "numbers 0..255; 'tcpp' matches neither",
            "/protocol}", P_APRO)
        badport = [70000, "http"][i % 2]
        add("acl_port_range", f"ACL {nm} dst port {badport}",
            _acl_state([_ace(seq=seq, **{**base,
                                         "dst-eq": badport})],
                       name=nm),
            "invalid",
            "ace-rule/dst-eq is a union of uint16 and well-known "
            f"port names; '{badport}' matches neither",
            "/dst-eq}", P_APORT)
        add("acl_mask_pattern", f"ACL {nm} source mask 0.0.0.300",
            _acl_state([_ace(seq=seq, **{**base,
                                         "mask": "0.0.0.300"})],
                       name=nm),
            "invalid",
            "ace-rule source mask is inet:ipv4-address; "
            "'0.0.0.300' is not a valid IPv4 address",
            "/mask}", P_AMASK)
        if i == 1:
            add("acl_choice", f"ACL {nm} two source cases",
                _acl_state([_ace(seq=seq, **{
                    "action": "deny", "protocol": "ip",
                    "any": [None], "host": "10.9.9.9",
                    "host-address": "10.9.9.9",
                    "dst-any": [None]})], name=nm),
                "invalid",
                "ace-rule/source-choice allows only one case: any "
                "and host cannot both be present",
                "member-not-allowed", P_AMASK)
    for i, nm in enumerate(["MGMT-ACCESS", "GUEST-IN"]):
        std_rule = {"sequence": "10", "permit": {"std-ace": {
            "ipv4-address-prefix": "10.0.0.0", "mask": "0.0.0.300"}}}
        add("acl_std_mask", f"standard ACL {nm} mask 0.0.0.300",
            _acl_state([std_rule], name=nm, std=True),
            "invalid",
            "std-ace source mask is inet:ipv4-address; "
            "'0.0.0.300' is not a valid IPv4 address",
            "/mask}", P_SMASK)
        if i == 0:
            ok_rule = {"sequence": "10", "permit": {"std-ace": {
                "ipv4-address-prefix": "10.0.0.0",
                "mask": "0.0.0.255"}}}
            add("acl_std_mask", f"standard ACL {nm} mask in range",
                _acl_state([ok_rule], name=nm, std=True),
                "valid", None, "/mask}", P_SMASK)
    return cases


def gen_iv_route(force: bool = False) -> dict:
    if not batch_guard("iv_route", force):
        return {"skipped": True}
    facts, revs = wide_facts(), mod_revisions()
    cases = _iv_route_cases()
    records = []
    per_cls: Counter = Counter()
    for c in cases:
        per_cls[c["cls"]] += 1
        n = per_cls[c["cls"]]
        rid = f"V4-IV-{1001 + len(records):04d}"
        records.append(_iv_rec(
            rid, c["cls"], c["label"], c["state"], c["intended"],
            c["violated"], c["node"], c["path"], facts, revs,
            f"iv4:{c['cls']}:g{n // 3}"))
    kept, vstats = validate4(records, "iv")
    kept, n_dedup = dedupe(kept, all_prompts(
        exclude=PARTS / "iv_route.jsonl"))
    assert_train_clean(kept, "iv_route")
    assign_splits(kept, quota=40)
    write_part("iv_route", kept)
    return report("iv_route", {
        "generated": len(records), **vstats, "deduped": n_dedup,
        "final": len(kept),
        "by_class": dict(Counter(r["fact"]["constraint_class"]
                                 for r in kept)),
        "verdicts": dict(Counter(r["fact"]["intended_verdict"]
                                 for r in kept))})


# ---------------------------------------------------------------- SR/TE
def _instance_leaf_paths(state) -> list[str]:
    """All leaf paths of a JSON instance in yangson notation
    (/Root/child/list[i]/leaf), for fact.changed/preserved_paths."""
    out = []

    def walk(node, path):
        if isinstance(node, dict):
            for k, v in node.items():
                walk(v, f"{path}/{k}")
        elif isinstance(node, list):
            if node and all(not isinstance(x, (dict, list))
                            for x in node):
                out.append(path)  # leaf-list / empty-leaf list
            for i, v in enumerate(node):
                walk(v, f"{path}[{i}]")
        else:
            out.append(path)

    root = next(iter(state))
    walk(state[root], f"/{root}")
    return out


def _edit(path, op, target_list, target_key, keys, old=None,
          new=None) -> dict:
    e = {"target": {"list": target_list, "key": target_key},
         "keys": keys, "path": path, "op": op}
    if old is not None:
        e["old"] = old
    if new is not None:
        e["new"] = new
    return e


def _leaf_map(state) -> dict:
    """instance-notation leaf path -> value, for changed/preserved
    computation."""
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


def _srte_pair(sr_id, te_id, template, variant, sentence, before,
               after, edits, edited_full, facts, revs):
    group = f"scen4:{template}:v{variant}"
    state_txt = _pretty(before)
    bmap, amap = _leaf_map(before), _leaf_map(after)
    changed = sorted(p for p in set(bmap) | set(amap)
                     if bmap.get(p) != amap.get(p))
    preserved = sorted(p for p in bmap
                       if p in amap and bmap[p] == amap[p])
    src = {"modules": src_modules([edited_full], facts, revs)}
    sr = {
        "id": sr_id, "family": "state_reconstruction",
        "origin": "template_instance_v4", "task_form": "full_state",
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
                 "before_file": f"instances_v4/srte/{sr_id}-before.json",
                 "after_file": f"instances_v4/srte/{sr_id}-after.json"},
        "source": src, "validation": None,
        "_before": before, "_after": after}
    te = {
        "id": te_id, "family": "typed_edit",
        "origin": "template_instance_v4", "task_form": "edit_spec",
        "executable_on_device": False, "scenario_group": group,
        "prompt": (f"Return the typed edit that transforms the state "
                   f"below as instructed — the edit operations only, "
                   f"not the full state. Each edit names its target "
                   f"list and key. Preserve every value the edit does "
                   f"not touch.\n\nEdit: {sentence}\n\nState:\n"
                   f"{state_txt}"),
        "completion": _pretty({"edits": edits}),
        "fact": {"edits": edits, "edited_path": edited_full,
                 "before_file": f"instances_v4/srte/{te_id}-before.json",
                 "after_file": f"instances_v4/srte/{te_id}-after.json"},
        "source": src, "validation": None,
        "_before": before, "_after": after}
    return sr, te


def _routed(name, primary=None, secondary=(), mtu=None, helper=(),
            v6=()) -> dict:
    e = {"name": name, "switchport-conf": {"switchport": False}}
    ip = _addr_ip(primary=primary, secondary=secondary, mtu=mtu,
                  helper=helper)
    if ip:
        e["ip"] = ip
    if v6:
        e["ipv6"] = {"address": {"prefix-list": [
            {"prefix": p} for p in v6]}}
    return e


def _ifaces(lst, entries) -> dict:
    return {ROOT: {"interface": {lst: entries}}}


SRTE_LISTS = [("GigabitEthernet", "1/0/3", "1/0/4"),
              ("TenGigabitEthernet", "1/0/3", "1/0/4"),
              ("FortyGigabitEthernet", "1/0/3", "1/0/4"),
              ("FastEthernet", "0/1", "0/2")]


def _srte_ip_scenarios() -> list[dict]:
    """Each scenario: template, sentence, before, after, edits,
    edited_full (schema path at the scenario's list)."""
    out = []
    for k, (lst, nm, nm2) in enumerate(SRTE_LISTS):
        a, b = IV_SUBNETS[k % len(IV_SUBNETS)]
        p1 = (f"{a}.{b}.2.1", "255.255.255.0")
        p2 = (f"{a}.{b}.9.1", "255.255.255.0")
        bystander = _routed(nm2, primary=p2)
        il = f"/native/interface/{lst}"
        ikeys = {il: {"name": nm}}
        full = lambda suffix: (  # noqa: E731
            f"/native/interface/{lst}/ip/address-choice/address/"
            f"address/address-choice/fixed-case/{suffix}")

        # after-states are built per template via deepcopy of the
        # target entry mutated directly (independent of the edits;
        # validate4's apply-check cross-verifies).
        t = _routed(nm, primary=p1)
        t2 = deepcopy(t)
        t2["ip"]["address"]["primary"]["address"] = f"{a}.{b}.2.33"
        out.append({
            "template": "set_primary_addr",
            "sentence": (f"Set the primary IPv4 address of {lst} "
                         f"{nm} from {p1[0]} to {a}.{b}.2.33. "
                         f"Change nothing else."),
            "before": _ifaces(lst, [t, bystander]),
            "after": _ifaces(lst, [t2, bystander]),
            "edits": [_edit(f"{il}/ip/address/primary/address", "set",
                            il, {"name": nm}, ikeys, old=p1[0],
                            new=f"{a}.{b}.2.33")],
            "edited": full("primary/address")})
        t = _routed(nm, primary=p1)
        t2 = deepcopy(t)
        t2["ip"]["address"]["primary"]["mask"] = "255.255.255.128"
        out.append({
            "template": "set_mask",
            "sentence": (f"Change the subnet mask of the primary "
                         f"IPv4 address of {lst} {nm} from "
                         f"255.255.255.0 to 255.255.255.128. Change "
                         f"nothing else."),
            "before": _ifaces(lst, [t, bystander]),
            "after": _ifaces(lst, [t2, bystander]),
            "edits": [_edit(f"{il}/ip/address/primary/mask", "set",
                            il, {"name": nm}, ikeys,
                            old="255.255.255.0", new="255.255.255.128")],
            "edited": full("primary/mask")})
        sec = {"address": f"{a}.{b}.2.2", "mask": "255.255.255.0",
               "secondary": [None]}
        t = _routed(nm, primary=p1)
        t2 = deepcopy(t)
        t2["ip"]["address"]["secondary"] = [sec]
        out.append({
            "template": "add_secondary",
            "sentence": (f"Add a secondary IPv4 address "
                         f"{sec['address']} 255.255.255.0 to {lst} "
                         f"{nm}. Change nothing else."),
            "before": _ifaces(lst, [t, bystander]),
            "after": _ifaces(lst, [t2, bystander]),
            "edits": [_edit(f"{il}/ip/address/secondary", "add_entry",
                            f"{il}/ip/address/secondary",
                            {"address": sec["address"]}, ikeys,
                            new=sec)],
            "edited": full("secondary/address")})
        sec2 = {"address": f"{a}.{b}.2.3", "mask": "255.255.255.0",
                "secondary": [None]}
        t = _routed(nm, primary=p1, secondary=[
            (sec["address"], "255.255.255.0"),
            (sec2["address"], "255.255.255.0")])
        t2 = deepcopy(t)
        t2["ip"]["address"]["secondary"] = [sec]
        out.append({
            "template": "remove_secondary",
            "sentence": (f"Remove the secondary IPv4 address "
                         f"{sec2['address']} from {lst} {nm}. "
                         f"Change nothing else."),
            "before": _ifaces(lst, [t, bystander]),
            "after": _ifaces(lst, [t2, bystander]),
            "edits": [_edit(f"{il}/ip/address/secondary",
                            "remove_entry",
                            f"{il}/ip/address/secondary",
                            {"address": sec2["address"]}, ikeys,
                            old=sec2)],
            "edited": full("secondary/address")})
        t = _routed(nm, primary=p1, mtu=1500)
        t2 = deepcopy(t)
        t2["ip"]["mtu"] = 9000
        out.append({
            "template": "set_mtu",
            "sentence": (f"Set the IP MTU of {lst} {nm} from 1500 "
                         f"to 9000. Change nothing else."),
            "before": _ifaces(lst, [t, bystander]),
            "after": _ifaces(lst, [t2, bystander]),
            "edits": [_edit(f"{il}/ip/mtu", "set", il, {"name": nm},
                            ikeys, old=1500, new=9000)],
            "edited": f"/native/interface/{lst}/ip/mtu"})
        h = {"address": f"{a}.{b}.0.5"}
        t = _routed(nm, primary=p1)
        t2 = deepcopy(t)
        t2["ip"]["helper-address"] = [h]
        out.append({
            "template": "add_helper",
            "sentence": (f"Add the helper address {h['address']} "
                         f"to {lst} {nm}. Change nothing else."),
            "before": _ifaces(lst, [t, bystander]),
            "after": _ifaces(lst, [t2, bystander]),
            "edits": [_edit(f"{il}/ip/helper-address", "add_entry",
                            f"{il}/ip/helper-address",
                            {"address": h["address"]}, ikeys, new=h)],
            "edited": (f"/native/interface/{lst}/ip/helper-address/"
                       f"address")})
        pfx = f"fd00:20:{k + 1}::/64"
        t = _routed(nm, primary=p1)
        t2 = deepcopy(t)
        t2["ipv6"] = {"address": {"prefix-list": [{"prefix": pfx}]}}
        out.append({
            "template": "add_v6_prefix",
            "sentence": (f"Add the IPv6 prefix {pfx} to {lst} {nm}. "
                         f"Change nothing else."),
            "before": _ifaces(lst, [t, bystander]),
            "after": _ifaces(lst, [t2, bystander]),
            "edits": [_edit(f"{il}/ipv6/address/prefix-list",
                            "add_entry",
                            f"{il}/ipv6/address/prefix-list",
                            {"prefix": pfx}, ikeys,
                            new={"prefix": pfx})],
            "edited": (f"/native/interface/{lst}/ipv6/address/"
                       f"prefix-list/prefix")})
        old_pfx, new_pfx = "fd00:20:1::/64", f"fd00:20:{k + 5}::/64"
        t = _routed(nm, primary=p1, v6=[old_pfx])
        t2 = deepcopy(t)
        t2["ipv6"]["address"]["prefix-list"] = [{"prefix": new_pfx}]
        out.append({
            "template": "set_v6_prefix",
            "sentence": (f"Change the IPv6 prefix of {lst} {nm} "
                         f"from {old_pfx} to {new_pfx}. Change "
                         f"nothing else."),
            "before": _ifaces(lst, [t, bystander]),
            "after": _ifaces(lst, [t2, bystander]),
            "edits": [_edit(f"{il}/ipv6/address/prefix-list/prefix",
                            "set",
                            f"{il}/ipv6/address/prefix-list",
                            {"prefix": old_pfx},
                            {**ikeys,
                             f"{il}/ipv6/address/prefix-list":
                                 {"prefix": old_pfx}},
                            old=old_pfx, new=new_pfx)],
            "edited": (f"/native/interface/{lst}/ipv6/address/"
                       f"prefix-list/prefix")})
    # ---- static routes (per-variant distinct subnets, stride 6)
    rl = "/native/ip/route/ip-route-interface-forwarding-list"
    for k in range(4):
        s = 10 + 6 * k
        e1 = _route_entry(f"10.{s}.0.0", "255.255.0.0", "10.0.0.1")
        new_e = _route_entry(f"10.{s + 1}.0.0", "255.255.0.0",
                             "10.0.0.2")
        out.append({
            "template": "add_route",
            "sentence": (f"Add a static route to "
                         f"{new_e['prefix']}/16 via "
                         f"{new_e['fwd-list'][0]['fwd']}. Change "
                         f"nothing else."),
            "before": _route_state([e1]),
            "after": _route_state([e1, new_e]),
            "edits": [_edit(rl, "add_entry", rl,
                            {"prefix": new_e["prefix"],
                             "mask": new_e["mask"]}, {}, new=new_e)],
            "edited": P_RPFX})
        e2 = _route_entry(f"10.{s + 2}.0.0", "255.255.0.0",
                          "10.0.0.3")
        out.append({
            "template": "remove_route",
            "sentence": (f"Remove the static route to "
                         f"10.{s + 2}.0.0/16. Change nothing else."),
            "before": _route_state([e1, e2]),
            "after": _route_state([e1]),
            "edits": [_edit(rl, "remove_entry", rl,
                            {"prefix": e2["prefix"],
                             "mask": e2["mask"]},
                            {rl: {"prefix": e2["prefix"],
                                  "mask": e2["mask"]}}, old=e2)],
            "edited": P_RPFX})
        em = _route_entry(f"10.{s + 3}.0.0", "255.255.0.0",
                          "10.0.0.4", metric=5)
        em2 = deepcopy(em)
        em2["fwd-list"][0]["metric"] = 10
        mkeys = {rl: {"prefix": em["prefix"], "mask": em["mask"]},
                 f"{rl}/fwd-list": {"fwd": "10.0.0.4"}}
        out.append({
            "template": "set_metric",
            "sentence": (f"Set the metric of the route to "
                         f"10.{s + 3}.0.0/16 (next hop 10.0.0.4) "
                         f"from 5 to 10. Change nothing else."),
            "before": _route_state([e1, em]),
            "after": _route_state([e1, em2]),
            "edits": [_edit(f"{rl}/fwd-list/metric", "set",
                            f"{rl}/fwd-list", {"fwd": "10.0.0.4"},
                            mkeys, old=5, new=10)],
            "edited": P_RMET})
        en = _route_entry(f"10.{s + 4}.0.0", "255.255.0.0",
                          "10.0.0.5")
        en2 = deepcopy(en)
        en2["fwd-list"][0]["fwd"] = "10.0.0.9"
        nkeys = {rl: {"prefix": en["prefix"], "mask": en["mask"]},
                 f"{rl}/fwd-list": {"fwd": "10.0.0.5"}}
        out.append({
            "template": "set_next_hop",
            "sentence": (f"Change the next hop of the route to "
                         f"10.{s + 4}.0.0/16 from 10.0.0.5 to "
                         f"10.0.0.9. Change nothing else."),
            "before": _route_state([e1, en]),
            "after": _route_state([e1, en2]),
            "edits": [_edit(f"{rl}/fwd-list/fwd", "set",
                            f"{rl}/fwd-list", {"fwd": "10.0.0.5"},
                            nkeys, old="10.0.0.5", new="10.0.0.9")],
            "edited": P_RFWD})
        et = _route_entry(f"10.{s + 5}.0.0", "255.255.0.0",
                          "10.0.0.6", tag=50)
        et2 = deepcopy(et)
        et2["fwd-list"][0]["tag"] = 100
        tkeys = {rl: {"prefix": et["prefix"], "mask": et["mask"]},
                 f"{rl}/fwd-list": {"fwd": "10.0.0.6"}}
        out.append({
            "template": "set_tag",
            "sentence": (f"Set the tag of the route to "
                         f"10.{s + 5}.0.0/16 (next hop 10.0.0.6) "
                         f"from 50 to 100. Change nothing else."),
            "before": _route_state([e1, et]),
            "after": _route_state([e1, et2]),
            "edits": [_edit(f"{rl}/fwd-list/tag", "set",
                            f"{rl}/fwd-list", {"fwd": "10.0.0.6"},
                            tkeys, old=50, new=100)],
            "edited": P_RTAG})
    return out


def _gen_srte(name: str, scenarios: list[dict], id_base: int,
              facts, revs) -> dict:
    records = []
    for i, sc in enumerate(scenarios):
        variant = i
        sr, te = _srte_pair(
            f"V4-SR-{id_base + i:04d}", f"V4-TE-{id_base + i:04d}",
            sc["template"], variant, sc["sentence"], sc["before"],
            sc["after"], sc["edits"], sc["edited"], facts, revs)
        records += [sr, te]
    kept, vstats = validate4(records, "srte", applier=apply_edit)
    kept, n_dedup = dedupe(kept, all_prompts(
        exclude=PARTS / f"{name}.jsonl"))
    assert_train_clean(kept, name)
    assign_splits(kept, quota=28)
    write_part(name, kept)
    return report(name, {
        "generated": len(records), **vstats, "deduped": n_dedup,
        "final": len(kept),
        "by_family": dict(Counter(r["family"] for r in kept)),
        "by_template": dict(Counter(
            r["scenario_group"].split(":")[1] for r in kept
            if r["family"] == "state_reconstruction"))})


def gen_srte_ip(force: bool = False) -> dict:
    if not batch_guard("srte_ip", force):
        return {"skipped": True}
    facts, revs = wide_facts(), mod_revisions()
    return _gen_srte("srte_ip", _srte_ip_scenarios(), 1, facts, revs)


# ------------------------------------------------- SR/TE OSPF + ACL
P_OAREACOST = ("/native/router/router-ospf/ospf/process-id/area/"
               "default-cost")
P_AACT_FULL = P_AACT
P_ANAME = "/native/ip/access-list/extended/name"
P_SSEQ = ("/native/ip/access-list/standard/access-list-seq-rule/"
          "sequence")


def _srte_acl_ospf_scenarios() -> list[dict]:
    out = []
    pids = [1, 10, 100, 110]
    for k, pid in enumerate(pids):
        pl = "/native/router/router-ospf/ospf/process-id"
        pkeys = {pl: {"id": pid}}
        n1 = {"ip": "10.0.0.0", "wildcard": "0.0.0.255", "area": 0}
        n2 = {"ip": f"10.{20 + k}.0.0", "wildcard": "0.0.255.255",
              "area": 1}
        base = {"id": pid, "router-id": "1.1.1.1", "network": [n1]}
        b2 = deepcopy(base)
        b2["network"] = [n1, n2]
        out.append({
            "template": "ospf_add_network",
            "sentence": (f"Add the OSPF network statement "
                         f"{n2['ip']} {n2['wildcard']} area "
                         f"{n2['area']} to process {pid}. Change "
                         f"nothing else."),
            "before": _ospf_state(base), "after": _ospf_state(b2),
            "edits": [_edit(f"{pl}/network", "add_entry",
                            f"{pl}/network",
                            {"ip": n2["ip"],
                             "wildcard": n2["wildcard"]}, pkeys,
                            new=n2)],
            "edited": P_ONIP})
        b2 = deepcopy(base)
        b2["network"] = [dict(n1, area=2)]
        out.append({
            "template": "ospf_set_area",
            "sentence": (f"Move the OSPF network statement "
                         f"10.0.0.0 0.0.0.255 of process {pid} from "
                         f"area 0 to area 2. Change nothing else."),
            "before": _ospf_state(base), "after": _ospf_state(b2),
            "edits": [_edit(f"{pl}/network/area", "set",
                            f"{pl}/network",
                            {"ip": "10.0.0.0",
                             "wildcard": "0.0.0.255"},
                            {**pkeys, f"{pl}/network":
                                {"ip": "10.0.0.0",
                                 "wildcard": "0.0.0.255"}},
                            old=0, new=2)],
            "edited": P_OAREA})
        b2 = deepcopy(base)
        b2["router-id"] = f"10.255.0.{k + 1}"
        out.append({
            "template": "ospf_set_rid",
            "sentence": (f"Set the OSPF router-id of process {pid} "
                         f"from 1.1.1.1 to 10.255.0.{k + 1}. Change "
                         f"nothing else."),
            "before": _ospf_state(base), "after": _ospf_state(b2),
            "edits": [_edit(f"{pl}/router-id", "set", pl,
                            {"id": pid}, pkeys, old="1.1.1.1",
                            new=f"10.255.0.{k + 1}")],
            "edited": P_ORID})
        b2 = deepcopy(base)
        b2["network"] = [n1]
        bfull = deepcopy(base)
        bfull["network"] = [n1, n2]
        out.append({
            "template": "ospf_remove_network",
            "sentence": (f"Remove the OSPF network statement "
                         f"{n2['ip']} {n2['wildcard']} from process "
                         f"{pid}. Change nothing else."),
            "before": _ospf_state(bfull), "after": _ospf_state(b2),
            "edits": [_edit(f"{pl}/network", "remove_entry",
                            f"{pl}/network",
                            {"ip": n2["ip"],
                             "wildcard": n2["wildcard"]}, pkeys,
                            old=n2)],
            "edited": P_ONIP})
        a1 = {"area-id": 1, "default-cost": 10}
        a2 = {"area-id": 2, "default-cost": 20}
        base2 = {"id": pid, "area": [a1]}
        b2 = deepcopy(base2)
        b2["area"] = [a1, a2]
        out.append({
            "template": "ospf_add_area",
            "sentence": (f"Add area 2 with default cost 20 to "
                         f"OSPF process {pid}. Change nothing "
                         f"else."),
            "before": _ospf_state(base2), "after": _ospf_state(b2),
            "edits": [_edit(f"{pl}/area", "add_entry", f"{pl}/area",
                            {"area-id": 2}, pkeys, new=a2)],
            "edited": ("/native/router/router-ospf/ospf/process-id/"
                       "area/area-id")})
        b2 = deepcopy(base2)
        b2["area"] = [dict(a1, **{"default-cost": 25})]
        out.append({
            "template": "ospf_set_area_cost",
            "sentence": (f"Set the default cost of OSPF area 1 in "
                         f"process {pid} from 10 to 25. Change "
                         f"nothing else."),
            "before": _ospf_state(base2), "after": _ospf_state(b2),
            "edits": [_edit(f"{pl}/area/default-cost", "set",
                            f"{pl}/area", {"area-id": 1},
                            {**pkeys, f"{pl}/area": {"area-id": 1}},
                            old=10, new=25)],
            "edited": P_OAREACOST})
    names = ["EDGE-IN", "EDGE-OUT", "WEB-FILTER", "MGMT-ACCESS"]
    for k, nm in enumerate(names):
        xl = "/native/ip/access-list/extended"
        sl = f"{xl}/access-list-seq-rule"
        xkeys = {xl: {"name": nm}}
        r1 = _ace(seq="10", action="permit", protocol="tcp",
                  **{"ipv4-address": "10.0.0.0", "mask": "0.0.0.255",
                     "dst-any": [None], "dst-eq": 443})
        r2 = _ace(seq="20", action="deny", protocol="udp",
                  any=[None], **{"dst-any": [None], "log": [None]})
        r3 = _ace(seq="30", action="permit", protocol="udp",
                  any=[None], **{"dst-any": [None], "dst-eq": 53})
        st = lambda rules: _acl_state(rules, name=nm)  # noqa: E731
        out.append({
            "template": "acl_add_rule",
            "sentence": (f"Add rule 30 to access list {nm}: permit "
                         f"udp from any to any, destination port "
                         f"53. Change nothing else."),
            "before": st([r1, r2]), "after": st([r1, r2, r3]),
            "edits": [_edit(sl, "add_entry", sl, {"sequence": "30"},
                            xkeys, new=r3)],
            "edited": P_ASEQ})
        r1d = deepcopy(r1)
        r1d["ace-rule"]["action"] = "deny"
        out.append({
            "template": "acl_set_action",
            "sentence": (f"Change rule 10 of access list {nm} "
                         f"from permit to deny. Change nothing "
                         f"else."),
            "before": st([r1, r2]), "after": st([r1d, r2]),
            "edits": [_edit(f"{sl}/ace-rule/action", "set", sl,
                            {"sequence": "10"},
                            {**xkeys, sl: {"sequence": "10"}},
                            old="permit", new="deny")],
            "edited": P_AACT_FULL})
        r1p = deepcopy(r1)
        r1p["ace-rule"]["dst-eq"] = 8443
        out.append({
            "template": "acl_set_port",
            "sentence": (f"Change the destination port of rule "
                         f"10 of access list {nm} from 443 to "
                         f"8443. Change nothing else."),
            "before": st([r1, r2]), "after": st([r1p, r2]),
            "edits": [_edit(f"{sl}/ace-rule/dst-eq", "set", sl,
                            {"sequence": "10"},
                            {**xkeys, sl: {"sequence": "10"}},
                            old=443, new=8443)],
            "edited": P_APORT})
        out.append({
            "template": "acl_remove_rule",
            "sentence": (f"Remove rule 20 from access list {nm}. "
                         f"Change nothing else."),
            "before": st([r1, r2]), "after": st([r1]),
            "edits": [_edit(sl, "remove_entry", sl,
                            {"sequence": "20"},
                            {**xkeys, sl: {"sequence": "20"}},
                            old=r2)],
            "edited": P_ASEQ})
        r0 = {"sequence": "5", "remark": "managed by change control"}
        out.append({
            "template": "acl_add_remark",
            "sentence": (f"Add a remark rule at sequence 5 of "
                         f"access list {nm}: 'managed by change "
                         f"control'. Change nothing else."),
            "before": st([r1, r2]), "after": st([r1, r2, r0]),
            "edits": [_edit(sl, "add_entry", sl, {"sequence": "5"},
                            xkeys, new=r0)],
            "edited": P_ASEQ})
        srule = {"sequence": "20", "deny": {"std-ace": {
            "host": "10.9.9.9", "host-address": "10.9.9.9"}}}
        sbase = [{"sequence": "10", "permit": {"std-ace": {
            "ipv4-address-prefix": "10.0.0.0",
            "mask": "0.0.0.255"}}}]
        stdl = "/native/ip/access-list/standard"
        ssl = f"{stdl}/access-list-seq-rule"
        out.append({
            "template": "acl_std_add_rule",
            "sentence": (f"Add rule 20 to standard access list "
                         f"{nm}: deny host 10.9.9.9. Change "
                         f"nothing else."),
            "before": _acl_state(sbase, name=nm, std=True),
            "after": _acl_state(sbase + [srule], name=nm, std=True),
            "edits": [_edit(ssl, "add_entry", ssl,
                            {"sequence": "20"},
                            {stdl: {"name": nm}}, new=srule)],
            "edited": P_SSEQ})
    return out


def gen_srte_acl_ospf(force: bool = False) -> dict:
    if not batch_guard("srte_acl_ospf", force):
        return {"skipped": True}
    facts, revs = wide_facts(), mod_revisions()
    return _gen_srte("srte_acl_ospf", _srte_acl_ospf_scenarios(),
                     1001, facts, revs)


BATCHES = {"pm": gen_pm, "iv_ip": gen_iv_ip, "iv_route": gen_iv_route,
           "srte_ip": gen_srte_ip, "srte_acl_ospf": gen_srte_acl_ospf}


def main() -> int:
    args = sys.argv[1:]
    force = "--force" in args
    names = [a for a in args if not a.startswith("--")]
    if not names or names == ["all"]:
        names = list(BATCHES)
    for name in names:
        BATCHES[name](force=force)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
