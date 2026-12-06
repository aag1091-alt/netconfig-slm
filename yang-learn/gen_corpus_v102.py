"""Corpus v102 generator — DEPTH tranche 99 (IV + SR/TE,
/native/interface/GigabitEthernet/ipv6 ONLY: the 11 GO
classes of the 2026-12-05 fresh probe (CORPUS_V93_PLAN.md §1)
that sit in the ipv6 protocol subtree under GigabitEthernet —
DEFERRED, not NO-GO, in v93 and scoped to this tranche; this
was the last remaining deferred protocol subtree; the 64
NO-GO classes of the v93 probe are
excluded at plan time in NO_GO below, kept in full for
provenance).

Plan: yang-learn/CORPUS_V102_PLAN.md. Corpus v1–v101 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v102/*.jsonl, corpus/instances_v102/,
corpus/holdout_v102.jsonl, corpus/train_v102_additions.jsonl,
corpus/dev_v102_additions.jsonl, corpus/manifest_v102_addendum.json.

Facts ONLY from pyang (wide load, via gen_corpus_v4.wide_facts);
verdicts ONLY from yangson against the scoped library
(scoped-library.json, unmodified — blocker B1 stands). Classes
are derived at runtime from the wide facts with the plan §1
filter (range/enumeration, no must/when, no union, under
/native/interface/GigabitEthernet/ipv6/, minus the classes
the fresh probe arbitrated NO-GO). ENCODING (v93 plan §1): the
chain builder qualifies each node's JSON key iff its defining
module differs from its parent's, EXCEPT the `interface`
member, which yangson accepts only UNQUALIFIED (the encoding
of every known-valid GigabitEthernet instance — v3 corpus,
Phase 2 access-port probe; the qualified form failed all 368
classes in the first v93 probe, the unqualified form arbitrated
304 GO in the re-probe, ipv6 11 of them). Class slugs are
truncated at 100 chars (the v93 setting: Gi transp paths are
long and the 60-char truncation of v90 collided). States are
built by the v90 generic chain-driven builder. Intended labels
yangson disagrees with are DROPPED, never relabeled.
Holdout-v102 reservations (plan §2) are fixed in this file's
constants (interface name 1/0/24 only, holdout IP 10.100.0.1)
and the holdout is generated BEFORE train parts. RS over these
classes is deferred to v103 (the v95→v96 pattern).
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
PARTS = CORPUS / "parts_v102"
INST = CORPUS / "instances_v102"
HOLDOUT_FILE = CORPUS / "holdout_v102.jsonl"
ROOT = V4.ROOT
MODEL = V4.MODEL
V4.INST = INST  # validate4 writes instance files under instances_v102

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v102_" not in p.name and p.name != "holdout_v102.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v102":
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
# Plan §2: train contexts are interface names 1/0/1 / 1/0/2 / 1/0/3
# (the Gi list key); holdout context is NEW 1/0/24 material — never
# in any train record (asserted by the marker check below).
TRAIN_CTX_A = {"pid": 1, "ip": "10.2.2.2", "name": "1/0/1"}
TRAIN_CTX_B = {"pid": 2, "ip": "10.2.2.2", "name": "1/0/2"}
VARIANT_CTXS = [
    {"pid": 1, "ip": "10.2.2.2", "name": "1/0/1"},
    {"pid": 2, "ip": "10.2.2.3", "name": "1/0/2"},
    {"pid": 1, "ip": "10.2.2.2", "name": "1/0/1"},
    {"pid": 3, "ip": "10.2.2.3", "name": "1/0/3"},
]
HOLDOUT_CTX = {"pid": 9000, "ip": "10.100.0.1", "name": "1/0/24"}
HOLDOUT_MARKERS = ("1/0/24",)


def assert_train_clean(records, where: str) -> None:
    for r in records:
        blob = r["prompt"] + r["completion"]
        for marker in HOLDOUT_MARKERS:
            if marker in blob:
                raise SystemExit(
                    f"{where}: record {r['id']} uses holdout "
                    f"marker {marker}")


# ------------------------------------------------------------ class table
# Plan §1 filter: wide facts under
# /native/interface/GigabitEthernet/ipv6/ (transparent form)
# with a range or enumeration type, no must/when, no union,
# minus the classes the 2026-12-05 fresh probe arbitrated
# NO-GO (NO_GO below, kept in full from v93 for provenance and
# excluded at plan time; the ipv6 NO-GO entries are the
# dhcp-relay/flow/nd/ospf-spi classes). No ipv6-under-Gi class had
# prior IV/SR/TE depth (PM breadth only, v5/v6), so there is no
# V4_USED exclusion. Chains come from the pyang wide load
# (GC.load_schema), never assumed.
NO_GO: set = {
    # fresh probe 2026-12-05 (re-probe with the unqualified
    # interface encoding, plan section 1): 64 of the 368
    # GigabitEthernet candidates arbitrated NO-GO — kept
    # fewer than 2/2 probe cases (valid rejected and/or bad
    # rejected at a node other than the target leaf).
    "/native/interface/GigabitEthernet/channel-protocol",
    "/native/interface/GigabitEthernet/clns/mtu",
    "/native/interface/GigabitEthernet/cts/role-based/sgt-cache",
    "/native/interface/GigabitEthernet/datalink/flow/monitor-new/direction",
    "/native/interface/GigabitEthernet/datalink/flow/monitor-new/subtraffic",
    "/native/interface/GigabitEthernet/duplex",
    "/native/interface/GigabitEthernet/ip/dhcp/client/client-id/int-config/CEM-ACR",
    "/native/interface/GigabitEthernet/ip/dhcp/client/client-id/int-config/Loopback",
    "/native/interface/GigabitEthernet/ip/dhcp/client/client-id/int-config/MFR",
    "/native/interface/GigabitEthernet/ip/flow/monitor-new/direction",
    "/native/interface/GigabitEthernet/ip/flow/monitor-new/subtraffic",
    "/native/interface/GigabitEthernet/ip/igmp/filter",
    "/native/interface/GigabitEthernet/ip/igmp/max-groups/count",
    "/native/interface/GigabitEthernet/ipv6/dhcp/relay/source-interface/CEM-ACR",
    "/native/interface/GigabitEthernet/ipv6/dhcp/relay/source-interface/Loopback",
    "/native/interface/GigabitEthernet/ipv6/dhcp/relay/source-interface/MFR",
    "/native/interface/GigabitEthernet/ipv6/flow/monitor-new/direction",
    "/native/interface/GigabitEthernet/ipv6/flow/monitor-new/subtraffic",
    "/native/interface/GigabitEthernet/ipv6/nd/ns-interval",
    "/native/interface/GigabitEthernet/ipv6/nd/reachable-time",
    "/native/interface/GigabitEthernet/ipv6/nd/router-preference",
    "/native/interface/GigabitEthernet/ipv6/ospf/authentication/ipsec/spi",
    "/native/interface/GigabitEthernet/ipv6/ospf/encryption-config/ipsec/spi",
    "/native/interface/GigabitEthernet/ipv6/ospf/process/id",
    "/native/interface/GigabitEthernet/isis/ipv6/metric/metric-list/levels",
    "/native/interface/GigabitEthernet/isis/isis-lan/authentication-lan/authentication/mode/levels",
    "/native/interface/GigabitEthernet/isis/isis-lan/authentication-lan/authentication/send-only",
    "/native/interface/GigabitEthernet/isis/isis-lan/password-lan/password/encrypt",
    "/native/interface/GigabitEthernet/isis/isis-lan/password-lan/password/levels",
    "/native/interface/GigabitEthernet/isis/isis-serial/authentication-serial/authentication/mode/mode-options",
    "/native/interface/GigabitEthernet/isis/isis-serial/hello-multiplier-serial/hello-multiplier",
    "/native/interface/GigabitEthernet/isis/isis-serial/password-serial/password-config/encrypt",
    "/native/interface/GigabitEthernet/isis/isis-serial/three-way-handshake/implementor",
    "/native/interface/GigabitEthernet/isis/lsp-interval",
    "/native/interface/GigabitEthernet/isis/metric-fallback/metric/fallback/anomaly-te/anomaly/increment",
    "/native/interface/GigabitEthernet/isis/metric-fallback/metric/fallback/anomaly-te/anomaly/multiplier",
    "/native/interface/GigabitEthernet/isis/metric-fallback/metric/fallback/anomaly-te/anomaly/levels",
    "/native/interface/GigabitEthernet/isis/metric-fallback/metric/fallback/anomaly/increment",
    "/native/interface/GigabitEthernet/isis/metric-fallback/metric/fallback/anomaly/multiplier",
    "/native/interface/GigabitEthernet/isis/metric-fallback/metric/fallback/anomaly/levels",
    "/native/interface/GigabitEthernet/isis/metric/metric-list/levels",
    "/native/interface/GigabitEthernet/isis/prefix-attributes/prefix-attributes-list/levels",
    "/native/interface/GigabitEthernet/isis/tag",
    "/native/interface/GigabitEthernet/isis/te-metric/te-metric-list/levels",
    "/native/interface/GigabitEthernet/isis/te-metric/te-metric-list/value",
    "/native/interface/GigabitEthernet/macsec-option/macsec/dot1q-in-clear",
    "/native/interface/GigabitEthernet/mpls/traffic-eng/flooding/thresholds/down",
    "/native/interface/GigabitEthernet/mpls/traffic-eng/flooding/thresholds/up",
    "/native/interface/GigabitEthernet/mrp/ring",
    "/native/interface/GigabitEthernet/ospfv3/authentication-int-config/authentication-type/ipsec/spi",
    "/native/interface/GigabitEthernet/ospfv3/encryption-config/ipsec/spi",
    "/native/interface/GigabitEthernet/ospfv3/process-id/ipv4/area/instance",
    "/native/interface/GigabitEthernet/ospfv3/process-id/ipv6/area/instance",
    "/native/interface/GigabitEthernet/port-settings/speed/auto-list",
    "/native/interface/GigabitEthernet/pppoe-client/dial-pool-number-list/number",
    "/native/interface/GigabitEthernet/pppoe-session/threshold/loss-threshold",
    "/native/interface/GigabitEthernet/pppoe-session/threshold/percent/interval",
    "/native/interface/GigabitEthernet/pppoe-session/threshold/percent/percantage",
    "/native/interface/GigabitEthernet/pppoe/max-sessons",
    "/native/interface/GigabitEthernet/service/instance/xconnect-pw-class/xconnect/vcid",
    "/native/interface/GigabitEthernet/service/instance/xconnect/backup/peer/priority",
    "/native/interface/GigabitEthernet/service/instance/xconnect/backup/peer/vcid",
    "/native/interface/GigabitEthernet/service/instance/xconnect/encapsulation",
    "/native/interface/GigabitEthernet/service/instance/xconnect/vcid",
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


SCOPE_SUBTREE = "ipv6"  # v102 scope: ipv6-under-Gi only (plan §1)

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
        if not f["transp"].startswith(
                "/native/interface/GigabitEthernet/"):
            continue
        if f["transp"].split("/")[4] != SCOPE_SUBTREE:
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
            "cls": f"vc_102_{len(out):03d}_{slug[:100]}",
            "transp": transp, "full": full, "chain": chain,
            "leaf": leaf, "type_text": f["type"], "vals": vals,
            "noun": transp[len("/native/"):],
            "key_target": key_target, "has_choice": has_choice,
            "eligible": (not key_target) and (not has_choice)
                        and not (vals["kind"] == "enum"
                                 and len(vals["train_valid"]) == 1)})
    assert len(out) == 11, len(out)
    assert sum(1 for c in out if c["eligible"]) == 10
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
    if stmt.arg == "interface":
        return "interface"  # plan section 1 encoding finding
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
def _iv_rec102(rid, cls, label, state, intended, violated, facts, revs,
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
                 "instance_file": (f"instances_v102/{inst_subdir}/"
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
def _srte_pair102(sr_id, te_id, template, variant, sentence, before,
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
                 "before_file": (f"instances_v102/{inst_subdir}/"
                                 f"{sr_id}-before.json"),
                 "after_file": (f"instances_v102/{inst_subdir}/"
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
                 "before_file": (f"instances_v102/{inst_subdir}/"
                                 f"{te_id}-before.json"),
                 "after_file": (f"instances_v102/{inst_subdir}/"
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
        return (f"vc_102_set_{tag}", variant,
                f"Set the {cls['noun']} from {old} to {new}. "
                f"Change nothing else.",
                before, after,
                [V4._edit(cls["transp"], "set", parent, {}, keys,
                          old=old, new=new)], cls["transp"])
    if op == "add":
        before = build_state(cls, None, ctx, omit=True)
        after = build_state(cls, new, ctx)
        return (f"vc_102_add_{tag}", variant,
                f"Configure the {cls['noun']} to {new}. "
                f"Change nothing else.",
                before, after,
                [V4._edit(cls["transp"], "set", parent, {}, keys,
                          new=new)], cls["transp"])
    before = build_state(cls, old, ctx)
    after = build_state(cls, None, ctx, omit=True)
    return (f"vc_102_unset_{tag}", variant,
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
    if not batch_guard("iv_gi", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = []
    for cls in classes():
        for c, label, state, intended, violated in _iv_cases_train(cls):
            rid = f"V102-IV-{len(records) + 1:04d}"
            records.append(_iv_rec102(
                rid, c, label, state, intended, violated, facts, revs,
                f"iv102:{c['cls']}", "iv102", "template_instance_v102"))
    kept, drops = V4.validate4(records, "iv102")
    kept, n_dedup = dedupe(kept, all_prompts(
        exclude=PARTS / "iv_gi.jsonl"))
    assert_train_clean(kept, "iv_gi")
    assign_splits(kept, quota=26)
    write_part("iv_gi", kept)
    return report("iv_gi", {
        "generated": len(records), "yangson_drops": drops,
        "deduped": n_dedup, "final": len(kept),
        "verdicts": dict(Counter(
            r["fact"]["intended_verdict"] for r in kept)),
        "splits": dict(Counter(r["split"] for r in kept))})


def gen_srte(force: bool = False) -> dict:
    if not batch_guard("srte_gi", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = []
    for template, variant, sentence, before, after, edits, edited in \
            _train_scenarios():
        sr, te = _srte_pair102(
            f"V102-SR-{len(records) + 1:04d}",
            f"V102-TE-{len(records) + 2:04d}",
            template, variant, sentence, before, after, edits,
            edited, facts, revs, "srte102",
            "template_instance_v102", "scen102")
        records += [sr, te]
    kept, drops = V4.validate4(records, "srte102",
                               applier=V4.apply_edit)
    kept, n_dedup = dedupe(kept, all_prompts(
        exclude=PARTS / "srte_gi.jsonl"))
    assert_train_clean(kept, "srte_gi")
    assign_splits(kept, quota=26)
    write_part("srte_gi", kept)
    return report("srte_gi", {
        "generated": len(records), "yangson_drops": drops,
        "deduped": n_dedup, "final": len(kept),
        "families": dict(Counter(r["family"] for r in kept)),
        "splits": dict(Counter(r["split"] for r in kept))})


# ------------------------------------------------------------ holdout-v102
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
            rid = f"V102-HIV-{len(iv_recs) + 1:03d}"
            r = _iv_rec102(rid, c, label, state, intended, violated,
                          facts, revs, f"hiv102:{c['cls']}",
                          "iv102_holdout",
                          "template_instance_v102_holdout")
            r["split"] = "held_out_v102"
            iv_recs.append(r)
    iv_kept, iv_drops = V4.validate4(iv_recs, "iv102_holdout")

    srte_recs = []
    for template, variant, sentence, before, after, edits, edited in \
            _holdout_scenarios():
        sr, te = _srte_pair102(
            f"V102-HSR-{len(srte_recs) + 1:03d}",
            f"V102-HTE-{len(srte_recs) + 2:03d}",
            template, variant, sentence, before, after, edits,
            edited, facts, revs, "srte102_holdout",
            "template_instance_v102_holdout", "hscen102")
        for r in (sr, te):
            r["split"] = "held_out_v102"
        srte_recs += [sr, te]
    srte_kept, srte_drops = V4.validate4(
        srte_recs, "srte102_holdout", applier=V4.apply_edit)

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
PART_NAMES = ("iv_gi", "srte_gi")


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v102 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v102]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v102 parts")
    train_add = sorted((r for r in all_v102 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v102 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v102_additions.jsonl", train_add),
                        ("dev_v102_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/home/hatch/workspace/goals/small-ai-model-for-networking/hidden_files/v102cov/{out_name}")
        cov_out.parent.mkdir(parents=True, exist_ok=True)
        cmd = [sys.executable, str(HERE / "v3_coverage.py"),
               "--cache", str(V4.COV_CACHE),
               "--files"] + [str(f) for f in files] + \
              ["--out", str(cov_out)]
        subprocess.run(cmd, check=True, capture_output=True,
                       text=True)
        return json.loads(cov_out.read_text())

    base_files = [CORPUS / "train_v3_combined.jsonl"]
    for n in range(4, 92):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    # v92 added no files (probe-stopped tranche); v93-v101 sets follow
    base_files += [CORPUS / "train_v93_additions.jsonl",
                   CORPUS / "dev_v93_additions.jsonl",
                   CORPUS / "train_v94_additions.jsonl",
                   CORPUS / "dev_v94_additions.jsonl",
                   CORPUS / "train_v95_additions.jsonl",
                   CORPUS / "dev_v95_additions.jsonl",
                   CORPUS / "train_v96_additions.jsonl",
                   CORPUS / "dev_v96_additions.jsonl",
                   CORPUS / "train_v97_additions.jsonl",
                   CORPUS / "dev_v97_additions.jsonl",
                   CORPUS / "train_v98_additions.jsonl",
                   CORPUS / "dev_v98_additions.jsonl",
                   CORPUS / "train_v99_additions.jsonl",
                   CORPUS / "dev_v99_additions.jsonl",
                   CORPUS / "train_v100_additions.jsonl",
                   CORPUS / "dev_v100_additions.jsonl",
                   CORPUS / "train_v101_additions.jsonl",
                   CORPUS / "dev_v101_additions.jsonl"]
    before = coverage(base_files, "before102.json")
    after = coverage(base_files + [CORPUS / "train_v102_additions.jsonl",
                                   CORPUS / "dev_v102_additions.jsonl"],
                     "after102.json")
    addendum = {
        "corpus": "v102 additions (tranche 99, DEPTH, IV + SR/TE, "
                  "/native/interface/GigabitEthernet/ipv6 only "
                  "(11 GO classes of the 2026-12-05 fresh probe, "
                  "deferred in v93 and scoped here; this was the "
                  "last deferred protocol-under-Gi subtree, the "
                  "64 NO-GO classes stay excluded at plan time); "
                  "train/dev only; "
                  "benchmark v1, corpora v1-v101 and holdouts "
                  "v3-v101 frozen, untouched; no new combined file "
                  "— the v3 combined train remains the checkpoint)",
        "generator": "gen_corpus_v102.py",
        "plan": "yang-learn/CORPUS_V102_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V102_LOG.md",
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
        "held_out_v102": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v102.jsonl",
            "overlap": "zero prompts shared with any v1-v102 "
                       "train/dev file, holdout-v3..v101 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v102_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68248,
            "before_v102_raw": before["covered_strict_count"],
            "before_v102_normalized":
                before["covered_strict_normalized"],
            "with_v102_additions_raw": after["covered_strict_count"],
            "with_v102_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note": "not computed in this build (same as v4-v101): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "verdicts via yangson against the scoped "
                      "library (unmodified) for every IV/SR/TE "
                      "record; SR/TE additionally apply-checked "
                      "with the v4 transparent-path applier; every "
                      "batch independently verified by fresh "
                      "checker code (verify_v102_holdout.py, "
                      "verify_v102_iv.py, verify_v102_srte.py); all "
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
            "classes and two system mmode classes NO-GO, and "
            "the v92 probe the whole /native/ip + /native/ipv6 "
            "trees NO-GO (195 classes, RawMemberError). The v93 "
            "fresh probe of the GigabitEthernet slice (368 "
            "candidates) found 304 GO / 64 NO-GO / 1 PRE_EXCLUDED "
            "after the disclosed interface-encoding correction "
            "(v93 plan section 1); the 64 NO-GO classes are "
            "excluded at plan time and the 191 protocol-subtree "
            "GO classes were deferred, not NO-GO — v102 takes "
            "the ipv6 11 of them, the last deferred subtree. "
            "Extending the library requires "
            "re-validating all prior verdicts and was NOT done.",
            "VRF_DEF_MUST: static routes under ip/route/vrf "
            "require a full /native/vrf definition subtree to "
            "satisfy a cross-tree must; VRF route variants remain "
            "out of IV/SR/TE scope.",
            "NO_RENDERER: no deterministic CLI renderer exists "
            "for the new families, so PV was skipped for them. "
            "RS was also skipped in v102: ipv6-under-Gi RS "
            "profiles are deferred to v103 (plan section 5)."]}
    (CORPUS / "manifest_v102_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v102": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "iv_gi": gen_iv,
           "srte_gi": gen_srte}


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
