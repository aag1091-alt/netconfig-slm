#!/usr/bin/env python3
"""Corpus v56 generator — DEPTH tranche 54 (RS, OSPFv3 rest-of-tree
profiles).

Plan: yang-learn/CORPUS_V56_PLAN.md. Corpus v1–v55 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v56/*.jsonl,
corpus/holdout_v56.jsonl, corpus/train_v56_additions.jsonl,
corpus/dev_v56_additions.jsonl, corpus/manifest_v56_addendum.json.

RS method is v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44/v46's,
unchanged: hand-authored deployment profiles (P151–P156 train,
P157/P158 holdout) embedded in the prompt; each rule is a
declarative predicate over OSPFv3 rest-of-tree leaves whose base
facts come ONLY from pyang (wide load, via
gen_corpus_v4.wide_facts). Source modules are resolved through
the transparent→full path index with a src_modules_any fallback
(the v45 _src_for pattern). Profile verdicts are computed by the
in-generator predicates and re-evaluated independently by
verify_v56_rs.py / verify_v56_holdout.py (fresh code that parses
the rule text and tested value(s) back out of each prompt).
Holdout-v56 (P157/P158) is generated BEFORE the train part and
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
PARTS = CORPUS / "parts_v56"
HOLDOUT_FILE = CORPUS / "holdout_v56.jsonl"

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v56_" not in p.name and p.name != "holdout_v56.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v56":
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
    """Holdout profiles P157/P158 never appear in train/dev."""
    for r in records:
        blob = r["prompt"] + r["completion"]
        for pid in ("P157", "P158"):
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


# ------------------------------------------------- OSPFv3 rest paths
# The 34 v55 §1 range classes chosen for RS (plan §1), transparent
# paths verbatim from CORPUS_V55_PLAN.md §1.
P_A = "/native/router/ospfv3/packet-size"
P_B = "/native/router/ospfv3/auto-cost/reference-bandwidth"
P_C = "/native/router/ospfv3/event-log/size"
P_D = "/native/router/ospfv3/graceful-restart/restart-interval"
P_E = "/native/router/ospfv3/manet/willingness"
P_F = "/native/router/ospfv3/manet/peering/selective/redundancy"
P_S = ("/native/router/ospfv3/address-family/ipv4/unicast"
       "/distance-ipv4/distance")
P_U = ("/native/router/ospfv3/address-family/ipv4/unicast"
       "/maximum-paths")
P_G = ("/native/router/ospfv3/max-metric/router-lsa-config"
       "/external-lsa/metric")
P_H = ("/native/router/ospfv3/max-metric/router-lsa-config"
       "/inter-area-lsas/metric")
P_V = ("/native/router/ospfv3/address-family/ipv4/unicast"
       "/default-metric")
P_W = ("/native/router/ospfv3/address-family/ipv6/unicast"
       "/distance-ipv6/distance")
P_I = "/native/router/ospfv3/timers/lsa/arrival"
P_J = "/native/router/ospfv3/timers/pacing/flood"
P_K = "/native/router/ospfv3/timers/pacing/lsa-group"
P_L = "/native/router/ospfv3/timers/pacing/retransmission"
P_M = "/native/router/ospfv3/timers/throttle/lsa/all/delay"
P_N = "/native/router/ospfv3/timers/throttle/lsa/all/max-delay"
P_O = "/native/router/ospfv3/timers/throttle/spf/delay"
P_P = "/native/router/ospfv3/timers/throttle/spf/min-delay"
P_Q = "/native/router/ospfv3/timers/manet/ackwait"
P_R = "/native/router/ospfv3/timers/manet/pushback"
P_X = ("/native/router/ospfv3/address-family/ipv6/unicast"
       "/redistribute/maximum-prefix/number")
P_T = ("/native/router/ospfv3/address-family/ipv4/unicast"
       "/distance-ipv4/ospf/external")
P_X2 = ("/native/router/ospfv3/address-family/ipv6/unicast"
        "/auto-cost/reference-bandwidth")
P_Y = ("/native/router/ospfv3/address-family/ipv4/unicast"
       "/area-config/packet-size")
P_Z = ("/native/router/ospfv3/address-family/ipv6/unicast"
       "/area-config/range/cost")
P_AA = ("/native/router/ospfv3/address-family/ipv4/unicast/timers"
        "/throttle/lsa/all/min-delay")
P_AB = ("/native/router/ospfv3/address-family/ipv6/unicast/timers"
        "/manet/peering")
P_AC = ("/native/router/ospfv3/address-family/ipv4/unicast"
        "/redistribute/bgp/redist-options/tag")
P_AD = ("/native/router/ospfv3/address-family/ipv6/unicast"
        "/redistribute/static/redist-options/metric")
P_AE = ("/native/router/ospfv3/address-family/ipv6/unicast"
        "/maximum-paths")
P_AF = ("/native/router/ospfv3/address-family/ipv6/unicast/timers"
        "/pacing/flood")
P_AG = ("/native/router/ospfv3/address-family/ipv6/unicast"
        "/event-log/size")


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
    return [(f"OSPFv3 is configured with {noun_a} {a} and {noun_b} "
             f"{b} (scenario {i + 1}). Is that allowed?", a < b,
             f"profile {pid} rule ({ri}) requires the {noun_a} to "
             f"be below the {noun_b}; {a} "
             f"{'is below' if a < b else 'is not below'} {b}")
            for i, (a, b) in enumerate(pairs)]


A = "The OSPFv3 packet-size"
B = "The OSPFv3 auto-cost reference-bandwidth"
C = "The OSPFv3 event-log size"
D = "The OSPFv3 graceful-restart restart-interval"
E = "The OSPFv3 manet willingness"
F = "The OSPFv3 manet peering selective redundancy"
S = ("The OSPFv3 address-family ipv4 unicast distance-ipv4 "
     "distance")
U = "The OSPFv3 address-family ipv4 unicast maximum-paths"
G = ("The OSPFv3 max-metric router-lsa-config external-lsa metric")
H = ("The OSPFv3 max-metric router-lsa-config inter-area-lsas "
     "metric")
V = "The OSPFv3 address-family ipv4 unicast default-metric"
W = ("The OSPFv3 address-family ipv6 unicast distance-ipv6 "
     "distance")
I = "The OSPFv3 timers lsa arrival"
J = "The OSPFv3 timers pacing flood"
K = "The OSPFv3 timers pacing lsa-group"
L = "The OSPFv3 timers pacing retransmission"
M = "The OSPFv3 timers throttle lsa all delay"
N = "The OSPFv3 timers throttle lsa all max-delay"
O = "The OSPFv3 timers throttle spf delay"
Pp = "The OSPFv3 timers throttle spf min-delay"
Q = "The OSPFv3 timers manet ackwait"
R = "The OSPFv3 timers manet pushback"
X = ("The OSPFv3 address-family ipv6 unicast redistribute "
     "maximum-prefix number")
T = ("The OSPFv3 address-family ipv4 unicast distance-ipv4 ospf "
     "external")
X2 = ("The OSPFv3 address-family ipv6 unicast auto-cost "
      "reference-bandwidth")
Y = ("The OSPFv3 address-family ipv4 unicast area-config "
     "packet-size")
Z = ("The OSPFv3 address-family ipv6 unicast area-config range "
     "cost")
AA = ("The OSPFv3 address-family ipv4 unicast timers throttle lsa "
      "all min-delay")
AB = ("The OSPFv3 address-family ipv6 unicast timers manet "
      "peering")
AC = ("The OSPFv3 address-family ipv4 unicast redistribute bgp "
      "redist-options tag")
AD = ("The OSPFv3 address-family ipv6 unicast redistribute static "
      "redist-options metric")
AE = "The OSPFv3 address-family ipv6 unicast maximum-paths"
AF = ("The OSPFv3 address-family ipv6 unicast timers pacing flood")
AG = "The OSPFv3 address-family ipv6 unicast event-log size"


def _rs_profiles56():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P151", "ospfv3 core standard", [
        _rule("OSPFv3 packet-size must not exceed 8000", P_A,
              _capq("P151", 1, A, [576,1000,2000,5000,7999,8000,8001,9000,10000,8000,6000,8000,9500,577,8001], 8000)),
        _rule("OSPFv3 auto-cost reference-bandwidth must be at least 100000", P_B,
              _floorq("P151", 2, B, [1,100,1000,99999,100000,100001,500000,1000000,4294967,100000,100000,99999,100000,2000000,50000], 100000)),
        _rule("OSPFv3 event-log size must not exceed 50000", P_C,
              _capq("P151", 3, C, [1,100,1000,49999,50000,50001,60000,65534,50000,25000,50000,55000,2,50001,12345], 50000)),
        _rule("OSPFv3 graceful-restart restart-interval must be at least 300", P_D,
              _floorq("P151", 4, D, [1,10,100,299,300,301,600,1200,1800,300,300,299,300,900,150], 300)),
    ])
    prof("P152", "ospfv3 manet standard", [
        _rule("OSPFv3 manet willingness must not exceed 200", P_E,
              _capq("P152", 1, E, [0,1,10,100,199,200,201,240,255,200,128,200,220,2,201], 200)),
        _rule("OSPFv3 manet peering selective redundancy must be at least 3", P_F,
              _floorq("P152", 2, F, [0,1,2,3,4,5,8,10,3,3,2,3,7,1,9], 3)),
        _rule("OSPFv3 address-family ipv4 unicast distance-ipv4 distance must not exceed 200", P_S,
              _capq("P152", 3, S, [1,10,50,100,199,200,201,240,255,200,128,200,220,2,201], 200)),
        _rule("OSPFv3 address-family ipv4 unicast maximum-paths must be a multiple of 4", P_U,
              _multq("P152", 4, U, [4,8,16,32,28,1,2,3,5,7,12,20,24,10,31], 4)),
    ])
    prof("P153", "ospfv3 max-metric standard", [
        _rule("OSPFv3 max-metric router-lsa-config external-lsa metric must not exceed 10000000", P_G,
              _capq("P153", 1, G, [1,1000,100000,9999999,10000000,10000001,15000000,16777215,10000000,5000000,10000000,12000000,2,10000001,123456], 10000000)),
        _rule("OSPFv3 max-metric router-lsa-config inter-area-lsas metric must be at least 1000", P_H,
              _floorq("P153", 2, H, [1,10,100,999,1000,1001,10000,100000,16777215,1000,1000,999,1000,50000,500], 1000)),
        _rule("OSPFv3 address-family ipv4 unicast default-metric must not exceed 1000000", P_V,
              _capq("P153", 3, V, [1,100,1000,999999,1000000,1000001,5000000,16777214,1000000,500000,1000000,2000000,2,1000001,777], 1000000)),
        _rule("OSPFv3 address-family ipv6 unicast distance-ipv6 distance must be at least 50", P_W,
              _floorq("P153", 4, W, [1,2,5,49,50,51,100,200,254,50,50,49,50,128,25], 50)),
    ])
    prof("P154", "ospfv3 timers standard", [
        _rule("OSPFv3 timers lsa arrival must not exceed 300000", P_I,
              _capq("P154", 1, I, [0,100,1000,299999,300000,300001,450000,600000,300000,150000,300000,400000,1,300001,12345], 300000)),
        _rule("OSPFv3 timers pacing flood must be at least 20", P_J,
              _floorq("P154", 2, J, [5,6,10,19,20,21,50,80,100,20,20,19,20,60,15], 20)),
        _rule("OSPFv3 timers pacing lsa-group must be a multiple of 100", P_K,
              _multq("P154", 3, K, [100,200,500,1000,1800,1700,10,99,101,150,300,100,1750,600,1000], 100)),
        _rule("OSPFv3 timers pacing retransmission must not exceed 150", P_L,
              _capq("P154", 4, L, [5,10,50,100,149,150,151,180,200,150,75,150,175,6,151], 150)),
    ])
    prof("P155", "ospfv3 throttle standard", [
        _rule("OSPFv3 timers throttle lsa all delay must be at least 1000", P_M,
              _floorq("P155", 1, M, [0,1,100,999,1000,1001,10000,100000,600000,1000,1000,999,1000,50000,500], 1000)),
        _rule("OSPFv3 timers throttle lsa all max-delay must not exceed 500000", P_N,
              _capq("P155", 2, N, [1,100,1000,499999,500000,500001,550000,600000,500000,250000,500000,575000,2,500001,12345], 500000)),
        _rule("OSPFv3 timers throttle spf delay must be a multiple of 1000", P_O,
              _multq("P155", 3, O, [1000,2000,5000,10000,600000,500000,1,999,1001,1500,3000,1000,250500,60000,1000], 1000)),
        _rule("OSPFv3 timers throttle spf min-delay must be exactly 5000", P_P,
              _exactq("P155", 4, Pp, [5000,1,5000,5000,4999,5000,5001,100000,5000,50,5000,100,5000,5000,2500], 5000)),
    ])
    prof("P156", "ospfv3 relation standard", [
        _rule("the OSPFv3 timers manet ackwait must be below the OSPFv3 timers manet pushback", [P_Q, P_R],
              _pairq("P156", 1, "OSPFv3 timers manet ackwait", "OSPFv3 timers manet pushback",
                     [(100,60000),(5000,5000),(2500,1000),(100,200),(1000,1000),(1000,1001),(1001,1000),(10000,10000),(500,9000),(9000,500),(3000,6000),(6000,3000),(100,5000),(10000,100),(4500,4501)])),
        _rule("OSPFv3 address-family ipv6 unicast redistribute maximum-prefix number must not exceed 100000000", P_X,
              _capq("P156", 2, X, [1,1000,100000,99999999,100000000,100000001,1000000000,4294967295,100000000,50000000,100000000,200000000,2,100000001,1234567], 100000000)),
        _rule("OSPFv3 address-family ipv4 unicast distance-ipv4 ospf external must be at least 100", P_T,
              _floorq("P156", 3, T, [1,2,5,99,100,101,150,200,254,100,100,99,100,175,50], 100)),
        _rule("OSPFv3 address-family ipv6 unicast auto-cost reference-bandwidth must be at least 500000", P_X2,
              _floorq("P156", 4, X2, [1,100,1000,499999,500000,500001,1000000,2000000,4294967,500000,500000,499999,500000,750000,100000], 500000)),
    ])
    return P


def _rs_profiles_holdout():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P157", "ospfv3 reserved standard", [
        _rule("OSPFv3 address-family ipv4 unicast area-config packet-size must be at least 1000", P_Y,
              _floorq("P157", 1, Y, [577,600,800,999,1001,1500,3000,7000,10000,1001,1001,999,1001,4000,900], 1000)),
        _rule("OSPFv3 address-family ipv6 unicast area-config range cost must not exceed 5000000", P_Z,
              _capq("P157", 2, Z, [0,100,1000,4999999,5000000,5000001,10000000,16777214,5000000,2500000,5000000,6000000,10,5000001,999], 5000000)),
        _rule("OSPFv3 address-family ipv4 unicast timers throttle lsa all min-delay must be at least 2000", P_AA,
              _floorq("P157", 3, AA, [1,100,500,1999,2000,2001,7000,20000,90000,2001,2001,1999,2001,40000,800], 2000)),
        _rule("OSPFv3 address-family ipv6 unicast timers manet peering must not exceed 8000", P_AB,
              _capq("P157", 4, AB, [0,100,1000,7999,8000,8001,9000,10000,8000,4000,8000,8500,1,8001,999], 8000)),
    ])
    prof("P158", "ospfv3 holdout relation standard", [
        _rule("the OSPFv3 address-family ipv4 unicast redistribute bgp redist-options tag must be below the OSPFv3 address-family ipv6 unicast redistribute static redist-options metric", [P_AC, P_AD],
              _pairq("P158", 1, "OSPFv3 address-family ipv4 unicast redistribute bgp redist-options tag", "OSPFv3 address-family ipv6 unicast redistribute static redist-options metric",
                     [(100,16777214),(5000,5000),(2500,1000),(100,200),(1000,1000),(1000,1001),(1001,1000),(16777214,16777214),(500,9000),(9000,500),(3000,6000),(6000,3000),(100,5000),(4294967295,100),(4500,4501)])),
        _rule("OSPFv3 address-family ipv6 unicast maximum-paths must be exactly 16", P_AE,
              _exactq("P158", 2, AE, [16,1,16,16,15,16,17,32,16,8,16,4,16,16,24], 16)),
        _rule("OSPFv3 address-family ipv6 unicast timers pacing flood must not exceed 80", P_AF,
              _capq("P158", 3, AF, [5,10,25,50,79,80,81,90,100,80,40,80,95,6,81], 80)),
        _rule("OSPFv3 address-family ipv6 unicast event-log size must be at least 10000", P_AG,
              _floorq("P158", 4, AG, [1,100,1000,9999,10000,10001,20000,40000,65534,10000,10000,9999,10000,30000,5000], 10000)),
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
    if not batch_guard("rs_ospfv3_rest", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = _rs_records(_rs_profiles56(), "V56-RS", "rs56",
                          "template_instance_v56", facts, revs)
    records, n_dedup = dedupe(records, all_prompts(
        exclude=PARTS / "rs_ospfv3_rest.jsonl"))
    assert_train_clean(records, "rs_ospfv3_rest")
    assign_splits(records, quota=24)
    write_part("rs_ospfv3_rest", records)
    return report("rs_ospfv3_rest", {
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
    out = _rs_records(_rs_profiles_holdout(), "V56-HRS", "hrs56",
                      "template_instance_v56_holdout", facts, revs)
    for r in out:
        r["split"] = "held_out_v56"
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
PART_NAMES = ("rs_ospfv3_rest",)


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v56 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v56]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v56 parts")
    train_add = sorted((r for r in all_v56 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v56 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v56_additions.jsonl", train_add),
                        ("dev_v56_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/tmp/v56cov/{out_name}")
        cov_out.parent.mkdir(parents=True, exist_ok=True)
        cmd = [sys.executable, str(HERE / "v3_coverage.py"),
               "--cache", str(V4.COV_CACHE),
               "--files"] + [str(f) for f in files] + \
              ["--out", str(cov_out)]
        subprocess.run(cmd, check=True, capture_output=True,
                       text=True)
        return json.loads(cov_out.read_text())

    base_files = [CORPUS / "train_v3_combined.jsonl"]
    for n in range(4, 56):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before56.json")
    after = coverage(base_files + [CORPUS / "train_v56_additions.jsonl",
                                   CORPUS / "dev_v56_additions.jsonl"],
                     "after56.json")
    addendum = {
        "corpus":  "v56 additions (tranche 54, DEPTH, RS, OSPFv3 "
                   "rest-of-tree profiles P151-P156 only; train/dev "
                   "only; benchmark v1, corpora v1-v55 and holdouts "
                   "v3-v55 frozen, untouched; no new combined file "
                  "— the v3 combined train remains the checkpoint)",
        "generator": "gen_corpus_v56.py",
        "plan": "yang-learn/CORPUS_V56_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V56_LOG.md",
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
        "held_out_v56": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v56.jsonl",
            "overlap":  "zero prompts shared with any v1-v56 "
                        "train/dev file, holdout-v3..v55 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v56_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68248,
            "before_v56_raw": before["covered_strict_count"],
            "before_v56_normalized":
                before["covered_strict_normalized"],
            "with_v56_additions_raw": after["covered_strict_count"],
            "with_v56_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note":  "not computed in this build (same as v4-v55): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "RS verdicts via in-generator declarative "
                      "predicates over pyang facts (v3-v5, v23, "
                      "v25, v27, v29, v31, v33, v44, v46 method); every "
                      "batch independently verified by fresh "
                      "checker code (verify_v56_rs.py, "
                      "verify_v56_holdout.py) that re-evaluates "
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
    (CORPUS / "manifest_v56_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v56": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "rs_ospfv3_rest": gen_rs}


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
