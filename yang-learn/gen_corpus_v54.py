#!/usr/bin/env python3
"""Corpus v54 generator — DEPTH tranche 52 (RS, LISP unprobed-ground
profiles).

Plan: yang-learn/CORPUS_V54_PLAN.md. Corpus v1–v53 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v54/*.jsonl,
corpus/holdout_v54.jsonl, corpus/train_v54_additions.jsonl,
corpus/dev_v54_additions.jsonl, corpus/manifest_v54_addendum.json.

RS method is v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44/v46's,
unchanged: hand-authored deployment profiles (P143–P148 train,
P149/P150 holdout) embedded in the prompt; each rule is a
declarative predicate over LISP unprobed-ground leaves whose base
facts come ONLY from pyang (wide load, via
gen_corpus_v4.wide_facts). Source modules are resolved through
the transparent→full path index with a src_modules_any fallback
(the v45 _src_for pattern). Profile verdicts are computed by the
in-generator predicates and re-evaluated independently by
verify_v54_rs.py / verify_v54_holdout.py (fresh code that parses
the rule text and tested value(s) back out of each prompt).
Holdout-v54 (P149/P150) is generated BEFORE the train part and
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
PARTS = CORPUS / "parts_v54"
HOLDOUT_FILE = CORPUS / "holdout_v54.jsonl"

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v54_" not in p.name and p.name != "holdout_v54.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v54":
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
    """Holdout profiles P149/P150 never appear in train/dev."""
    for r in records:
        blob = r["prompt"] + r["completion"]
        for pid in ("P149", "P150"):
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


# ------------------------------------------------- LISP unprobed paths
# The 32 v53 §1 range classes chosen for RS (plan §1), transparent
# paths verbatim from CORPUS_V53_PLAN.md §1.
P_A = ("/native/router/lisp/default/instance-container/instance-list"
       "/default/service/ipv6/default/route-import/map-cache"
       "/maximum-prefix/number")
P_B = ("/native/router/lisp/instance-container/instance-list/service"
       "/ipv6/route-import/database/maximum-prefix/number")
P_C = ("/native/router/lisp/instance-container/instance-list"
       "/map-server/site-registration/warning-threshold")
P_D = ("/native/router/lisp/instance-container/instance-list"
       "/other-xtr-probe/period")
P_E = ("/native/router/lisp/instance-container/instance-list/service"
       "/ethernet/eid-table/vlan")
P_F = ("/native/router/lisp/instance-container/instance-list/service"
       "/ethernet/registration-history/limit")
P_G = ("/native/router/lisp/instance-container/instance-list/service"
       "/ethernet/site-registration/limit")
P_H = ("/native/router/lisp/instance-container/instance-list/service"
       "/ethernet/site-registration/warning-threshold")
P_I = ("/native/router/lisp/instance-container/instance-list/service"
       "/ipv4/alt/summary-route/route-tag")
P_J = ("/native/router/lisp/instance-container/instance-list/service"
       "/ipv4/registration-history/limit")
P_K = ("/native/router/lisp/instance-container/instance-list/service"
       "/ipv6/site-registration/limit")
P_L = ("/native/router/lisp/instance-container/instance-list/service"
       "/ipv6/site-registration/warning-threshold")
P_M = ("/native/router/lisp/locator-set/IPv4-interface"
       "/priority-and-weight/weight")
P_N = ("/native/router/lisp/locator-set/IPv6-interface"
       "/priority-and-weight/weight")
P_O = "/native/router/lisp/remote-locator-set/ipv4-address/instance-id"
P_P = "/native/router/lisp/remote-locator-set/ipv6-address/weight"
P_Q = "/native/router/lisp/service/ethernet/itr/nmr-ttl"
P_R = ("/native/router/lisp/service/ethernet/solicit-map-request"
       "/max-per-entry")
P_S = ("/native/router/lisp/service/ethernet/solicit-map-request"
       "/suppression-time")
P_T = "/native/router/lisp/service/ipv6/map-cache-persistent/interval"
P_U = "/native/router/lisp/service/ipv4/distance/away"
P_V = "/native/router/lisp/service/ipv6/distance/alt"
P_W = ("/native/router/lisp/service/ipv6/map-cache-limit"
       "/max-map-cache-entries")
P_X = ("/native/router/lisp/extranet/eid-record-provider/distance"
       "/extranet-policy")
P_Y = ("/native/router/lisp/site/eid-prefix/instance-id-cfg"
       "/route-tag-options/route-tag")
P_Z = "/native/router/lisp/service/ipv6/registration-history/limit"
P_AA = "/native/router/lisp/service/ipv4/distance/dyn-eid"
P_AB = "/native/router/lisp/service/ipv4/distance/publications"
P_AC = "/native/router/lisp/service/ipv6/distance/destinations-summary"
P_AD = ("/native/router/lisp/service/ipv6/solicit-map-request"
        "/suppression-time")
P_AE = ("/native/router/lisp/extranet/eid-record-subscriber"
        "/service-insertion/service-id")
P_AF = ("/native/router/lisp/service/ethernet/database-mapping/limit"
        "/warning-threshold")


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
    return [(f"LISP is configured with {noun_a} {a} and {noun_b} "
             f"{b} (scenario {i + 1}). Is that allowed?", a < b,
             f"profile {pid} rule ({ri}) requires the {noun_a} to "
             f"be below the {noun_b}; {a} "
             f"{'is below' if a < b else 'is not below'} {b}")
            for i, (a, b) in enumerate(pairs)]


A = ("The LISP default instance-container instance-list default "
     "service ipv6 default route-import map-cache maximum-prefix "
     "number")
B = ("The LISP instance-container instance-list service ipv6 "
     "route-import database maximum-prefix number")
C = ("The LISP instance-container instance-list map-server "
     "site-registration warning-threshold")
D = "The LISP instance-container instance-list other-xtr-probe period"
E = ("The LISP instance-container instance-list service ethernet "
     "eid-table vlan")
F = ("The LISP instance-container instance-list service ethernet "
     "registration-history limit")
G = ("The LISP instance-container instance-list service ethernet "
     "site-registration limit")
H = ("The LISP instance-container instance-list service ethernet "
     "site-registration warning-threshold")
I = ("The LISP instance-container instance-list service ipv4 alt "
     "summary-route route-tag")
J = ("The LISP instance-container instance-list service ipv4 "
     "registration-history limit")
K = ("The LISP instance-container instance-list service ipv6 "
     "site-registration limit")
L = ("The LISP instance-container instance-list service ipv6 "
     "site-registration warning-threshold")
M = "The LISP locator-set IPv4-interface priority-and-weight weight"
N = "The LISP locator-set IPv6-interface priority-and-weight weight"
O = "The LISP remote-locator-set ipv4-address instance-id"
Pp = "The LISP remote-locator-set ipv6-address weight"
Q = "The LISP service ethernet itr nmr-ttl"
R = "The LISP service ethernet solicit-map-request max-per-entry"
S = "The LISP service ethernet solicit-map-request suppression-time"
T = "The LISP service ipv6 map-cache-persistent interval"
U = "The LISP service ipv4 distance away"
V = "The LISP service ipv6 distance alt"
W = "The LISP service ipv6 map-cache-limit max-map-cache-entries"
X = "The LISP extranet eid-record-provider distance extranet-policy"
Y = ("The LISP site eid-prefix instance-id-cfg route-tag-options "
     "route-tag")
Z = "The LISP service ipv6 registration-history limit"
AA = "The LISP service ipv4 distance dyn-eid"
AB = "The LISP service ipv4 distance publications"
AC = "The LISP service ipv6 distance destinations-summary"
AD = "The LISP service ipv6 solicit-map-request suppression-time"
AE = ("The LISP extranet eid-record-subscriber service-insertion "
      "service-id")
AF = ("The LISP service ethernet database-mapping limit "
      "warning-threshold")


def _rs_profiles54():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P143", "lisp unprobed import standard", [
        _rule("LISP default instance-container instance-list default service ipv6 default route-import map-cache maximum-prefix number must not exceed 500000", P_A,
              _capq("P143", 1, A, [1,100,5000,100000,499999,500000,500001,1000000,4294967295,500000,250000,500000,750000,2,500001], 500000)),
        _rule("LISP instance-container instance-list service ipv6 route-import database maximum-prefix number must be at least 10000", P_B,
              _floorq("P143", 2, B, [1,100,1000,9999,10000,10001,50000,500000,4294967295,10000,10000,9999,10000,250000,5000], 10000)),
        _rule("LISP instance-container instance-list map-server site-registration warning-threshold must be at least 25", P_C,
              _floorq("P143", 3, C, [1,2,5,24,25,26,50,75,100,25,25,24,25,60,10], 25)),
        _rule("LISP instance-container instance-list other-xtr-probe period must not exceed 600", P_D,
              _capq("P143", 4, D, [5,10,60,300,599,600,601,720,900,600,450,600,800,6,601], 600)),
    ])
    prof("P144", "lisp unprobed ethernet standard", [
        _rule("LISP instance-container instance-list service ethernet eid-table vlan must not exceed 2000", P_E,
              _capq("P144", 1, E, [1,10,100,1000,1999,2000,2001,3000,4094,2000,1500,2000,2500,2,2001], 2000)),
        _rule("LISP instance-container instance-list service ethernet registration-history limit must be at least 5000", P_F,
              _floorq("P144", 2, F, [0,1,100,4999,5000,5001,10000,100000,1000000,5000,5000,4999,5000,50000,1000], 5000)),
        _rule("LISP instance-container instance-list service ethernet site-registration limit must not exceed 1000000", P_G,
              _capq("P144", 3, G, [1,100,1000,999999,1000000,1000001,5000000,100000000,4294967295,1000000,500000,1000000,2000000,2,1000001], 1000000)),
        _rule("LISP instance-container instance-list service ethernet site-registration warning-threshold must be at least 10", P_H,
              _floorq("P144", 4, H, [1,2,3,9,10,11,50,80,100,10,10,9,10,33,5], 10)),
    ])
    prof("P145", "lisp unprobed instance service standard", [
        _rule("LISP instance-container instance-list service ipv4 alt summary-route route-tag must not exceed 100000", P_I,
              _capq("P145", 1, I, [0,1,100,99999,100000,100001,1000000,4294967295,100000,50000,100000,200000,10,100001,777], 100000)),
        _rule("LISP instance-container instance-list service ipv4 registration-history limit must be a multiple of 5000", P_J,
              _multq("P145", 2, J, [0,5000,10000,50000,100000,1000000,1,4999,5001,12345,25000,5000,999999,75000,5002], 5000)),
        _rule("LISP instance-container instance-list service ipv6 site-registration limit must be at least 2000", P_K,
              _floorq("P145", 3, K, [1,10,100,1999,2000,2001,10000,1000000,4294967295,2000,2000,1999,2000,50000,1000], 2000)),
        _rule("LISP instance-container instance-list service ipv6 site-registration warning-threshold must not exceed 90", P_L,
              _capq("P145", 4, L, [1,2,5,50,89,90,91,95,100,90,75,90,99,3,91], 90)),
    ])
    prof("P146", "lisp unprobed locator standard", [
        _rule("LISP locator-set IPv4-interface priority-and-weight weight must not exceed 80", P_M,
              _capq("P146", 1, M, [0,1,5,50,79,80,81,90,95,100,80,40,80,99,81], 80)),
        _rule("LISP locator-set IPv6-interface priority-and-weight weight must be at least 20", P_N,
              _floorq("P146", 2, N, [0,1,2,19,20,21,50,75,100,20,20,19,20,60,10], 20)),
        _rule("LISP remote-locator-set ipv4-address instance-id must not exceed 1000000", P_O,
              _capq("P146", 3, O, [0,1,100,999999,1000000,1000001,5000000,16777214,1000000,500000,1000000,2000000,10,1000001,12345], 1000000)),
        _rule("LISP remote-locator-set ipv6-address weight must be at least 5", P_P,
              _floorq("P146", 4, Pp, [0,1,2,4,5,6,50,75,100,5,5,4,5,33,3], 5)),
    ])
    prof("P147", "lisp unprobed service standard", [
        _rule("LISP service ethernet itr nmr-ttl must be at least 60", P_Q,
              _floorq("P147", 1, Q, [1,5,10,59,60,61,300,600,900,60,60,59,60,450,30], 60)),
        _rule("LISP service ethernet solicit-map-request max-per-entry must not exceed 50", P_R,
              _capq("P147", 2, R, [1,2,5,10,49,50,51,75,100,50,25,50,60,3,51], 50)),
        _rule("LISP service ethernet solicit-map-request suppression-time must be a multiple of 60", P_S,
              _multq("P147", 3, S, [60,120,300,600,540,1,59,61,100,150,60,360,90,420,599], 60)),
        _rule("LISP service ipv6 map-cache-persistent interval must be at least 100", P_T,
              _floorq("P147", 4, T, [1,5,10,99,100,101,360,720,1440,100,100,99,100,1000,50], 100)),
    ])
    prof("P148", "lisp unprobed relation standard", [
        _rule("the LISP service ipv4 distance away must be below the LISP service ipv6 distance alt", [P_U, P_V],
              _pairq("P148", 1, "LISP service ipv4 distance away", "LISP service ipv6 distance alt",
                     [(1,255),(50,50),(25,10),(1,2),(10,10),(10,11),(11,10),(255,255),(5,90),(90,5),(30,60),(60,30),(1,50),(255,1),(45,46)])),
        _rule("LISP service ipv6 map-cache-limit max-map-cache-entries must not exceed 50000", P_W,
              _capq("P148", 2, W, [0,1,100,49999,50000,50001,75000,100000,50000,25000,50000,60000,10,50001,1234], 50000)),
        _rule("LISP extranet eid-record-provider distance extranet-policy must be at least 10", P_X,
              _floorq("P148", 3, X, [1,2,5,9,10,11,50,100,255,10,10,9,10,128,3], 10)),
        _rule("LISP site eid-prefix instance-id-cfg route-tag-options route-tag must be exactly 777", P_Y,
              _exactq("P148", 4, Y, [777,0,777,777,776,777,778,100000,777,77,777,100,777,777,5000], 777)),
    ])
    return P


def _rs_profiles_holdout():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P149", "lisp unprobed reserved standard", [
        _rule("LISP default instance-container instance-list default service ipv6 default route-import map-cache maximum-prefix number must be at least 2000", P_A,
              _floorq("P149", 1, A, [3,200,1500,1999,2001,3000,7000,20000,90000,2001,2001,1999,2001,40000,800], 2000)),
        _rule("LISP service ethernet database-mapping limit warning-threshold must be at least 30", P_AF,
              _floorq("P149", 2, AF, [1,2,5,29,30,31,50,75,100,30,30,29,30,60,10], 30)),
        _rule("LISP service ipv6 registration-history limit must not exceed 500000", P_Z,
              _capq("P149", 3, Z, [0,1,100,499999,500000,500001,750000,1000000,500000,250000,500000,600000,10,500001,999], 500000)),
        _rule("LISP service ipv4 distance dyn-eid must be at least 100", P_AA,
              _floorq("P149", 4, AA, [1,2,5,99,100,101,150,200,255,100,100,99,100,175,50], 100)),
    ])
    prof("P150", "lisp unprobed holdout relation standard", [
        _rule("the LISP service ipv4 distance publications must be below the LISP service ipv6 distance destinations-summary", [P_AB, P_AC],
              _pairq("P150", 1, "LISP service ipv4 distance publications", "LISP service ipv6 distance destinations-summary",
                     [(2,254),(60,60),(30,15),(3,4),(20,20),(20,21),(21,20),(254,254),(7,80),(80,7),(40,70),(70,40),(2,60),(254,2),(55,56)])),
        _rule("LISP service ipv6 solicit-map-request suppression-time must be at least 45", P_AD,
              _floorq("P150", 2, AD, [1,2,5,44,45,46,60,120,600,45,45,44,45,300,15], 45)),
        _rule("LISP locator-set IPv4-interface priority-and-weight weight must be at least 33", P_M,
              _floorq("P150", 3, M, [2,15,32,34,60,70,98,34,34,32,34,85,3,34,45], 33)),
        _rule("LISP extranet eid-record-subscriber service-insertion service-id must be exactly 3", P_AE,
              _exactq("P150", 4, AE, [3,1,3,3,2,3,4,8,3,5,3,6,3,3,7], 3)),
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
    if not batch_guard("rs_lisp_unprobed", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = _rs_records(_rs_profiles54(), "V54-RS", "rs54",
                          "template_instance_v54", facts, revs)
    records, n_dedup = dedupe(records, all_prompts(
        exclude=PARTS / "rs_lisp_unprobed.jsonl"))
    assert_train_clean(records, "rs_lisp_unprobed")
    assign_splits(records, quota=24)
    write_part("rs_lisp_unprobed", records)
    return report("rs_lisp_unprobed", {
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
    out = _rs_records(_rs_profiles_holdout(), "V54-HRS", "hrs54",
                      "template_instance_v54_holdout", facts, revs)
    for r in out:
        r["split"] = "held_out_v54"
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
PART_NAMES = ("rs_lisp_unprobed",)


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v54 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v54]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v54 parts")
    train_add = sorted((r for r in all_v54 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v54 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v54_additions.jsonl", train_add),
                        ("dev_v54_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/tmp/v54cov/{out_name}")
        cov_out.parent.mkdir(parents=True, exist_ok=True)
        cmd = [sys.executable, str(HERE / "v3_coverage.py"),
               "--cache", str(V4.COV_CACHE),
               "--files"] + [str(f) for f in files] + \
              ["--out", str(cov_out)]
        subprocess.run(cmd, check=True, capture_output=True,
                       text=True)
        return json.loads(cov_out.read_text())

    base_files = [CORPUS / "train_v3_combined.jsonl"]
    for n in range(4, 54):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before54.json")
    after = coverage(base_files + [CORPUS / "train_v54_additions.jsonl",
                                   CORPUS / "dev_v54_additions.jsonl"],
                     "after54.json")
    addendum = {
        "corpus":  "v54 additions (tranche 52, DEPTH, RS, LISP "
                   "unprobed-ground profiles P143-P148 only; train/dev "
                   "only; benchmark v1, corpora v1-v53 and holdouts "
                   "v3-v53 frozen, untouched; no new combined file "
                  "— the v3 combined train remains the checkpoint)",
        "generator": "gen_corpus_v54.py",
        "plan": "yang-learn/CORPUS_V54_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V54_LOG.md",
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
        "held_out_v54": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v54.jsonl",
            "overlap":  "zero prompts shared with any v1-v54 "
                        "train/dev file, holdout-v3..v53 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v54_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68248,
            "before_v54_raw": before["covered_strict_count"],
            "before_v54_normalized":
                before["covered_strict_normalized"],
            "with_v54_additions_raw": after["covered_strict_count"],
            "with_v54_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note":  "not computed in this build (same as v4-v53): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "RS verdicts via in-generator declarative "
                      "predicates over pyang facts (v3-v5, v23, "
                      "v25, v27, v29, v31, v33, v44, v46 method); every "
                      "batch independently verified by fresh "
                      "checker code (verify_v54_rs.py, "
                      "verify_v54_holdout.py) that re-evaluates "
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
    (CORPUS / "manifest_v54_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v54": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "rs_lisp_unprobed": gen_rs}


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
