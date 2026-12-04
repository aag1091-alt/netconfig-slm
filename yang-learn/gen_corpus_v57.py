#!/usr/bin/env python3
"""Corpus v57 generator — DEPTH tranche 57 (IV + SR/TE, router
OSPF rest-of-tree).

Plan: yang-learn/CORPUS_V57_PLAN.md. Corpus v1–v56 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v57/*.jsonl, corpus/instances_v57/,
corpus/holdout_v57.jsonl, corpus/train_v57_additions.jsonl,
corpus/dev_v57_additions.jsonl, corpus/manifest_v57_addendum.json.

Facts ONLY from pyang (wide load, via gen_corpus_v4.wide_facts);
verdicts ONLY from yangson against the scoped library
(scoped-library.json, unmodified — blocker B1 stands: BGP/RIP are
PM-only). Classes are derived at runtime from the wide facts with
the plan §1 filter (range/enumeration, no must/when, no union,
under /native/router/router-ospf/, minus the one class v4 already
gave SR/TE+RS depth (area/default-cost), minus the classes the
pre-generation probe arbitrated NO-GO); states are built by a
generic chain-driven builder (the v49/v53/v57 pattern, generalized
to qualify each node's JSON key iff its defining module differs
from its parent's). Intended labels yangson disagrees with are
DROPPED, never relabeled. Holdout-v57 reservations (plan §2) are
fixed in this file's constants and the holdout is generated BEFORE
train parts.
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
PARTS = CORPUS / "parts_v57"
INST = CORPUS / "instances_v57"
HOLDOUT_FILE = CORPUS / "holdout_v57.jsonl"
ROOT = V4.ROOT
MODEL = V4.MODEL
V4.INST = INST  # validate4 writes instance files under instances_v57

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v57_" not in p.name and p.name != "holdout_v57.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v57":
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
# Plan §2: train key-dummy contexts (process ids 1/2, SR/TE variant
# ids 1/2/1/3, area-id dummies 10.2.2.2 / 10.2.2.3); holdout
# context is NEW RES57 material — never in any train record.
TRAIN_CTX_A = {"pid": 1, "ip": "10.2.2.2", "name": "S-CORE"}
TRAIN_CTX_B = {"pid": 2, "ip": "10.2.2.2", "name": "S-CORE"}
VARIANT_CTXS = [
    {"pid": 1, "ip": "10.2.2.2", "name": "S-CORE"},
    {"pid": 2, "ip": "10.2.2.3", "name": "S-EDGE"},
    {"pid": 1, "ip": "10.2.2.2", "name": "S-CORE"},
    {"pid": 3, "ip": "10.2.2.3", "name": "S-EDGE"},
]
HOLDOUT_CTX = {"pid": 5700, "ip": "10.98.0.1", "name": "S-RES57"}
HOLDOUT_MARKERS = ("10.98.", '"id": 5700')


def assert_train_clean(records, where: str) -> None:
    for r in records:
        blob = r["prompt"] + r["completion"]
        for marker in HOLDOUT_MARKERS:
            if marker in blob:
                raise SystemExit(
                    f"{where}: record {r['id']} uses holdout "
                    f"marker {marker}")


# ------------------------------------------------------------ class table
# Plan §1 filter: wide facts under /native/router/router-ospf/
# (transparent form) with a range or enumeration type, no
# must/when, no union, minus the four classes v5 used, minus the
# 367 classes the 2026-12-04 pre-generation probe arbitrated
# NO-GO (NO_GO below, excluded at plan time). Chains come from
# the pyang wide load (GC.load_schema), never assumed.
V4_USED = {
    "/native/router/router-ospf/ospf/process-id/area/default-cost"}

NO_GO = {
    "/native/router/router-ospf/ospf/process-id-vrf/adjacency/stagger/max-adjacencies",
    "/native/router/router-ospf/ospf/process-id-vrf/area/default-cost",
    "/native/router/router-ospf/ospf/process-id-vrf/area/filter-list/in-out",
    "/native/router/router-ospf/ospf/process-id-vrf/area/ipv4-range/range/advertise-not-advertise",
    "/native/router/router-ospf/ospf/process-id-vrf/area/ipv4-range/range/cost",
    "/native/router/router-ospf/ospf/process-id-vrf/area/packet-size",
    "/native/router/router-ospf/ospf/process-id-vrf/area/sham-link/cost",
    "/native/router/router-ospf/ospf/process-id-vrf/area/sham-link/ttl-security/hops",
    "/native/router/router-ospf/ospf/process-id-vrf/area/virtual-link/authentication-key/auth-type",
    "/native/router/router-ospf/ospf/process-id-vrf/area/virtual-link/dead-interval/dead-interval-value",
    "/native/router/router-ospf/ospf/process-id-vrf/area/virtual-link/hello-interval/hello-interval-value",
    "/native/router/router-ospf/ospf/process-id-vrf/area/virtual-link/message-digest-key/id",
    "/native/router/router-ospf/ospf/process-id-vrf/area/virtual-link/message-digest-key/md5/auth-type",
    "/native/router/router-ospf/ospf/process-id-vrf/area/virtual-link/retransmit-interval/retransmit-interval-value",
    "/native/router/router-ospf/ospf/process-id-vrf/area/virtual-link/transmit-delay/transmit-delay-value",
    "/native/router/router-ospf/ospf/process-id-vrf/area/virtual-link/ttl-security/hops",
    "/native/router/router-ospf/ospf/process-id-vrf/auto-cost/reference-bandwidth",
    "/native/router/router-ospf/ospf/process-id-vrf/default-information/originate/metric",
    "/native/router/router-ospf/ospf/process-id-vrf/default-information/originate/metric-type",
    "/native/router/router-ospf/ospf/process-id-vrf/default-metric",
    "/native/router/router-ospf/ospf/process-id-vrf/distance/distance",
    "/native/router/router-ospf/ospf/process-id-vrf/distance/distance-ip-wildcard/distance",
    "/native/router/router-ospf/ospf/process-id-vrf/distance/ospf/external",
    "/native/router/router-ospf/ospf/process-id-vrf/distance/ospf/inter-area",
    "/native/router/router-ospf/ospf/process-id-vrf/distance/ospf/intra-area",
    "/native/router/router-ospf/ospf/process-id-vrf/distribute-list/access-list/access-list-in-interface/in",
    "/native/router/router-ospf/ospf/process-id-vrf/distribute-list/access-list/access-list-out-protocols/eigrp",
    "/native/router/router-ospf/ospf/process-id-vrf/distribute-list/access-list/access-list-out-protocols/nhrp",
    "/native/router/router-ospf/ospf/process-id-vrf/distribute-list/access-list/access-list-out-protocols/ospf/process-id",
    "/native/router/router-ospf/ospf/process-id-vrf/distribute-list/access-list/access-list-out-protocols/ospfv3",
    "/native/router/router-ospf/ospf/process-id-vrf/distribute-list/access-list/access-list-out-protocols/out",
    "/native/router/router-ospf/ospf/process-id-vrf/distribute-list/gateway/gateway-in-interface/in",
    "/native/router/router-ospf/ospf/process-id-vrf/distribute-list/prefix-list/prefix-list-in-interface/in",
    "/native/router/router-ospf/ospf/process-id-vrf/distribute-list/prefix-list/prefix-list-out-protocols/eigrp",
    "/native/router/router-ospf/ospf/process-id-vrf/distribute-list/prefix-list/prefix-list-out-protocols/nhrp",
    "/native/router/router-ospf/ospf/process-id-vrf/distribute-list/prefix-list/prefix-list-out-protocols/ospf/process-id",
    "/native/router/router-ospf/ospf/process-id-vrf/distribute-list/prefix-list/prefix-list-out-protocols/ospfv3",
    "/native/router/router-ospf/ospf/process-id-vrf/distribute-list/prefix-list/prefix-list-out-protocols/out",
    "/native/router/router-ospf/ospf/process-id-vrf/domain-id/ip-format-secondary/ip-secondary/secondary",
    "/native/router/router-ospf/ospf/process-id-vrf/domain-id/type/type-leaf",
    "/native/router/router-ospf/ospf/process-id-vrf/domain-tag",
    "/native/router/router-ospf/ospf/process-id-vrf/max-lsa/max-lsa-options/ignore-count",
    "/native/router/router-ospf/ospf/process-id-vrf/max-lsa/max-lsa-options/ignore-time",
    "/native/router/router-ospf/ospf/process-id-vrf/max-lsa/max-lsa-options/reset-time",
    "/native/router/router-ospf/ospf/process-id-vrf/max-lsa/number",
    "/native/router/router-ospf/ospf/process-id-vrf/max-lsa/threshold-value",
    "/native/router/router-ospf/ospf/process-id-vrf/max-metric/router-lsa/external-lsa/metric",
    "/native/router/router-ospf/ospf/process-id-vrf/max-metric/router-lsa/on-startup/time",
    "/native/router/router-ospf/ospf/process-id-vrf/max-metric/router-lsa/summary-lsa/metric",
    "/native/router/router-ospf/ospf/process-id-vrf/maximum-paths-config/max-paths",
    "/native/router/router-ospf/ospf/process-id-vrf/mpls/traffic-eng/interface/area",
    "/native/router/router-ospf/ospf/process-id-vrf/mpls/traffic-eng/mesh-group/id",
    "/native/router/router-ospf/ospf/process-id-vrf/neighbor/cost",
    "/native/router/router-ospf/ospf/process-id-vrf/neighbor/poll-interval",
    "/native/router/router-ospf/ospf/process-id-vrf/neighbor/priority",
    "/native/router/router-ospf/ospf/process-id-vrf/nsf/nsf-ietf/restart-interval",
    "/native/router/router-ospf/ospf/process-id-vrf/packet-size",
    "/native/router/router-ospf/ospf/process-id-vrf/priority",
    "/native/router/router-ospf/ospf/process-id-vrf/process-min-time/percent",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/application/metric",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/application/metric-type",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/application/tag",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/bgp/metric",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/bgp/metric-type",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/bgp/tag",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/connected/metric",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/connected/metric-type",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/connected/tag",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/eigrp/as",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/eigrp/metric",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/eigrp/metric-type",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/eigrp/tag",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/isis-area-tag/isis/metric",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/isis-area-tag/isis/metric-type",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/isis-area-tag/isis/routes",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/isis-area-tag/isis/tag",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/lisp/metric",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/lisp/metric-type",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/lisp/tag",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/maximum-prefix/maximum-prefix-count",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/maximum-prefix/threshold",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/mobile/metric",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/mobile/metric-type",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/mobile/tag",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/nat-route/metric",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/nat-route/metric-type",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/nat-route/tag",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/nhrp/metric",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/nhrp/metric-type",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/nhrp/process-id",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/nhrp/tag",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/odr/metric",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/odr/metric-type",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/odr/tag",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/omp/metric",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/omp/metric-type",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/omp/tag",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/ospf/match/external-1",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/ospf/match/external-2",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/ospf/match/nssa-external-1",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/ospf/match/nssa-external-2",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/ospf/metric",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/ospf/metric-type",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/ospf/process-id",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/ospf/tag",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/ospfv3/match/external-1",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/ospfv3/match/external-2",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/ospfv3/match/nssa-external-1",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/ospfv3/match/nssa-external-2",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/ospfv3/metric",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/ospfv3/metric-type",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/ospfv3/process-id",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/ospfv3/tag",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/rip/metric",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/rip/metric-type",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/rip/tag",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/static/metric",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/static/metric-type",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/static/tag",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/vrf/application/metric",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/vrf/application/metric-type",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/vrf/application/tag",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/vrf/bgp/metric",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/vrf/bgp/metric-type",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/vrf/bgp/tag",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/vrf/connected/metric",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/vrf/connected/metric-type",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/vrf/connected/tag",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/vrf/eigrp/as",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/vrf/eigrp/metric",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/vrf/eigrp/metric-type",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/vrf/eigrp/tag",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/vrf/ospf/match/external-1",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/vrf/ospf/match/external-2",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/vrf/ospf/match/nssa-external-1",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/vrf/ospf/match/nssa-external-2",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/vrf/ospf/metric",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/vrf/ospf/metric-type",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/vrf/ospf/process-id",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/vrf/ospf/tag",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/vrf/static/metric",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/vrf/static/metric-type",
    "/native/router/router-ospf/ospf/process-id-vrf/redistribute/vrf/static/tag",
    "/native/router/router-ospf/ospf/process-id-vrf/snmp/context/community/ro-rw",
    "/native/router/router-ospf/ospf/process-id-vrf/summary-address/nssa-only-tag/tag",
    "/native/router/router-ospf/ospf/process-id-vrf/timers/lsa/arrival",
    "/native/router/router-ospf/ospf/process-id-vrf/timers/nsf/flush",
    "/native/router/router-ospf/ospf/process-id-vrf/timers/nsf/wait",
    "/native/router/router-ospf/ospf/process-id-vrf/timers/pacing/flood",
    "/native/router/router-ospf/ospf/process-id-vrf/timers/pacing/lsa-group",
    "/native/router/router-ospf/ospf/process-id-vrf/timers/pacing/retransmission",
    "/native/router/router-ospf/ospf/process-id-vrf/timers/throttle/lsa/delay",
    "/native/router/router-ospf/ospf/process-id-vrf/timers/throttle/spf/delay",
    "/native/router/router-ospf/ospf/process-id-vrf/traffic-share/min",
    "/native/router/router-ospf/ospf/process-id-vrf/ttl-security/all-interfaces/hops",
    "/native/router/router-ospf/ospf/process-id/distribute-list/access-list/access-list-out-protocols/eigrp",
    "/native/router/router-ospf/ospf/process-id/distribute-list/access-list/access-list-out-protocols/nhrp",
    "/native/router/router-ospf/ospf/process-id/distribute-list/access-list/access-list-out-protocols/ospfv3",
    "/native/router/router-ospf/ospf/process-id/distribute-list/prefix-list/prefix-list-out-protocols/eigrp",
    "/native/router/router-ospf/ospf/process-id/distribute-list/prefix-list/prefix-list-out-protocols/nhrp",
    "/native/router/router-ospf/ospf/process-id/distribute-list/prefix-list/prefix-list-out-protocols/ospfv3",
    "/native/router/router-ospf/ospf/process-id/domain-id/ip-format-secondary/ip-secondary/secondary",
    "/native/router/router-ospf/ospf/process-id/redistribute/isis-area-tag/isis/metric",
    "/native/router/router-ospf/ospf/process-id/redistribute/isis-area-tag/isis/metric-type",
    "/native/router/router-ospf/ospf/process-id/redistribute/isis-area-tag/isis/routes",
    "/native/router/router-ospf/ospf/process-id/redistribute/isis-area-tag/isis/tag",
    "/native/router/router-ospf/ospf/process-id/redistribute/nat-route/metric",
    "/native/router/router-ospf/ospf/process-id/redistribute/nat-route/metric-type",
    "/native/router/router-ospf/ospf/process-id/redistribute/nat-route/tag",
    "/native/router/router-ospf/ospf/process-id/redistribute/omp/metric",
    "/native/router/router-ospf/ospf/process-id/redistribute/omp/metric-type",
    "/native/router/router-ospf/ospf/process-id/redistribute/omp/tag",
}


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
        if not full.startswith("/native/router/router-ospf/") and \
                not f["transp"].startswith("/native/router/router-ospf/"):
            continue
        if not f["transp"].startswith("/native/router/router-ospf/"):
            continue
        if not _is_cand(f):
            continue
        transp = f["transp"]
        if transp in V4_USED or transp in NO_GO or transp in seen:
            continue
        seen.add(transp)
        stmt = stmts.get(full)
        if stmt is None:
            raise SystemExit(f"no stmt for {full}")
        chain = _chain_of(stmt)
        leaf = f["leaf"]
        key_target = any(leaf in keys
                         for _, _, keys, _ in chain[:-1])
        has_choice = any(kw in ("choice", "case")
                         for kw, _, _, _ in chain)
        vals = _values_for(f)
        slug = re.sub(r"[^a-z0-9]+", "_",
                      transp[len("/native/router/router-ospf/"):].lower()
                      ).strip("_")
        out.append({
            "cls": f"ospf_57_{len(out):03d}_{slug[:60]}",
            "transp": transp, "full": full, "chain": chain,
            "leaf": leaf, "type_text": f["type"], "vals": vals,
            "noun": transp[len("/native/router/router-ospf/"):],
            "key_target": key_target, "has_choice": has_choice,
            "eligible": (not key_target) and (not has_choice)})
    assert len(out) == 165, len(out)
    assert sum(1 for c in out if c["eligible"]) == 140
    _CLASSES = out
    return out


def eligible_classes() -> list[dict]:
    return [c for c in classes() if c["eligible"]]


# ------------------------------------------------------------ OSPF states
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
    inner: dict = {} if omit else {chain[-1][1]: value}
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
def _iv_rec57(rid, cls, label, state, intended, violated, facts, revs,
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
                 "instance_file": (f"instances_v57/{inst_subdir}/"
                                   f"{rid}-inst.json"),
                 "path": cls["transp"]},
        "source": _src_for(cls["transp"], facts, revs),
        "validation": None,
        "_instance": state}


def _violated(cls, bad) -> str:
    if cls["vals"]["kind"] == "range":
        return (f"ospf {cls['noun']} is {cls['type_text']}; {bad} "
                f"is outside the range")
    return (f"ospf {cls['noun']} is {cls['type_text']}; '{bad}' "
            f"is not a member")


def _iv_cases(cls, bad_values, valid_values, ctx):
    cases = []
    for bad in bad_values:
        cases.append((cls,
                      f"OSPF process with {cls['noun']} {bad}",
                      build_state(cls, bad, ctx),
                      "invalid", _violated(cls, bad)))
    for good in valid_values:
        cases.append((cls,
                      f"OSPF process with {cls['noun']} {good}",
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
def _srte_pair57(sr_id, te_id, template, variant, sentence, before,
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
                 "before_file": (f"instances_v57/{inst_subdir}/"
                                 f"{sr_id}-before.json"),
                 "after_file": (f"instances_v57/{inst_subdir}/"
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
                 "before_file": (f"instances_v57/{inst_subdir}/"
                                 f"{te_id}-before.json"),
                 "after_file": (f"instances_v57/{inst_subdir}/"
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
        return (f"ospf_57_set_{tag}", variant,
                f"Set the OSPF {cls['noun']} from {old} to {new}. "
                f"Change nothing else.",
                before, after,
                [V4._edit(cls["transp"], "set", parent, {}, keys,
                          old=old, new=new)], cls["transp"])
    if op == "add":
        before = build_state(cls, None, ctx, omit=True)
        after = build_state(cls, new, ctx)
        return (f"ospf_57_add_{tag}", variant,
                f"Configure the OSPF {cls['noun']} to {new}. "
                f"Change nothing else.",
                before, after,
                [V4._edit(cls["transp"], "set", parent, {}, keys,
                          new=new)], cls["transp"])
    before = build_state(cls, old, ctx)
    after = build_state(cls, None, ctx, omit=True)
    return (f"ospf_57_unset_{tag}", variant,
            f"Remove the OSPF {cls['noun']} setting (currently "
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
    if not batch_guard("iv_router_ospf_rest", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = []
    for cls in classes():
        for c, label, state, intended, violated in _iv_cases_train(cls):
            rid = f"V57-IV-{len(records) + 1:04d}"
            records.append(_iv_rec57(
                rid, c, label, state, intended, violated, facts, revs,
                f"iv57:{c['cls']}", "iv57", "template_instance_v57"))
    kept, drops = V4.validate4(records, "iv57")
    kept, n_dedup = dedupe(kept, all_prompts(
        exclude=PARTS / "iv_router_ospf_rest.jsonl"))
    assert_train_clean(kept, "iv_router_ospf_rest")
    assign_splits(kept, quota=26)
    write_part("iv_router_ospf_rest", kept)
    return report("iv_router_ospf_rest", {
        "generated": len(records), "yangson_drops": drops,
        "deduped": n_dedup, "final": len(kept),
        "verdicts": dict(Counter(
            r["fact"]["intended_verdict"] for r in kept)),
        "splits": dict(Counter(r["split"] for r in kept))})


def gen_srte(force: bool = False) -> dict:
    if not batch_guard("srte_router_ospf_rest", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = []
    for template, variant, sentence, before, after, edits, edited in \
            _train_scenarios():
        sr, te = _srte_pair57(
            f"V57-SR-{len(records) + 1:04d}",
            f"V57-TE-{len(records) + 2:04d}",
            template, variant, sentence, before, after, edits,
            edited, facts, revs, "srte57",
            "template_instance_v57", "scen57")
        records += [sr, te]
    kept, drops = V4.validate4(records, "srte57",
                               applier=V4.apply_edit)
    kept, n_dedup = dedupe(kept, all_prompts(
        exclude=PARTS / "srte_router_ospf_rest.jsonl"))
    assert_train_clean(kept, "srte_router_ospf_rest")
    assign_splits(kept, quota=26)
    write_part("srte_router_ospf_rest", kept)
    return report("srte_router_ospf_rest", {
        "generated": len(records), "yangson_drops": drops,
        "deduped": n_dedup, "final": len(kept),
        "families": dict(Counter(r["family"] for r in kept)),
        "splits": dict(Counter(r["split"] for r in kept))})


# ------------------------------------------------------------ holdout-v57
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
            rid = f"V57-HIV-{len(iv_recs) + 1:03d}"
            r = _iv_rec57(rid, c, label, state, intended, violated,
                          facts, revs, f"hiv57:{c['cls']}",
                          "iv57_holdout",
                          "template_instance_v57_holdout")
            r["split"] = "held_out_v57"
            iv_recs.append(r)
    iv_kept, iv_drops = V4.validate4(iv_recs, "iv57_holdout")

    srte_recs = []
    for template, variant, sentence, before, after, edits, edited in \
            _holdout_scenarios():
        sr, te = _srte_pair57(
            f"V57-HSR-{len(srte_recs) + 1:03d}",
            f"V57-HTE-{len(srte_recs) + 2:03d}",
            template, variant, sentence, before, after, edits,
            edited, facts, revs, "srte57_holdout",
            "template_instance_v57_holdout", "hscen57")
        for r in (sr, te):
            r["split"] = "held_out_v57"
        srte_recs += [sr, te]
    srte_kept, srte_drops = V4.validate4(
        srte_recs, "srte57_holdout", applier=V4.apply_edit)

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
PART_NAMES = ("iv_router_ospf_rest", "srte_router_ospf_rest")


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v57 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v57]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v57 parts")
    train_add = sorted((r for r in all_v57 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v57 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v57_additions.jsonl", train_add),
                        ("dev_v57_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/tmp/v57cov/{out_name}")
        cov_out.parent.mkdir(parents=True, exist_ok=True)
        cmd = [sys.executable, str(HERE / "v3_coverage.py"),
               "--cache", str(V4.COV_CACHE),
               "--files"] + [str(f) for f in files] + \
              ["--out", str(cov_out)]
        subprocess.run(cmd, check=True, capture_output=True,
                       text=True)
        return json.loads(cov_out.read_text())

    base_files = [CORPUS / "train_v3_combined.jsonl"]
    for n in range(4, 57):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before57.json")
    after = coverage(base_files + [CORPUS / "train_v57_additions.jsonl",
                                   CORPUS / "dev_v57_additions.jsonl"],
                     "after57.json")
    addendum = {
        "corpus": "v57 additions (tranche 55, DEPTH, IV + SR/TE, "
                  "router OSPF rest-of-tree only; train/dev only; "
                  "benchmark v1, corpora v1-v56 and holdouts "
                  "v3-v56 frozen, untouched; no new combined file "
                  "— the v3 combined train remains the checkpoint)",
        "generator": "gen_corpus_v57.py",
        "plan": "yang-learn/CORPUS_V57_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V57_LOG.md",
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
        "held_out_v57": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v57.jsonl",
            "overlap": "zero prompts shared with any v1-v57 "
                       "train/dev file, holdout-v3..v56 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v57_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68248,
            "before_v57_raw": before["covered_strict_count"],
            "before_v57_normalized":
                before["covered_strict_normalized"],
            "with_v57_additions_raw": after["covered_strict_count"],
            "with_v57_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note": "not computed in this build (same as v4-v56): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "verdicts via yangson against the scoped "
                      "library (unmodified) for every IV/SR/TE "
                      "record; SR/TE additionally apply-checked "
                      "with the v4 transparent-path applier; every "
                      "batch independently verified by fresh "
                      "checker code (verify_v57_holdout.py, "
                      "verify_v57_iv.py, verify_v57_srte.py); all "
                      "additions prompt-deduped against every "
                      "earlier split, part and holdout",
        "blockers": [
            "B1: Cisco-IOS-XE-bgp (and Cisco-IOS-XE-rip) are "
            "absent from the scoped yangson library, so no "
            "BGP/RIP instance could be arbitrated; BGP/RIP remain "
            "PM-only. The same absence holds for "
            "Cisco-IOS-XE-eigrp, Cisco-IOS-XE-nhrp and "
            "Cisco-IOS-XE-ip (probed 2026-12-04 for v55: EIGRP / "
            "NHRP / ip-arp / ip-sla stay PM-only for instance "
            "depth). Extending the library requires "
            "re-validating all prior verdicts and was NOT done.",
            "VRF_DEF_MUST: static routes under ip/route/vrf "
            "require a full /native/vrf definition subtree to "
            "satisfy a cross-tree must; VRF route variants remain "
            "out of IV/SR/TE scope.",
            "NO_RENDERER: no deterministic CLI renderer exists "
            "for the new families, so PV was skipped for them. "
            "RS was also skipped in v57: OSPF rest-of-tree RS "
            "profiles are deferred to v58 (plan §5)."]}
    (CORPUS / "manifest_v57_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v57": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "iv_router_ospf_rest": gen_iv,
           "srte_router_ospf_rest": gen_srte}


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
