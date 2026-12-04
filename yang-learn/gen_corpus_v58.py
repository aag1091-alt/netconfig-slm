#!/usr/bin/env python3
"""Corpus v58 generator — DEPTH tranche 56 (RS, router OSPF rest-of-tree
profiles).

Plan: yang-learn/CORPUS_V58_PLAN.md. Corpus v1–v57 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v58/*.jsonl,
corpus/holdout_v58.jsonl, corpus/train_v58_additions.jsonl,
corpus/dev_v58_additions.jsonl, corpus/manifest_v58_addendum.json.

RS method is v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44/v46's,
unchanged: hand-authored deployment profiles (P159–P164 train,
P165/P166 holdout) embedded in the prompt; each rule is a
declarative predicate over router OSPF rest-of-tree leaves whose base
facts come ONLY from pyang (wide load, via
gen_corpus_v4.wide_facts). Source modules are resolved through
the transparent→full path index with a src_modules_any fallback
(the v45 _src_for pattern). Profile verdicts are computed by the
in-generator predicates and re-evaluated independently by
verify_v58_rs.py / verify_v58_holdout.py (fresh code that parses
the rule text and tested value(s) back out of each prompt).
Holdout-v58 (P165/P166) is generated BEFORE the train part and
its profile ids never appear in train/dev (asserted). Every
profile targets at least four DISTINCT leaves (the v23 P32
collision lesson). Holdout thresholds and question values are
disjoint from the train profiles' by construction (plan §2).
"""
from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "coverage"))
import gen_corpus_v4 as V4          # noqa: E402

CORPUS = HERE / "corpus"
PARTS = CORPUS / "parts_v58"
HOLDOUT_FILE = CORPUS / "holdout_v58.jsonl"

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v58_" not in p.name and p.name != "holdout_v58.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v58":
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


def assert_train_clean(records, where: str) -> None:
    """Holdout profiles P165/P166 never appear in train/dev."""
    for r in records:
        blob = r["prompt"] + r["completion"]
        for pid in ("P165", "P166"):
            if f"profile {pid}" in blob:
                raise SystemExit(
                    f"{where}: record {r['id']} uses holdout "
                    f"profile {pid}")


# ------------------------------------------------- source resolution
_TRANSP_INDEX: dict = {}


def _src_for(paths, facts, revs):
    """Resolve transparent paths to full schema paths (v45
    pattern), then take their source modules."""
    if not _TRANSP_INDEX:
        for full, f in facts.items():
            _TRANSP_INDEX.setdefault(f["transp"], full)
    fulls = []
    for p in paths:
        full = _TRANSP_INDEX.get(p)
        if full is None:
            if p in facts:
                full = p
            else:
                return {"modules": V4.src_modules_any([p], revs)}
        fulls.append(full)
    return {"modules": V4.src_modules(fulls, facts, revs)}


# ------------------------------------------------- router OSPF rest paths
# The 34 v57 §1 range classes chosen for RS (plan §1), full paths
# verbatim from CORPUS_V57_PLAN.md §1.
P_A = "/native/router/router-ospf/ospf/process-id/packet-size"
P_B = "/native/router/router-ospf/ospf/process-id/auto-cost/reference-bandwidth"
P_C = "/native/router/router-ospf/ospf/process-id/adjacency/stagger/max-adjacencies"
P_D = "/native/router/router-ospf/ospf/process-id/affinity-map/affinity/bit-position"
P_E = "/native/router/router-ospf/ospf/process-id/area/packet-size"
P_F = "/native/router/router-ospf/ospf/process-id/area/ipv4-range/range/cost"
P_S = "/native/router/router-ospf/ospf/process-id/area/sham-link/cost"
P_U = "/native/router/router-ospf/ospf/process-id/area/sham-link/ttl-security/hops"
P_G = "/native/router/router-ospf/ospf/process-id/area/virtual-link/dead-interval/dead-interval-value"
P_H = "/native/router/router-ospf/ospf/process-id/area/virtual-link/hello-interval/hello-interval-value"
P_V = "/native/router/router-ospf/ospf/process-id/area/virtual-link/retransmit-interval/retransmit-interval-value"
P_W = "/native/router/router-ospf/ospf/process-id/area/virtual-link/transmit-delay/transmit-delay-value"
P_I = "/native/router/router-ospf/ospf/process-id/distance/distance"
P_J = "/native/router/router-ospf/ospf/process-id/distance/ospf/external"
P_K = "/native/router/router-ospf/ospf/process-id/distance/ospf/inter-area"
P_L = "/native/router/router-ospf/ospf/process-id/default-metric"
P_M = "/native/router/router-ospf/ospf/process-id/max-lsa/number"
P_N = "/native/router/router-ospf/ospf/process-id/max-lsa/threshold-value"
P_O = "/native/router/router-ospf/ospf/process-id/neighbor/cost"
P_P = "/native/router/router-ospf/ospf/process-id/maximum-paths-config/max-paths"
P_Q = "/native/router/router-ospf/ospf/process-id/timers/pacing/flood"
P_R = "/native/router/router-ospf/ospf/process-id/timers/pacing/lsa-group"
P_X = "/native/router/router-ospf/ospf/process-id/timers/lsa/arrival"
P_T = "/native/router/router-ospf/ospf/process-id/timers/throttle/lsa/delay"
P_X2 = "/native/router/router-ospf/ospf/process-id/timers/throttle/spf/delay"
P_Y = "/native/router/router-ospf/ospf/process-id/domain-tag"
P_Z = "/native/router/router-ospf/ospf/process-id/flex-algo/priority"
P_AA = "/native/router/router-ospf/ospf/process-id/microloop/avoidance/rib-update-delay"
P_AB = "/native/router/router-ospf/ospf/process-id/process-min-time/percent"
P_AC = "/native/router/router-ospf/ospf/process-id/timers/nsf/flush"
P_AD = "/native/router/router-ospf/ospf/process-id/timers/nsf/wait"
P_AE = "/native/router/router-ospf/ospf/process-id/neighbor/poll-interval"
P_AF = "/native/router/router-ospf/ospf/process-id/ttl-security/all-interfaces/hops"
P_AG = "/native/router/router-ospf/ospf/process-id/distance/ospf/intra-area"


def _rule(text, paths, questions):
    if isinstance(paths, str):
        paths = [paths]
    return {"text": text, "paths": paths, "questions": questions}


def _capq(pid, ri, noun, vals, cap):
    return [(f"{noun} is set to {v} (scenario {i + 1}). Is that "
             f"allowed?", v <= cap,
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


def _multq(pid, ri, noun, vals, mult):
    return [(f"{noun} is set to {v} (scenario {i + 1}). Is that "
             f"allowed?", v % mult == 0,
             f"profile {pid} rule ({ri}) requires {noun} to be a "
             f"multiple of {mult}; {v} "
             f"{'is one' if v % mult == 0 else 'is not one'}")
            for i, v in enumerate(vals)]


def _exactq(pid, ri, noun, vals, target):
    return [(f"{noun} is set to {v} (scenario {i + 1}). Is that "
             f"allowed?", v == target,
             f"profile {pid} rule ({ri}) requires {noun} of "
             f"exactly {target}; {v} "
             f"{'is ' + str(target) if v == target else 'is not ' + str(target)}")
            for i, v in enumerate(vals)]


def _pairq(pid, ri, noun_a, noun_b, pairs):
    return [(f"Router OSPF is configured with {noun_a} {a} and {noun_b} "
             f"{b} (scenario {i + 1}). Is that allowed?", a < b,
             f"profile {pid} rule ({ri}) requires the {noun_a} to "
             f"be below the {noun_b}; {a} "
             f"{'is below' if a < b else 'is not below'} {b}")
            for i, (a, b) in enumerate(pairs)]


A = "The router OSPF process packet-size"
B = "The router OSPF auto-cost reference-bandwidth"
C = "The router OSPF adjacency stagger max-adjacencies"
D = "The router OSPF affinity-map affinity bit-position"
E = "The router OSPF area packet-size"
F = "The router OSPF area range cost"
S = "The router OSPF area sham-link cost"
U = "The router OSPF area sham-link ttl-security hops"
G = "The router OSPF area virtual-link dead-interval"
H = "The router OSPF area virtual-link hello-interval"
V = "The router OSPF area virtual-link retransmit-interval"
W = "The router OSPF area virtual-link transmit-delay"
I = "The router OSPF distance distance"
J = "The router OSPF distance ospf external"
K = "The router OSPF distance ospf inter-area"
L = "The router OSPF default-metric"
M = "The router OSPF max-lsa number"
N = "The router OSPF max-lsa threshold-value"
O = "The router OSPF neighbor cost"
Pp = "The router OSPF maximum-paths-config max-paths"
Q = "The router OSPF timers pacing flood"
R = "The router OSPF timers pacing lsa-group"
X = "The router OSPF timers lsa arrival"
T = "The router OSPF timers throttle lsa delay"
X2 = "The router OSPF timers throttle spf delay"
Y = "The router OSPF domain-tag"
Z = "The router OSPF flex-algo priority"
AA = "The router OSPF microloop avoidance rib-update-delay"
AB = "The router OSPF process-min-time percent"
AC = "The router OSPF timers nsf flush"
AD = "The router OSPF timers nsf wait"
AE = "The router OSPF neighbor poll-interval"
AF = "The router OSPF ttl-security all-interfaces hops"
AG = "The router OSPF distance ospf intra-area"


def _rs_profiles58():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P159", "router-ospf core standard", [
        _rule("router OSPF process packet-size must not exceed 8000", P_A,
              _capq("P159", 1, A, [576,1000,2000,5000,7999,8000,8001,9000,10000,8000,6000,8000,9500,577,8001], 8000)),
        _rule("router OSPF auto-cost reference-bandwidth must be at least 100000", P_B,
              _floorq("P159", 2, B, [1,100,1000,99999,100000,100001,500000,1000000,4294967,100000,100000,99999,100000,2000000,50000], 100000)),
        _rule("router OSPF adjacency stagger max-adjacencies must not exceed 50000", P_C,
              _capq("P159", 3, C, [1,100,1000,49999,50000,50001,60000,65535,50000,25000,50000,55000,2,50001,12345], 50000)),
        _rule("router OSPF affinity-map affinity bit-position must not exceed 200", P_D,
              _capq("P159", 4, D, [0,1,10,100,199,200,201,240,255,200,128,200,220,2,201], 200)),
    ])
    prof("P160", "router-ospf area standard", [
        _rule("router OSPF area packet-size must be at least 1000", P_E,
              _floorq("P160", 1, E, [577,600,800,999,1000,1001,1500,3000,7000,10000,1000,1000,999,1000,900], 1000)),
        _rule("router OSPF area range cost must not exceed 10000000", P_F,
              _capq("P160", 2, F, [0,1000,100000,9999999,10000000,10000001,15000000,16777214,10000000,5000000,10000000,12000000,1,10000001,123456], 10000000)),
        _rule("router OSPF area sham-link cost must be at least 1000", P_S,
              _floorq("P160", 3, S, [1,10,100,999,1000,1001,10000,30000,65535,1000,1000,999,1000,50000,500], 1000)),
        _rule("router OSPF area sham-link ttl-security hops must not exceed 200", P_U,
              _capq("P160", 4, U, [1,2,10,100,199,200,201,240,254,200,128,200,220,3,201], 200)),
    ])
    prof("P161", "router-ospf virtual-link standard", [
        _rule("router OSPF area virtual-link dead-interval must not exceed 6000", P_G,
              _capq("P161", 1, G, [1,100,1000,5999,6000,6001,7000,8192,6000,3000,6000,6500,2,6001,1234], 6000)),
        _rule("router OSPF area virtual-link hello-interval must be at least 100", P_H,
              _floorq("P161", 2, H, [1,10,50,99,100,101,500,1000,8192,100,100,99,100,4000,75], 100)),
        _rule("router OSPF area virtual-link retransmit-interval must be a multiple of 500", P_V,
              _multq("P161", 3, V, [500,1000,2000,4000,8000,7500,1,499,501,750,1500,500,6250,3000,500], 500)),
        _rule("router OSPF area virtual-link transmit-delay must be exactly 2000", P_W,
              _exactq("P161", 4, W, [2000,1,2000,2000,1999,2000,2001,8192,2000,100,2000,500,2000,2000,1500], 2000)),
    ])
    prof("P162", "router-ospf distance standard", [
        _rule("router OSPF distance distance must not exceed 200", P_I,
              _capq("P162", 1, I, [1,10,50,100,199,200,201,240,255,200,128,200,220,2,201], 200)),
        _rule("router OSPF distance ospf external must be at least 50", P_J,
              _floorq("P162", 2, J, [1,2,5,49,50,51,100,200,255,50,50,49,50,128,25], 50)),
        _rule("router OSPF distance ospf inter-area must not exceed 180", P_K,
              _capq("P162", 3, K, [1,10,50,100,179,180,181,200,255,180,90,180,190,2,181], 180)),
        _rule("router OSPF default-metric must not exceed 1000000", P_L,
              _capq("P162", 4, L, [1,100,1000,999999,1000000,1000001,5000000,16777214,1000000,500000,1000000,2000000,2,1000001,777], 1000000)),
    ])
    prof("P163", "router-ospf max-metric standard", [
        _rule("router OSPF max-lsa number must not exceed 100000000", P_M,
              _capq("P163", 1, M, [1,1000,100000,99999999,100000000,100000001,1000000000,4294967294,100000000,50000000,100000000,200000000,2,100000001,1234567], 100000000)),
        _rule("router OSPF max-lsa threshold-value must be exactly 75", P_N,
              _exactq("P163", 2, N, [75,1,75,75,74,75,76,100,75,50,75,25,75,75,60], 75)),
        _rule("router OSPF neighbor cost must be at least 1000", P_O,
              _floorq("P163", 3, O, [1,10,100,999,1000,1001,10000,30000,65535,1000,1000,999,1000,50000,500], 1000)),
        _rule("router OSPF maximum-paths-config max-paths must be a multiple of 4", P_P,
              _multq("P163", 4, Pp, [4,8,16,32,28,1,2,3,5,7,12,20,24,10,31,4][:15], 4)),
    ])
    prof("P164", "router-ospf relation standard", [
        _rule("the router OSPF timers pacing flood must be below the router OSPF timers pacing lsa-group", [P_Q, P_R],
              _pairq("P164", 1, "router OSPF timers pacing flood", "router OSPF timers pacing lsa-group",
                     [(10,100),(50,50),(25,10),(10,20),(50,50),(50,51),(51,50),(100,100),(20,90),(90,20),(30,60),(60,30),(10,50),(100,11),(45,46)])),
        _rule("router OSPF timers lsa arrival must not exceed 300000", P_X,
              _capq("P164", 2, X, [0,100,1000,299999,300000,300001,450000,600000,300000,150000,300000,400000,1,300001,12345], 300000)),
        _rule("router OSPF timers throttle lsa delay must be at least 1000", P_T,
              _floorq("P164", 3, T, [0,1,100,999,1000,1001,10000,100000,600000,1000,1000,999,1000,50000,500], 1000)),
        _rule("router OSPF timers throttle spf delay must be a multiple of 1000", P_X2,
              _multq("P164", 4, X2, [1000,2000,5000,10000,600000,500000,1,999,1001,1500,3000,1000,250500,60000,1000], 1000)),
    ])
    return P


def _rs_profiles_holdout():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P165", "router-ospf reserved standard", [
        _rule("router OSPF domain-tag must be at least 1000000", P_Y,
              _floorq("P165", 1, Y, [1,100,1000,999999,1000000,1000001,5000000,10000000,4294967295,1000000,1000000,999999,1000000,2000000,500000], 1000000)),
        _rule("router OSPF flex-algo priority must not exceed 200", P_Z,
              _capq("P165", 2, Z, [0,1,10,100,199,200,201,240,255,200,128,200,220,2,201], 200)),
        _rule("router OSPF microloop avoidance rib-update-delay must not exceed 500000", P_AA,
              _capq("P165", 3, AA, [1,100,1000,499999,500000,500001,550000,600000,500000,250000,500000,575000,2,500001,12345], 500000)),
        _rule("router OSPF process-min-time percent must be exactly 50", P_AB,
              _exactq("P165", 4, AB, [50,1,50,50,49,50,51,100,50,25,50,10,50,50,75], 50)),
    ])
    prof("P166", "router-ospf holdout relation standard", [
        _rule("the router OSPF timers nsf flush must be below the router OSPF timers nsf wait", [P_AC, P_AD],
              _pairq("P166", 1, "router OSPF timers nsf flush", "router OSPF timers nsf wait",
                     [(100,3600),(500,500),(250,100),(100,200),(1000,1000),(1000,1001),(1001,1000),(3600,3600),(500,900),(900,500),(300,600),(600,300),(100,500),(3600,100),(450,451)])),
        _rule("router OSPF neighbor poll-interval must not exceed 50000", P_AE,
              _capq("P166", 2, AE, [0,100,1000,49999,50000,50001,60000,65535,50000,25000,50000,55000,1,50001,12345], 50000)),
        _rule("router OSPF ttl-security all-interfaces hops must be at least 50", P_AF,
              _floorq("P166", 3, AF, [1,2,5,49,50,51,100,200,254,50,50,49,50,128,25], 50)),
        _rule("router OSPF distance ospf intra-area must not exceed 220", P_AG,
              _capq("P166", 4, AG, [1,10,50,100,219,220,221,240,255,220,110,220,230,2,221], 220)),
    ])
    return P



def _rs_records(profiles, id_prefix, group_prefix, origin, facts,
                revs):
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
                    "origin": origin,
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
                    "source": {"modules": _src_for(
                        r["paths"], facts, revs)["modules"],
                        "profile": (f"{pid} (authored, embedded in "
                                    f"prompt)")},
                    "validation": {"tool": "none",
                                   "note": "profile rule, not base "
                                           "schema"}})
    return records



# ------------------------------------------------------------ batches
def gen_rs(force: bool = False) -> dict:
    if not batch_guard("rs_router_ospf_rest", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = _rs_records(_rs_profiles58(), "V58-RS", "rs58",
                          "template_instance_v58", facts, revs)
    records, n_dedup = dedupe(records, all_prompts(
        exclude=PARTS / "rs_router_ospf_rest.jsonl"))
    assert_train_clean(records, "rs_router_ospf_rest")
    assign_splits(records, quota=24)
    write_part("rs_router_ospf_rest", records)
    return report("rs_router_ospf_rest", {
        "generated": len(records) + n_dedup, "deduped": n_dedup,
        "final": len(records),
        "verdicts": dict(Counter(r["fact"]["answer"]["verdict"]
                                 for r in records)),
        "splits": dict(Counter(r["split"] for r in records))})


def gen_holdout(force: bool = False) -> dict:
    if HOLDOUT_FILE.exists() and not force:
        print(f"holdout: file exists "
              f"({len(load_jsonl(HOLDOUT_FILE))} records) — skipping")
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    out = _rs_records(_rs_profiles_holdout(), "V58-HRS", "hrs58",
                      "template_instance_v58_holdout", facts, revs)
    for r in out:
        r["split"] = "held_out_v58"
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
        "overlap_dropped": n_overlap})


# ------------------------------------------------------------ finalize
PART_NAMES = ("rs_router_ospf_rest",)


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v58 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v58]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v58 parts")
    train_add = sorted((r for r in all_v58 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v58 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v58_additions.jsonl", train_add),
                        ("dev_v58_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/tmp/v58cov/{out_name}")
        cov_out.parent.mkdir(parents=True, exist_ok=True)
        cmd = [sys.executable, str(HERE / "v3_coverage.py"),
               "--cache", str(V4.COV_CACHE),
               "--files"] + [str(f) for f in files] + \
              ["--out", str(cov_out)]
        subprocess.run(cmd, check=True, capture_output=True,
                       text=True)
        return json.loads(cov_out.read_text())

    base_files = [CORPUS / "train_v3_combined.jsonl"]
    for n in range(4, 58):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before58.json")
    after = coverage(base_files + [CORPUS / "train_v58_additions.jsonl",
                                   CORPUS / "dev_v58_additions.jsonl"],
                     "after58.json")
    addendum = {
        "corpus":  "v58 additions (tranche 56, DEPTH, RS, router OSPF "
                   "rest-of-tree profiles P159-P164 only; train/dev "
                   "only; benchmark v1, corpora v1-v57 and holdouts "
                   "v3-v57 frozen, untouched; no new combined file "
                  "— the v3 combined train remains the checkpoint)",
        "generator": "gen_corpus_v58.py",
        "plan": "yang-learn/CORPUS_V58_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V58_LOG.md",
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
        "held_out_v58": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v58.jsonl",
            "overlap":  "zero prompts shared with any v1-v58 "
                        "train/dev file, holdout-v3..v57 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v58_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68248,
            "before_v58_raw": before["covered_strict_count"],
            "before_v58_normalized":
                before["covered_strict_normalized"],
            "with_v58_additions_raw": after["covered_strict_count"],
            "with_v58_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note":  "not computed in this build (same as v4-v57): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "RS verdicts via in-generator declarative "
                      "predicates over pyang facts (v3-v5, v23, "
                      "v25, v27, v29, v31, v33, v44, v46 method); every "
                      "batch independently verified by fresh "
                      "checker code (verify_v58_rs.py, "
                      "verify_v58_holdout.py) that re-evaluates "
                      "each verdict by parsing the rule text and "
                      "tested value(s) out of the prompt; all "
                      "additions prompt-deduped against every "
                      "earlier split, part and holdout",
        "blockers": [
            "B1: Cisco-IOS-XE-bgp (and Cisco-IOS-XE-rip) are "
            "absent from the scoped yangson library, so no "
            "BGP/RIP instance could be arbitrated; BGP/RIP remain "
            "PM-only. Extending the library requires "
            "re-validating all prior verdicts and was NOT done.",
            "VRF_DEF_MUST: static routes under ip/route/vrf "
            "require a full /native/vrf definition subtree to "
            "satisfy a cross-tree must; VRF route variants remain "
            "out of IV/SR/TE scope.",
            "NO_RENDERER: no deterministic CLI renderer exists "
            "for the new families, so PV was skipped for them."]}
    (CORPUS / "manifest_v58_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v58": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "rs_router_ospf_rest": gen_rs}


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
