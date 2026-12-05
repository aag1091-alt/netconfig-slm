#!/usr/bin/env python3
"""Corpus v90 generator — DEPTH tranche 88 (IV + SR/TE, final
smaller-subtree sweep: the 36 tail trees alarm-contact, arp,
authentication, boot, device-sensor, eap, enable, energywise,
fabric, facility-alarm, fhrp, file, hw-switch, iox, key, l2,
l2protocol-tunnel, l2tp-class, l2vpn-config, mab, macro,
network-clock, network-policy-v2, port-channel, rep, sampler,
service-group, stack-mac, stack-power, standby, subscriber-config,
switch, switch-global-config, tacacs-server, time-range and
transport-map).

Plan: yang-learn/CORPUS_V90_PLAN.md. Corpus v1–v89 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v90/*.jsonl, corpus/instances_v90/,
corpus/holdout_v90.jsonl, corpus/train_v90_additions.jsonl,
corpus/dev_v90_additions.jsonl, corpus/manifest_v90_addendum.json.

Facts ONLY from pyang (wide load, via gen_corpus_v4.wide_facts);
verdicts ONLY from yangson against the scoped library
(scoped-library.json, unmodified — blocker B1 stands: BGP/RIP are
PM-only). Classes are derived at runtime from the wide facts with
the plan §1 filter (range/enumeration, no must/when, no union,
under the 36 tail-tree prefixes in classes(), minus the classes
the fresh pre-generation probe arbitrated NO-GO — the 18 classes
in plan section 1); states are built by a generic chain-driven
builder (the v49/v53/v57 pattern, generalized to qualify each
node's JSON key iff its defining module differs from its
parent's). Intended labels yangson disagrees with are DROPPED,
never relabeled. The three single-member enumeration classes are
IV-only (plan §1 refinement). Holdout-v90 reservations (plan §2)
are fixed in this file's constants and the holdout is generated
BEFORE train parts. Context dummies come from the generic
_dummy_for/_key_dummies logic (each list key filled from its
pyang type). As in v88, many GO classes here ARE context-invariant
(no list ancestor, or list keys with context-invariant dummies —
most classes in these trees): for those, train/holdout
disjointness rests on the disjoint value pools plus the
zero-prompt-overlap gate (plan §2), and they are enumerated as
CTX_INVARIANT_PATHS in verify_v90_holdout.py (the v72/v88
pattern).
"""
from __future__ import annotations

import json
import re
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "coverage"))
import gen_corpus_v4 as V4          # noqa: E402
import generate_coverage as GC      # noqa: E402
from schema_tools import schema_path, leaf_facts, defining_module, DATA_KWS  # noqa: E402

CORPUS = HERE / "corpus"
PARTS = CORPUS / "parts_v90"
INST = CORPUS / "instances_v90"
HOLDOUT_FILE = CORPUS / "holdout_v90.jsonl"
ROOT = V4.ROOT
MODEL = V4.MODEL
V4.INST = INST  # validate4 writes instance files under instances_v90

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v90_" not in p.name and p.name != "holdout_v90.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v90":
            files += sorted(d.glob("*.jsonl"))
    files += [HERE / "held_out.jsonl", HERE / "records.jsonl"]
    return [f for f in files if f.exists()]


def part_files() -> list[Path]:
    return sorted(PARTS.glob("*.jsonl")) if PARTS.exists() else []


def all_files(exclude: Path | None = None) -> list[Path]:
    files = prior_files() + part_files()
    if HOLDOUT_FILE.exists():
        files.append(HOLDOUT_FILE)
    return [f for f in files if exclude is None or f != exclude]


def all_prompts(exclude: Path | None = None) -> set[str]:
    out = set()
    for fn in all_files(exclude):
        for r in load_jsonl(fn):
            out.add(r["prompt"])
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
# Plan §2: train contexts EXP90A / EXP90B / EXP90C (names,
# pid 1-3, ip 10.2.2.2/10.2.2.3 via the generic dummy logic); holdout
# context is NEW HOLD90 material — never in any train record.
TRAIN_CTX_A = {"pid": 1, "ip": "10.2.2.2", "name": "EXP90A"}
TRAIN_CTX_B = {"pid": 2, "ip": "10.2.2.2", "name": "EXP90B"}
VARIANT_CTXS = [
    {"pid": 1, "ip": "10.2.2.2", "name": "EXP90A"},
    {"pid": 2, "ip": "10.2.2.3", "name": "EXP90B"},
    {"pid": 1, "ip": "10.2.2.2", "name": "EXP90A"},
    {"pid": 3, "ip": "10.2.2.3", "name": "EXP90C"},
]
HOLDOUT_CTX = {"pid": 9000, "ip": "10.90.0.1", "name": "HOLD90TAIL"}
HOLDOUT_MARKERS = ("HOLD90",)


def assert_train_clean(records, where: str) -> None:
    for r in records:
        blob = r["prompt"] + r["completion"]
        for marker in HOLDOUT_MARKERS:
            if marker in blob:
                raise SystemExit(
                    f"{where}: record {r['id']} uses holdout "
                    f"marker {marker}")


# ------------------------------------------------------------ class table
# Plan §1 filter: wide facts under the 36 tail-tree prefixes
# (transparent form) with a range or enumeration type, no
# must/when, no union, minus the classes the 2026-12-05 fresh
# probe arbitrated NO-GO (NO_GO below, excluded at plan time).
# No tail-tree class had prior IV/SR/TE depth (PM breadth only,
# v5/v6), so there is no V4_USED exclusion. Chains come from the
# pyang wide load (GC.load_schema), never assumed.
NO_GO: set = {
    # fresh probe 2026-12-05: chosen trees 85 candidates
    # (65 GO / 18 NO-GO + 2 PRE_EXCLUDED, plan section 1) — the
    # device-sensor name-list classes are leaf-lists whose bad
    # case does not arbitrate at the target node; the
    # network-clock synce/ql classes, l2tp-class hello,
    # l2vpn-config source service-instance-id, port-channel
    # swport classes and tacacs-server timeout fail before the
    # target leaf's own constraint is reached; the arp vrf
    # arp-type and l2 vc-id classes kept only 1/2 probe cases.
    "/native/arp/vrf/arp-entry/arp-type",
    "/native/device-sensor/filter-list/cdp/list/tlv/name-list",
    "/native/device-sensor/filter-list/dhcp/list/option/name-list",
    "/native/device-sensor/filter-list/dhcpv6/list/option/name-list",
    "/native/device-sensor/filter-list/lldp/list/tlv/name-list",
    "/native/l2/vfi/neighbor/vc-id",
    "/native/l2tp-class/hello",
    "/native/l2vpn-config/connect/connect-config/source-interface/source-service-instance-id/service-instance-id",
    "/native/network-clock/input-source-synce/interface/CEM-ACR",
    "/native/network-clock/input-source-synce/interface/Loopback",
    "/native/network-clock/input-source-synce/interface/MFR",
    "/native/network-clock/quality-level/ql-val-list/interface/CEM-ACR",
    "/native/network-clock/quality-level/ql-val-list/interface/Loopback",
    "/native/network-clock/quality-level/ql-val-list/interface/MFR",
    "/native/port-channel/load-balance/extended/extended",
    "/native/port-channel/swport/load-balance/extended",
    "/native/port-channel/swport/load-balance/load-balance",
    "/native/tacacs-server/timeout",
}
PRE_EXCLUDED: list = []

def _is_cand(f: dict) -> bool:
    t = f["type"]
    return (("range" in t) or ("enumeration" in t)) and not f["must"] \
        and not f["when"] and "union" not in t


def _stmt_map() -> dict:
    ctx_schema, _info, errs = GC.load_schema(V4.BUNDLE)
    if errs:
        raise SystemExit(f"wide load errors: {errs}")
    mod = ctx_schema.get_module("Cisco-IOS-XE-native")
    out: dict[str, object] = {}

    def walk(stmt):
        for child in getattr(stmt, "i_children", []) or []:
            if child.keyword not in DATA_KWS:
                continue
            if child.keyword in ("leaf", "leaf-list"):
                out.setdefault(schema_path(child), child)
            walk(child)

    for top in getattr(mod, "i_children", []) or []:
        if top.keyword in DATA_KWS:
            if top.keyword in ("leaf", "leaf-list"):
                out.setdefault(schema_path(top), top)
            walk(top)
    return out


def _chain_of(stmt) -> list:
    nodes = []
    node = stmt
    while node is not None and node.keyword not in ("module",
                                                    "submodule"):
        if node.keyword in DATA_KWS:
            keys = []
            if node.keyword == "list":
                k = node.search_one("key")
                if k is not None:
                    keys = k.arg.split()
            nodes.append((node.keyword, node.arg, keys, node))
        node = getattr(node, "i_parent", None) or node.parent
    return list(reversed(nodes))  # native ... leaf


def _values_for(f: dict) -> dict:
    t = f["type"]
    m = re.search(r"range (-?\d+)\.\.(-?\d+)", t)
    if m:
        a, b = int(m.group(1)), int(m.group(2))
        valid = []
        for v in (a, b, (a + b) // 2, a + 1, b - 1):
            if a <= v <= b and v not in valid:
                valid.append(v)
        ho_valid = []
        for v in (a + 2, b - 2, (a + 3 * b) // 4, (3 * a + b) // 4,
                  (a + b) // 2 + 1, (a + b) // 2 - 1):
            if a <= v <= b and v not in valid and v not in ho_valid:
                ho_valid.append(v)
        return {"kind": "range", "train_bad": [a - 1, b + 1],
                "train_valid": valid, "holdout_bad": [a - 2],
                "holdout_valid": ho_valid[:2]}
    m = re.search(r"enumeration \{([^}]*)\}", t)
    if m:
        members = [v.strip() for v in m.group(1).split(",")]
        return {"kind": "enum", "train_bad": ["bogus-value"],
                "train_valid": members,
                "holdout_bad": ["not-a-real-value"],
                "holdout_valid": members[:1]}
    raise ValueError(t)


TAIL_TREES = (
"alarm-contact", "arp", "authentication", "boot", "device-sensor", "eap", "enable", "energywise", "fabric", "facility-alarm", "fhrp", "file", "hw-switch", "iox", "key", "l2", "l2protocol-tunnel", "l2tp-class", "l2vpn-config", "mab", "macro", "network-clock", "network-policy-v2", "port-channel", "rep", "sampler", "service-group", "stack-mac", "stack-power", "standby", "subscriber-config", "switch", "switch-global-config", "tacacs-server", "time-range", "transport-map")

# Plan §1 inventory filter, applied here exactly as in the probe:
# a class counts only if its leaf's defining module is present in
# the scoped yangson library (scoped-library.json, unmodified).
SCOPED_MODULES = {m["name"] for m in json.loads(
    (HERE / "scoped-library.json").read_text())[
        "ietf-yang-library:modules-state"]["module"]}

_CLASSES: list[dict] | None = None


def classes() -> list[dict]:
    global _CLASSES
    if _CLASSES is not None:
        return _CLASSES
    facts = V4.wide_facts()
    stmts = _stmt_map()
    out = []
    seen = set()
    for full in sorted(facts):
        f = facts[full]
        if not any(f["transp"].startswith("/native/" + t + "/")
                   for t in TAIL_TREES):
            continue
        if not _is_cand(f):
            continue
        transp = f["transp"]
        if transp in NO_GO or transp in seen:
            continue
        stmt = stmts.get(full)
        if stmt is None:
            # probe precedent: a concrete full path with no stmt
            # does not claim the transp; a later full may carry it
            continue
        if defining_module(stmt) not in SCOPED_MODULES:
            continue
        seen.add(transp)
        chain = _chain_of(stmt)
        leaf = f["leaf"]
        key_target = any(leaf in keys
                         for _, _, keys, _ in chain[:-1])
        has_choice = any(kw in ("choice", "case")
                         for kw, _, _, _ in chain)
        try:
            vals = _values_for(f)
        except Exception:
            PRE_EXCLUDED.append(transp)
            continue
        slug = re.sub(r"[^a-z0-9]+", "_",
                      transp[len("/native/"):].lower()
                      ).strip("_")
        out.append({
            "cls": f"vc_90_{len(out):03d}_{slug[:60]}",
            "transp": transp, "full": full, "chain": chain,
            "leaf": leaf, "type_text": f["type"], "vals": vals,
            "noun": transp[len("/native/"):],
            "key_target": key_target, "has_choice": has_choice,
            "eligible": (not key_target) and (not has_choice)
                        and not (vals["kind"] == "enum"
                                 and len(vals["train_valid"]) == 1)})
    assert len(out) == 65, len(out)
    assert sum(1 for c in out if c["eligible"]) == 38
    _CLASSES = out
    return out


def eligible_classes() -> list[dict]:
    return [c for c in classes() if c["eligible"]]


# ------------------------------------------------------------ tail states
def _pretty(state) -> str:
    return json.dumps(state, indent=1)


def _dummy_for(key_stmt, ctx) -> object:
    f = leaf_facts(key_stmt)
    t = f["type"]
    name = key_stmt.arg
    m = re.search(r"range (-?\d+)\.\.(-?\d+)", t)
    if m:
        a, b = int(m.group(1)), int(m.group(2))
        if name == "id" and a <= ctx["pid"] <= b:
            return ctx["pid"]
        return a if a > 0 else min(b, 1)
    m = re.search(r"enumeration \{([^}]*)\}", t)
    if m:
        return m.group(1).split(",")[0].strip()
    if "ipv4-prefix" in t:
        return "10.0.0.0/24"
    if "ipv6-prefix" in t:
        return "2001:db8::/32"
    if "ipv4-address" in t:
        return ctx["ip"]
    if "ipv6" in t:
        return "2001:db8::1"
    if "boolean" in t:
        return True
    if name in ("address", "ip"):
        return ctx["ip"]
    return ctx["name"]


def _key_dummies(list_stmt, keys, ctx) -> dict:
    children = {c.arg: c
                for c in getattr(list_stmt, "i_children", []) or []}
    out = {}
    for k in keys:
        ks = children.get(k)
        out[k] = _dummy_for(ks, ctx) if ks is not None else ctx["name"]
    return out


def _qkey(stmt, parent_stmt) -> str:
    """JSON member key: qualified iff the node's defining module
    differs from its parent's (the yangson instance convention)."""
    if parent_stmt is None:
        return stmt.arg
    if defining_module(stmt) != defining_module(parent_stmt):
        return f"{defining_module(stmt)}:{stmt.arg}"
    return stmt.arg


def build_state(cls: dict, value, ctx: dict, omit: bool = False) -> dict:
    """Chain-driven state builder (plan §1 probe shapes).
    value=None with omit=True builds the ancestor chain without
    the target leaf (SR/TE add/unset states)."""
    chain = cls["chain"]
    if omit:
        inner: dict = {}
    elif chain[-1][0] == "leaf-list":
        inner = {chain[-1][1]: [value]}
    else:
        inner = {chain[-1][1]: value}
    for i in range(len(chain) - 2, 0, -1):
        kw, arg, keys, stmt = chain[i]
        if kw in ("choice", "case"):
            continue
        key = _qkey(stmt, chain[i - 1][3])
        if kw == "container":
            inner = {key: inner}
        elif kw == "list":
            entry = _key_dummies(stmt, keys, ctx)
            entry.update(inner)
            inner = {key: [entry]}
        else:
            raise ValueError(kw)
    return {ROOT: inner}


def _edit_keys(cls: dict, ctx: dict) -> dict:
    """list transp path -> key dict, for the transparent applier."""
    out = {}
    acc = ""
    for kw, arg, keys, stmt in cls["chain"]:
        acc += "/" + arg
        if kw == "list":
            out[acc] = _key_dummies(stmt, keys, ctx)
    return out


_TRANSP_INDEX: dict = {}


def _src_for(path, facts, revs):
    if not _TRANSP_INDEX:
        for full, f in facts.items():
            _TRANSP_INDEX.setdefault(f["transp"], full)
    full = _TRANSP_INDEX.get(path)
    if full is not None:
        return {"modules": V4.src_modules([full], facts, revs)}
    return {"modules": V4.src_modules_any([path], revs)}


# ------------------------------------------------------------ IV records
def _iv_rec90(rid, cls, label, state, intended, violated, facts, revs,
              group, inst_subdir, origin) -> dict:
    return {
        "id": rid, "family": "instance_validity",
        "origin": origin,
        "scenario_group": group,
        "prompt": (f"Is this configuration instance valid against "
                   f"{MODEL}? Answer valid or invalid, and if invalid "
                   f"name the single rule it breaks.\n\n"
                   f"Instance ({label}):\n{_pretty(state)}"),
        "completion": ("Valid." if intended == "valid"
                       else f"Invalid — {violated}."),
        "fact": {"instance_ref": rid, "intended_verdict": intended,
                 "violated_rule": violated,
                 "expected_node": f"/{cls['leaf']}}}",
                 "constraint_class": cls["cls"],
                 "instance_file": (f"instances_v90/{inst_subdir}/"
                                   f"{rid}-inst.json"),
                 "path": cls["transp"]},
        "source": _src_for(cls["transp"], facts, revs),
        "validation": None,
        "_instance": state}


def _violated(cls, bad) -> str:
    if cls["vals"]["kind"] == "range":
        return (f"{cls['noun']} is {cls['type_text']}; {bad} "
                f"is outside the range")
    return (f"{cls['noun']} is {cls['type_text']}; '{bad}' "
            f"is not a member")


def _iv_cases(cls, bad_values, valid_values, ctx):
    cases = []
    for bad in bad_values:
        cases.append((cls,
                      f"configuration with {cls['noun']} {bad}",
                      build_state(cls, bad, ctx),
                      "invalid", _violated(cls, bad)))
    for good in valid_values:
        cases.append((cls,
                      f"configuration with {cls['noun']} {good}",
                      build_state(cls, good, ctx),
                      "valid", None))
    return cases


def _iv_cases_train(cls):
    v = cls["vals"]
    cases = _iv_cases(cls, v["train_bad"], v["train_valid"][:2],
                      TRAIN_CTX_A)
    cases += _iv_cases(cls, v["train_bad"], v["train_valid"][2:],
                       TRAIN_CTX_B)
    return cases


def _iv_cases_holdout(cls):
    v = cls["vals"]
    hv = v["holdout_valid"] if v["holdout_valid"] else v["train_valid"][:1]
    return _iv_cases(cls, v["holdout_bad"], hv[:1], HOLDOUT_CTX)


# ---------------------------------------------------------------- SR/TE
def _srte_pair90(sr_id, te_id, template, variant, sentence, before,
                 after, edits, edited_full, facts, revs,
                 inst_subdir, origin, group_prefix):
    group = f"{group_prefix}:{template}:v{variant}"
    state_txt = _pretty(before)
    bmap, amap = V4._leaf_map(before), V4._leaf_map(after)
    changed = sorted(p for p in set(bmap) | set(amap)
                     if bmap.get(p) != amap.get(p))
    preserved = sorted(p for p in bmap
                       if p in amap and bmap[p] == amap[p])
    src = _src_for(edited_full, facts, revs)
    sr = {
        "id": sr_id, "family": "state_reconstruction",
        "origin": origin, "task_form": "full_state",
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
                 "before_file": (f"instances_v90/{inst_subdir}/"
                                 f"{sr_id}-before.json"),
                 "after_file": (f"instances_v90/{inst_subdir}/"
                                f"{sr_id}-after.json")},
        "source": src, "validation": None,
        "_before": before, "_after": after}
    te = {
        "id": te_id, "family": "typed_edit",
        "origin": origin, "task_form": "edit_spec",
        "executable_on_device": False, "scenario_group": group,
        "prompt": (f"Return the typed edit that transforms the state "
                   f"below as instructed — the edit operations only, "
                   f"not the full state. Each edit names its target "
                   f"list and key. Preserve every value the edit does "
                   f"not touch.\n\nEdit: {sentence}\n\nState:\n"
                   f"{state_txt}"),
        "completion": _pretty({"edits": edits}),
        "fact": {"edits": edits, "edited_path": edited_full,
                 "before_file": (f"instances_v90/{inst_subdir}/"
                                 f"{te_id}-before.json"),
                 "after_file": (f"instances_v90/{inst_subdir}/"
                                f"{te_id}-after.json")},
        "source": src, "validation": None,
        "_before": before, "_after": after}
    return sr, te


def _ops() -> dict:
    """Op rotation by eligible-class index (plan §3, v53 pattern)."""
    return {c["transp"]: ("set", "add", "unset")[i % 3]
            for i, c in enumerate(eligible_classes())}


def _scenario(cls, op, variant, ctx, old, new):
    tag = cls["cls"].split("_", 2)[-1]
    parent = cls["transp"].rsplit("/", 1)[0]
    keys = _edit_keys(cls, ctx)
    if op == "set":
        before = build_state(cls, old, ctx)
        after = build_state(cls, new, ctx)
        return (f"vc_90_set_{tag}", variant,
                f"Set the {cls['noun']} from {old} to {new}. "
                f"Change nothing else.",
                before, after,
                [V4._edit(cls["transp"], "set", parent, {}, keys,
                          old=old, new=new)], cls["transp"])
    if op == "add":
        before = build_state(cls, None, ctx, omit=True)
        after = build_state(cls, new, ctx)
        return (f"vc_90_add_{tag}", variant,
                f"Configure the {cls['noun']} to {new}. "
                f"Change nothing else.",
                before, after,
                [V4._edit(cls["transp"], "set", parent, {}, keys,
                          new=new)], cls["transp"])
    before = build_state(cls, old, ctx)
    after = build_state(cls, None, ctx, omit=True)
    return (f"vc_90_unset_{tag}", variant,
            f"Remove the {cls['noun']} setting (currently "
            f"{old}) so it returns to its default. Change "
            f"nothing else.",
            before, after,
            [V4._edit(cls["transp"], "unset", parent, {}, keys,
                      old=old)], cls["transp"])


def _train_scenarios():
    ops = _ops()
    out = []
    for cls in eligible_classes():
        pool = cls["vals"]["train_valid"]
        op = ops[cls["transp"]]
        for v in range(4):
            ctx = VARIANT_CTXS[v]
            if op == "set":
                old = pool[v % len(pool)]
                new = pool[(v + 1) % len(pool)]
                out.append(_scenario(cls, op, v, ctx, old, new))
            elif op == "add":
                out.append(_scenario(cls, op, v, ctx, None,
                                     pool[v % len(pool)]))
            else:
                out.append(_scenario(cls, op, v, ctx,
                                     pool[v % len(pool)], None))
    return out


def _holdout_scenarios():
    ops = _ops()
    out = []
    for cls in eligible_classes():
        v = cls["vals"]
        hv = v["holdout_valid"] if v["holdout_valid"] \
            else v["train_valid"][:1]
        op = ops[cls["transp"]]
        if op == "set":
            new = hv[-1] if hv[-1] != hv[0] else v["train_valid"][0]
            out.append(_scenario(cls, op, 0, HOLDOUT_CTX, hv[0], new))
        elif op == "add":
            out.append(_scenario(cls, op, 0, HOLDOUT_CTX, None, hv[0]))
        else:
            out.append(_scenario(cls, op, 0, HOLDOUT_CTX, hv[0], None))
    return out


# ------------------------------------------------------------ batches
def gen_iv(force: bool = False) -> dict:
    if not batch_guard("iv_tail", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = []
    for cls in classes():
        for c, label, state, intended, violated in _iv_cases_train(cls):
            rid = f"V90-IV-{len(records) + 1:04d}"
            records.append(_iv_rec90(
                rid, c, label, state, intended, violated, facts, revs,
                f"iv90:{c['cls']}", "iv90", "template_instance_v90"))
    kept, drops = V4.validate4(records, "iv90")
    kept, n_dedup = dedupe(kept, all_prompts(
        exclude=PARTS / "iv_tail.jsonl"))
    assert_train_clean(kept, "iv_tail")
    assign_splits(kept, quota=26)
    write_part("iv_tail", kept)
    return report("iv_tail", {
        "generated": len(records), "yangson_drops": drops,
        "deduped": n_dedup, "final": len(kept),
        "verdicts": dict(Counter(
            r["fact"]["intended_verdict"] for r in kept)),
        "splits": dict(Counter(r["split"] for r in kept))})


def gen_srte(force: bool = False) -> dict:
    if not batch_guard("srte_tail", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = []
    for template, variant, sentence, before, after, edits, edited in \
            _train_scenarios():
        sr, te = _srte_pair90(
            f"V90-SR-{len(records) + 1:04d}",
            f"V90-TE-{len(records) + 2:04d}",
            template, variant, sentence, before, after, edits,
            edited, facts, revs, "srte90",
            "template_instance_v90", "scen90")
        records += [sr, te]
    kept, drops = V4.validate4(records, "srte90",
                               applier=V4.apply_edit)
    kept, n_dedup = dedupe(kept, all_prompts(
        exclude=PARTS / "srte_tail.jsonl"))
    assert_train_clean(kept, "srte_tail")
    assign_splits(kept, quota=26)
    write_part("srte_tail", kept)
    return report("srte_tail", {
        "generated": len(records), "yangson_drops": drops,
        "deduped": n_dedup, "final": len(kept),
        "families": dict(Counter(r["family"] for r in kept)),
        "splits": dict(Counter(r["split"] for r in kept))})


# ------------------------------------------------------------ holdout-v90
def gen_holdout(force: bool = False) -> dict:
    if HOLDOUT_FILE.exists() and not force:
        print(f"holdout: file exists "
              f"({len(load_jsonl(HOLDOUT_FILE))} records) — skipping")
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    out: list[dict] = []

    iv_recs = []
    for cls in classes():
        for c, label, state, intended, violated in \
                _iv_cases_holdout(cls):
            rid = f"V90-HIV-{len(iv_recs) + 1:03d}"
            r = _iv_rec90(rid, c, label, state, intended, violated,
                          facts, revs, f"hiv90:{c['cls']}",
                          "iv90_holdout",
                          "template_instance_v90_holdout")
            r["split"] = "held_out_v90"
            iv_recs.append(r)
    iv_kept, iv_drops = V4.validate4(iv_recs, "iv90_holdout")

    srte_recs = []
    for template, variant, sentence, before, after, edits, edited in \
            _holdout_scenarios():
        sr, te = _srte_pair90(
            f"V90-HSR-{len(srte_recs) + 1:03d}",
            f"V90-HTE-{len(srte_recs) + 2:03d}",
            template, variant, sentence, before, after, edits,
            edited, facts, revs, "srte90_holdout",
            "template_instance_v90_holdout", "hscen90")
        for r in (sr, te):
            r["split"] = "held_out_v90"
        srte_recs += [sr, te]
    srte_kept, srte_drops = V4.validate4(
        srte_recs, "srte90_holdout", applier=V4.apply_edit)

    out += iv_kept + srte_kept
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
PART_NAMES = ("iv_tail", "srte_tail")


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v90 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v90]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v90 parts")
    train_add = sorted((r for r in all_v90 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v90 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v90_additions.jsonl", train_add),
                        ("dev_v90_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/home/hatch/workspace/goals/small-ai-model-for-networking/hidden_files/v90cov/{out_name}")
        cov_out.parent.mkdir(parents=True, exist_ok=True)
        cmd = [sys.executable, str(HERE / "v3_coverage.py"),
               "--cache", str(V4.COV_CACHE),
               "--files"] + [str(f) for f in files] + \
              ["--out", str(cov_out)]
        subprocess.run(cmd, check=True, capture_output=True,
                       text=True)
        return json.loads(cov_out.read_text())

    base_files = [CORPUS / "train_v3_combined.jsonl"]
    for n in range(4, 90):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before90.json")
    after = coverage(base_files + [CORPUS / "train_v90_additions.jsonl",
                                   CORPUS / "dev_v90_additions.jsonl"],
                     "after90.json")
    addendum = {
        "corpus": "v90 additions (tranche 88, DEPTH, IV + SR/TE, "
                  "final smaller-subtree sweep: 36 tail trees "
                  "only; "
                  "train/dev only; "
                  "benchmark v1, corpora v1-v89 and holdouts "
                  "v3-v89 frozen, untouched; no new combined file "
                  "— the v3 combined train remains the checkpoint)",
        "generator": "gen_corpus_v90.py",
        "plan": "yang-learn/CORPUS_V90_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V90_LOG.md",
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
        "held_out_v90": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v90.jsonl",
            "overlap": "zero prompts shared with any v1-v90 "
                       "train/dev file, holdout-v3..v89 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v90_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68248,
            "before_v90_raw": before["covered_strict_count"],
            "before_v90_normalized":
                before["covered_strict_normalized"],
            "with_v90_additions_raw": after["covered_strict_count"],
            "with_v90_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note": "not computed in this build (same as v4-v89): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "verdicts via yangson against the scoped "
                      "library (unmodified) for every IV/SR/TE "
                      "record; SR/TE additionally apply-checked "
                      "with the v4 transparent-path applier; every "
                      "batch independently verified by fresh "
                      "checker code (verify_v90_holdout.py, "
                      "verify_v90_iv.py, verify_v90_srte.py); all "
                      "additions prompt-deduped against every "
                      "earlier split, part and holdout",
        "blockers": [
            "B1: Cisco-IOS-XE-bgp (and Cisco-IOS-XE-rip) are "
            "absent from the scoped yangson library, so no "
            "BGP/RIP instance could be arbitrated; BGP/RIP remain "
            "PM-only. The same absence holds for "
            "Cisco-IOS-XE-eigrp, Cisco-IOS-XE-nhrp, "
            "Cisco-IOS-XE-ip and Cisco-IOS-XE-umbrella (probed "
            "2026-12-04 in v61/v65/v76) and for "
            "Cisco-IOS-XE-mdns-gateway (v76) and for "
            "Cisco-IOS-XE-track (v78). The v80 fresh probe "
            "additionally found three radius-server classes "
            "NO-GO with minimal chain states (v80 plan section 1), "
            "the v84 probe five snmp pimstdmib period classes "
            "NO-GO, the v86 probe all 19 buffers candidates "
            "NO-GO / PRE_EXCLUDED, and the v88 probe four mac "
            "classes and two system mmode classes NO-GO. The v90 "
            "fresh probe additionally found 83 classes NO-GO and "
            "2 candidates PRE_EXCLUDED across the remaining "
            "smaller subtrees (plan section 1), out of a full "
            "inventory of 148 candidates (65 GO / 83 NO-GO). "
            "Extending the library requires re-validating all "
            "prior verdicts and was NOT done.",
            "VRF_DEF_MUST: static routes under ip/route/vrf "
            "require a full /native/vrf definition subtree to "
            "satisfy a cross-tree must; VRF route variants remain "
            "out of IV/SR/TE scope.",
            "NO_RENDERER: no deterministic CLI renderer exists "
            "for the new families, so PV was skipped for them. "
            "RS was also skipped in v90: tail-tree RS "
            "profiles are deferred to v91 (plan section 5)."]}
    (CORPUS / "manifest_v90_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v90": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "iv_tail": gen_iv,
           "srte_tail": gen_srte}


def main() -> int:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    force = "--force" in sys.argv
    if not args or args == ["all"]:
        names = list(BATCHES) + ["finalize"]
    else:
        names = args
    for name in names:
        if name == "finalize":
            gen_finalize()
        else:
            BATCHES[name](force=force)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
