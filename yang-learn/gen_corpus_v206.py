"""Corpus v206 generator — DEPTH tranche 203 (IV + SR/TE,
/native/interface/Virtual-Template, interface-native subtrees: the 60
interface-native GO classes of the 2026-12-10 v206 fresh
probe (226 GO of 327 candidates over the whole Virtual-Template
tree); the 166 protocol-subtree GO classes (ospfv3 103,
isis 42, ip 18, ipv6 3) are DEFERRED to their own later
tranches
via DEFERRED_SUBTREES below (the v93 pattern), and the 101
NO-GO classes are excluded at plan time in
NO_GO below, kept in full for
provenance). Of the 60 in-scope classes, 32 are
SR/TE-eligible (the generator rule: not key-target, no
choice/case ancestor, not a single-member enumeration).

Plan: yang-learn/CORPUS_V206_PLAN.md. Corpus v1–v205 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v206/*.jsonl, corpus/instances_v206/,
corpus/holdout_v206.jsonl, corpus/train_v206_additions.jsonl,
corpus/dev_v206_additions.jsonl, corpus/manifest_v206_addendum.json.

Facts ONLY from pyang (wide load, via gen_corpus_v4.wide_facts);
verdicts ONLY from yangson against the scoped library
(scoped-library.json, unmodified — blocker B1 stands). Classes
are derived at runtime from the wide facts with the plan §1
filter (range/enumeration, no must/when, no union, under
/native/interface/Virtual-Template/, minus
the 101 classes the v206 fresh probe arbitrated NO-GO). ENCODING
(plan §1): the chain builder qualifies each node's JSON key iff
its defining module differs from its parent's, EXCEPT the
`interface` member, which yangson accepts only UNQUALIFIED
(the encoding of every known-valid interface instance —
v3 corpus, Phase 2 access-port probe; the v206 probe arbitrated
226 GO with this encoding). Class slugs are truncated
at 100 chars instead of v90's 60 (the v93 setting: 100 chars was
collision-free for the near-identical GigabitEthernet class set, and
record ids also carry the class index, so they are unique
regardless). States
are built by the v90 generic chain-driven builder. Intended
labels yangson disagrees with are DROPPED, never relabeled.
Holdout-v206 reservations (plan §2) are fixed in this file's
constants (interface name 24 only — the Virtual-Template list key is
uint16 1..4095, so the v93–v205 string names do not fit;
_integer_ names 1/2/3 train, 24 holdout, with the
`_dummy_for` integer-name rule below — holdout IP 10.206.0.1)
and the holdout is generated BEFORE train parts.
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
PARTS = CORPUS / "parts_v206"
INST = CORPUS / "instances_v206"
HOLDOUT_FILE = CORPUS / "holdout_v206.jsonl"
ROOT = V4.ROOT
MODEL = V4.MODEL
V4.INST = INST  # validate4 writes instance files under instances_v206

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v206_" not in p.name and p.name != "holdout_v206.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v206":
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
# Plan §2: train contexts are interface names 1 / 2 / 3
# (the Virtual-Template list key, uint16 1..4095); holdout context is NEW
# name-24 material — never
# in any train record (asserted by the marker check below).
TRAIN_CTX_A = {"pid": 1, "ip": "10.2.2.2", "name": 1}
TRAIN_CTX_B = {"pid": 2, "ip": "10.2.2.2", "name": 2}
VARIANT_CTXS = [
    {"pid": 1, "ip": "10.2.2.2", "name": 1},
    {"pid": 2, "ip": "10.2.2.3", "name": 2},
    {"pid": 1, "ip": "10.2.2.2", "name": 1},
    {"pid": 3, "ip": "10.2.2.3", "name": 3},
]
HOLDOUT_CTX = {"pid": 9000, "ip": "10.206.0.1", "name": 24}
HOLDOUT_MARKERS = ('"name": 24',)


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
# /native/interface/Virtual-Template/ (transparent form)
# with a range or enumeration type, no
# must/when, no union, minus the classes the 2026-12-10 v206 fresh
# probe arbitrated NO-GO (NO_GO below, excluded at plan time) and
# minus the DEFERRED protocol subtrees (ospfv3/isis/ip/ipv6 —
# GO classes left for their own tranches, the v93 pattern).
# No tail-tree class had prior IV/SR/TE depth (PM breadth only,
# v5/v6), so there is no V4_USED exclusion. Chains come from the
# pyang wide load (GC.load_schema), never assumed.
NO_GO: set = {
    "/native/interface/Virtual-Template/channel-protocol",
    "/native/interface/Virtual-Template/clns/mtu",
    "/native/interface/Virtual-Template/duplex",
    "/native/interface/Virtual-Template/ip/flow/monitor-new/direction",
    "/native/interface/Virtual-Template/ip/flow/monitor-new/subtraffic",
    "/native/interface/Virtual-Template/ip/igmp/filter",
    "/native/interface/Virtual-Template/ip/igmp/max-groups/count",
    "/native/interface/Virtual-Template/ip/nhrp-v4/nhrp/responder/CEM-ACR",
    "/native/interface/Virtual-Template/ip/nhrp-v4/nhrp/responder/Loopback",
    "/native/interface/Virtual-Template/ip/nhrp-v4/nhrp/responder/MFR",
    "/native/interface/Virtual-Template/ipv6/flow/monitor-new/direction",
    "/native/interface/Virtual-Template/ipv6/flow/monitor-new/subtraffic",
    "/native/interface/Virtual-Template/ipv6/nd/ns-interval",
    "/native/interface/Virtual-Template/ipv6/nd/reachable-time",
    "/native/interface/Virtual-Template/ipv6/nd/router-preference",
    "/native/interface/Virtual-Template/ipv6/nhrp/responder/CEM-ACR",
    "/native/interface/Virtual-Template/ipv6/nhrp/responder/Loopback",
    "/native/interface/Virtual-Template/ipv6/nhrp/responder/MFR",
    "/native/interface/Virtual-Template/isis/authentication-lan/authentication/mode/levels",
    "/native/interface/Virtual-Template/isis/authentication-lan/authentication/send-only",
    "/native/interface/Virtual-Template/isis/ipv6/metric/metric-list/levels",
    "/native/interface/Virtual-Template/isis/lsp-interval",
    "/native/interface/Virtual-Template/isis/metric-fallback/metric/fallback/anomaly-te/anomaly/increment",
    "/native/interface/Virtual-Template/isis/metric-fallback/metric/fallback/anomaly-te/anomaly/levels",
    "/native/interface/Virtual-Template/isis/metric-fallback/metric/fallback/anomaly-te/anomaly/multiplier",
    "/native/interface/Virtual-Template/isis/metric-fallback/metric/fallback/anomaly/increment",
    "/native/interface/Virtual-Template/isis/metric-fallback/metric/fallback/anomaly/levels",
    "/native/interface/Virtual-Template/isis/metric-fallback/metric/fallback/anomaly/multiplier",
    "/native/interface/Virtual-Template/isis/metric/metric-list/levels",
    "/native/interface/Virtual-Template/isis/password-lan/password/encrypt",
    "/native/interface/Virtual-Template/isis/password-lan/password/levels",
    "/native/interface/Virtual-Template/isis/prefix-attributes/prefix-attributes-list/levels",
    "/native/interface/Virtual-Template/isis/tag",
    "/native/interface/Virtual-Template/isis/te-metric/te-metric-list/levels",
    "/native/interface/Virtual-Template/isis/te-metric/te-metric-list/value",
    "/native/interface/Virtual-Template/nhrp/event-publisher/max-event-timeout",
    "/native/interface/Virtual-Template/ospfv3/authentication-int-config/authentication-type/ipsec/spi",
    "/native/interface/Virtual-Template/ospfv3/encryption-config/ipsec/spi",
    "/native/interface/Virtual-Template/ospfv3/process-id/ipv4/area/instance",
    "/native/interface/Virtual-Template/ospfv3/process-id/ipv6/area/instance",
    "/native/interface/Virtual-Template/port-settings/speed/auto-list",
    "/native/interface/Virtual-Template/pppoe-client/dial-pool-number-list/number",
    "/native/interface/Virtual-Template/pppoe-session/threshold/loss-threshold",
    "/native/interface/Virtual-Template/pppoe-session/threshold/percent/interval",
    "/native/interface/Virtual-Template/pppoe-session/threshold/percent/percantage",
    "/native/interface/Virtual-Template/pppoe/max-sessons",
    "/native/interface/Virtual-Template/tunnel/bandwidth/receive",
    "/native/interface/Virtual-Template/tunnel/bandwidth/transmit",
    "/native/interface/Virtual-Template/tunnel/key",
    "/native/interface/Virtual-Template/tunnel/mpls/traffic-eng/auto-bw/adjustment-threshold",
    "/native/interface/Virtual-Template/tunnel/mpls/traffic-eng/auto-bw/frequency",
    "/native/interface/Virtual-Template/tunnel/mpls/traffic-eng/auto-bw/max-bw",
    "/native/interface/Virtual-Template/tunnel/mpls/traffic-eng/auto-bw/min-bw",
    "/native/interface/Virtual-Template/tunnel/mpls/traffic-eng/auto-bw/overflow-limit/limit",
    "/native/interface/Virtual-Template/tunnel/mpls/traffic-eng/auto-bw/overflow-limit/overflow-threshold",
    "/native/interface/Virtual-Template/tunnel/mpls/traffic-eng/autoroute/metric/absolute",
    "/native/interface/Virtual-Template/tunnel/mpls/traffic-eng/autoroute/metric/range",
    "/native/interface/Virtual-Template/tunnel/mpls/traffic-eng/autoroute/metric/relative",
    "/native/interface/Virtual-Template/tunnel/mpls/traffic-eng/backup-bw/bandwidth",
    "/native/interface/Virtual-Template/tunnel/mpls/traffic-eng/backup-bw/class-type/bandwidth",
    "/native/interface/Virtual-Template/tunnel/mpls/traffic-eng/backup-bw/class-type/class-type-num",
    "/native/interface/Virtual-Template/tunnel/mpls/traffic-eng/backup-bw/global-pool/bandwidth",
    "/native/interface/Virtual-Template/tunnel/mpls/traffic-eng/backup-bw/sub-pool/sub-pool-config/bandwidth",
    "/native/interface/Virtual-Template/tunnel/mpls/traffic-eng/backup-bw/sub-pool/sub-pool-config/class-type/bandwidth",
    "/native/interface/Virtual-Template/tunnel/mpls/traffic-eng/backup-bw/sub-pool/sub-pool-config/global-pool/bandwidth",
    "/native/interface/Virtual-Template/tunnel/mpls/traffic-eng/bandwidth/class-type",
    "/native/interface/Virtual-Template/tunnel/mpls/traffic-eng/bandwidth/sub-pool",
    "/native/interface/Virtual-Template/tunnel/mpls/traffic-eng/exp-bundle/member/Tunnel",
    "/native/interface/Virtual-Template/tunnel/mpls/traffic-eng/exp/exp-value",
    "/native/interface/Virtual-Template/tunnel/mpls/traffic-eng/load-share",
    "/native/interface/Virtual-Template/tunnel/mpls/traffic-eng/path-option/protect/explicit/bandwidth/sub-pool",
    "/native/interface/Virtual-Template/tunnel/mpls/traffic-eng/path-option/protect/explicit/identifier",
    "/native/interface/Virtual-Template/tunnel/mpls/traffic-eng/path-option/protect/list/bandwidth/sub-pool",
    "/native/interface/Virtual-Template/tunnel/mpls/traffic-eng/path-option/protect/list/identifier",
    "/native/interface/Virtual-Template/tunnel/mpls/traffic-eng/path-option/working/dynamic/bandwidth/sub-pool",
    "/native/interface/Virtual-Template/tunnel/mpls/traffic-eng/path-option/working/explicit/identifier",
    "/native/interface/Virtual-Template/tunnel/mpls/traffic-eng/path-selection/cost-limit",
    "/native/interface/Virtual-Template/tunnel/mpls/traffic-eng/path-selection/hop-limit",
    "/native/interface/Virtual-Template/tunnel/mpls/traffic-eng/path-selection/invalidation/value",
    "/native/interface/Virtual-Template/tunnel/mpls/traffic-eng/path-selection/metric",
    "/native/interface/Virtual-Template/tunnel/mpls/traffic-eng/path-selection/segment-routing/adjacency",
    "/native/interface/Virtual-Template/tunnel/mpls/traffic-eng/path-selection/tiebreaker",
    "/native/interface/Virtual-Template/tunnel/mpls/traffic-eng/priority/setup-priority",
    "/native/interface/Virtual-Template/tunnel/path-mtu-discovery/min-mtu",
    "/native/interface/Virtual-Template/tunnel/protection/dike/profile/local",
    "/native/interface/Virtual-Template/tunnel/protection/dike/profile/remote",
    "/native/interface/Virtual-Template/tunnel/protection/dike/profile/remote1/remote",
    "/native/interface/Virtual-Template/tunnel/protection/ipsec/local-address/CEM-ACR",
    "/native/interface/Virtual-Template/tunnel/protection/ipsec/local-address/Loopback",
    "/native/interface/Virtual-Template/tunnel/protection/ipsec/local-address/MFR",
    "/native/interface/Virtual-Template/tunnel/raw-packet-interface-config/CEM-ACR",
    "/native/interface/Virtual-Template/tunnel/raw-packet-interface-config/Loopback",
    "/native/interface/Virtual-Template/tunnel/raw-packet-interface-config/MFR",
    "/native/interface/Virtual-Template/tunnel/tos",
    "/native/interface/Virtual-Template/tunnel/ttl",
    "/native/interface/Virtual-Template/tunnel/udlr-config/receive-only/CEM-ACR",
    "/native/interface/Virtual-Template/tunnel/udlr-config/receive-only/Loopback",
    "/native/interface/Virtual-Template/tunnel/udlr-config/receive-only/MFR",
    "/native/interface/Virtual-Template/tunnel/udlr-config/send-only/CEM-ACR",
    "/native/interface/Virtual-Template/tunnel/udlr-config/send-only/Loopback",
    "/native/interface/Virtual-Template/tunnel/udlr-config/send-only/MFR",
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


SCOPE_SUBTREE = None  # v206 scope: interface-native subtrees (plan §1)

# Plan §1 (the v93 mechanism): the protocol subtrees arbitrate
# GO but are DEFERRED to their own later tranches — excluded
# here by subtree name, NOT via NO_GO (they are not NO-GO).
DEFERRED_SUBTREES = ("ospfv3", "isis", "ip", "ipv6")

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
                "/native/interface/Virtual-Template/"):
            continue
        if not _is_cand(f):
            continue
        transp = f["transp"]
        if transp in NO_GO or transp in seen:
            continue
        if f["transp"].split("/")[4] in DEFERRED_SUBTREES:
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
            "cls": f"vc_206_{len(out):03d}_{slug[:100]}",
            "transp": transp, "full": full, "chain": chain,
            "leaf": leaf, "type_text": f["type"], "vals": vals,
            "noun": transp[len("/native/"):],
            "key_target": key_target, "has_choice": has_choice,
            "eligible": (not key_target) and (not has_choice)
                        and not (vals["kind"] == "enum"
                                 and len(vals["train_valid"]) == 1)})
    assert len(out) == 60, len(out)
    assert sum(1 for c in out if c["eligible"]) == 32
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
        if name == "name" and isinstance(ctx.get("name"), int) \
                and a <= ctx["name"] <= b:
            # plan §2: integer-keyed lists (Virtual-Template name is
            # uint16 1..4095) take the context's integer name
            return ctx["name"]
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
def _iv_rec206(rid, cls, label, state, intended, violated, facts, revs,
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
                 "instance_file": (f"instances_v206/{inst_subdir}/"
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
def _srte_pair206(sr_id, te_id, template, variant, sentence, before,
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
                 "before_file": (f"instances_v206/{inst_subdir}/"
                                 f"{sr_id}-before.json"),
                 "after_file": (f"instances_v206/{inst_subdir}/"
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
                 "before_file": (f"instances_v206/{inst_subdir}/"
                                 f"{te_id}-before.json"),
                 "after_file": (f"instances_v206/{inst_subdir}/"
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
        return (f"vc_206_set_{tag}", variant,
                f"Set the {cls['noun']} from {old} to {new}. "
                f"Change nothing else.",
                before, after,
                [V4._edit(cls["transp"], "set", parent, {}, keys,
                          old=old, new=new)], cls["transp"])
    if op == "add":
        before = build_state(cls, None, ctx, omit=True)
        after = build_state(cls, new, ctx)
        return (f"vc_206_add_{tag}", variant,
                f"Configure the {cls['noun']} to {new}. "
                f"Change nothing else.",
                before, after,
                [V4._edit(cls["transp"], "set", parent, {}, keys,
                          new=new)], cls["transp"])
    before = build_state(cls, old, ctx)
    after = build_state(cls, None, ctx, omit=True)
    return (f"vc_206_unset_{tag}", variant,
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
    if not batch_guard("iv_virtualtemplate", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = []
    for cls in classes():
        for c, label, state, intended, violated in _iv_cases_train(cls):
            rid = f"V206-IV-{len(records) + 1:04d}"
            records.append(_iv_rec206(
                rid, c, label, state, intended, violated, facts, revs,
                f"iv206:{c['cls']}", "iv206", "template_instance_v206"))
    kept, drops = V4.validate4(records, "iv206")
    kept, n_dedup = dedupe(kept, all_prompts(
        exclude=PARTS / "iv_virtualtemplate.jsonl"))
    assert_train_clean(kept, "iv_virtualtemplate")
    assign_splits(kept, quota=26)
    write_part("iv_virtualtemplate", kept)
    return report("iv_virtualtemplate", {
        "generated": len(records), "yangson_drops": drops,
        "deduped": n_dedup, "final": len(kept),
        "verdicts": dict(Counter(
            r["fact"]["intended_verdict"] for r in kept)),
        "splits": dict(Counter(r["split"] for r in kept))})


def gen_srte(force: bool = False) -> dict:
    if not batch_guard("srte_virtualtemplate", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = []
    for template, variant, sentence, before, after, edits, edited in \
            _train_scenarios():
        sr, te = _srte_pair206(
            f"V206-SR-{len(records) + 1:04d}",
            f"V206-TE-{len(records) + 2:04d}",
            template, variant, sentence, before, after, edits,
            edited, facts, revs, "srte206",
            "template_instance_v206", "scen206")
        records += [sr, te]
    kept, drops = V4.validate4(records, "srte206",
                               applier=V4.apply_edit)
    kept, n_dedup = dedupe(kept, all_prompts(
        exclude=PARTS / "srte_virtualtemplate.jsonl"))
    assert_train_clean(kept, "srte_virtualtemplate")
    assign_splits(kept, quota=26)
    write_part("srte_virtualtemplate", kept)
    return report("srte_virtualtemplate", {
        "generated": len(records), "yangson_drops": drops,
        "deduped": n_dedup, "final": len(kept),
        "families": dict(Counter(r["family"] for r in kept)),
        "splits": dict(Counter(r["split"] for r in kept))})


# ------------------------------------------------------------ holdout-v206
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
            rid = f"V206-HIV-{len(iv_recs) + 1:03d}"
            r = _iv_rec206(rid, c, label, state, intended, violated,
                          facts, revs, f"hiv206:{c['cls']}",
                          "iv206_holdout",
                          "template_instance_v206_holdout")
            r["split"] = "held_out_v206"
            iv_recs.append(r)
    iv_kept, iv_drops = V4.validate4(iv_recs, "iv206_holdout")

    srte_recs = []
    for template, variant, sentence, before, after, edits, edited in \
            _holdout_scenarios():
        sr, te = _srte_pair206(
            f"V206-HSR-{len(srte_recs) + 1:03d}",
            f"V206-HTE-{len(srte_recs) + 2:03d}",
            template, variant, sentence, before, after, edits,
            edited, facts, revs, "srte206_holdout",
            "template_instance_v206_holdout", "hscen206")
        for r in (sr, te):
            r["split"] = "held_out_v206"
        srte_recs += [sr, te]
    srte_kept, srte_drops = V4.validate4(
        srte_recs, "srte206_holdout", applier=V4.apply_edit)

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
PART_NAMES = ("iv_virtualtemplate", "srte_virtualtemplate")


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v206 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v206]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v206 parts")
    train_add = sorted((r for r in all_v206 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v206 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v206_additions.jsonl", train_add),
                        ("dev_v206_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/home/hatch/workspace/goals/small-ai-model-for-networking/hidden_files/v206cov/{out_name}")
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
    # v92 added no files (probe-stopped tranche); v93-v205 follow
    for n in tuple(range(93, 206)):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before206.json")
    after = coverage(base_files + [CORPUS / "train_v206_additions.jsonl",
                                   CORPUS / "dev_v206_additions.jsonl"],
                     "after206.json")
    addendum = {
        "corpus": "v206 additions (tranche 203, DEPTH, IV + SR/TE, "
                  "/native/interface/Virtual-Template, interface-native subtrees "
                  "(60 interface-native GO classes of the 2026-12-10 v206 fresh probe; "
                  "166 protocol-subtree GO classes deferred (v93 pattern), 101 NO-GO excluded at plan time); "
                  "train/dev only; "
                  "benchmark v1, corpora v1-v205 and holdouts "
                  "v3-v205 frozen, untouched; no new combined file "
                  "— the v3 combined train remains the checkpoint)",
        "generator": "gen_corpus_v206.py",
        "plan": "yang-learn/CORPUS_V206_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V206_LOG.md",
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
        "held_out_v206": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v206.jsonl",
            "overlap": "zero prompts shared with any v1-v206 "
                       "train/dev file, holdout-v3..v205 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v206_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68248,
            "before_v206_raw": before["covered_strict_count"],
            "before_v206_normalized":
                before["covered_strict_normalized"],
            "with_v206_additions_raw": after["covered_strict_count"],
            "with_v206_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note": "not computed in this build (same as v4-v205): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "verdicts via yangson against the scoped "
                      "library (unmodified) for every IV/SR/TE "
                      "record; SR/TE additionally apply-checked "
                      "with the v4 transparent-path applier; every "
                      "batch independently verified by fresh "
                      "checker code (verify_v206_holdout.py, "
                      "verify_v206_iv.py, verify_v206_srte.py); all "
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
            "trees NO-GO (195 classes, RawMemberError). The v206 "
            "fresh probe of the Virtual-Template slice (327 "
            "candidates) found 226 GO / 101 NO-GO / 0 PRE_EXCLUDED "
            "with the unqualified-interface encoding "
            "(v206 plan section 1); the 101 NO-GO classes are excluded "
            "at plan time and the 60 interface-native GO classes are in scope "
            "(the 166 protocol-subtree GO classes — ospfv3 103, "
            "isis 42, ip 18, ipv6 3 — are deferred to their own later "
            "tranches, the v93 pattern). Extending the "
            "library requires re-validating all "
            "prior verdicts and was NOT done.",
            "VRF_DEF_MUST: static routes under ip/route/vrf "
            "require a full /native/vrf definition subtree to "
            "satisfy a cross-tree must; VRF route variants remain "
            "out of IV/SR/TE scope.",
            "NO_RENDERER: no deterministic CLI renderer exists "
            "for the new families, so PV was skipped for them. "
            "RS was also skipped in v206: Virtual-Template RS "
            "profiles are deferred to v207 (plan section 5)."]}
    (CORPUS / "manifest_v206_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v206": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "iv_virtualtemplate": gen_iv,
           "srte_virtualtemplate": gen_srte}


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
