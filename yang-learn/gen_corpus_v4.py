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
        fam = if_family(r.get("fact", {}).get("path", "") or "")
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
                r["validation"] = {
                    "tool": "yangson", "verdict": v["verdict"],
                    "verdict_kind": ("accepted" if intended == "valid"
                                     else "rejected"),
                    "detail": v.get("detail")}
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
                key = keys[edit["path"]]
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


BATCHES = {"pm": gen_pm}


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
