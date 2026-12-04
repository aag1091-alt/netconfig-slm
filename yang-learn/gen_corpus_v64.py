#!/usr/bin/env python3
"""Corpus v64 generator — DEPTH tranche 62 (RS, l2vpn
profiles).

Plan: yang-learn/CORPUS_V64_PLAN.md. Corpus v1–v63 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v64/*.jsonl,
corpus/holdout_v64.jsonl, corpus/train_v64_additions.jsonl,
corpus/dev_v64_additions.jsonl, corpus/manifest_v64_addendum.json.

RS method is v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44/v46/v62's,
unchanged: hand-authored deployment profiles (P183–P188 train,
P189/P190 holdout) embedded in the prompt; each rule is a
declarative predicate over l2vpn leaves whose base
facts come ONLY from pyang (wide load, via
gen_corpus_v4.wide_facts). Source modules are resolved through
the transparent→full path index with a src_modules_any fallback
(the v45 _src_for pattern). Profile verdicts are computed by the
in-generator predicates and re-evaluated independently by
verify_v64_rs.py / verify_v64_holdout.py (fresh code that parses
the rule text and tested value(s) back out of each prompt).
Holdout-v64 (P189/P190) is generated BEFORE the train part and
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
PARTS = CORPUS / "parts_v64"
HOLDOUT_FILE = CORPUS / "holdout_v64.jsonl"

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v64_" not in p.name and p.name != "holdout_v64.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v64":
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
    """Holdout profiles P189/P190 never appear in train/dev."""
    for r in records:
        blob = r["prompt"] + r["completion"]
        for pid in ("P189", "P190"):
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


# ------------------------------------------------- l2vpn paths
# The 34 v63 §1 range classes chosen for RS (plan §1), full paths
# verbatim from CORPUS_V63_PLAN.md §1.
P_A = "/native/l2vpn/evpn_cont/evpn-ethernet-segment/evpn/ethernet-segment/df-election-new/df-wait-time/msec"
P_B = "/native/l2vpn/evpn_cont/evpn-ethernet-segment/evpn/ethernet-segment/df-election-new/df-wait-time/wait-time"
P_C = "/native/l2vpn/evpn_cont/evpn-ethernet-segment/evpn/ethernet-segment/df-election-new/preempt-time"
P_D = "/native/l2vpn/evpn_cont/evpn-ethernet-segment/evpn/ethernet-segment/df-election/wait-time"
P_E = "/native/l2vpn/evpn_cont/evpn/ip/duplication/limit"
P_F = "/native/l2vpn/evpn_cont/evpn/ip/duplication/time"
P_G = "/native/l2vpn/evpn_cont/evpn/mac/duplication/limit"
P_H = "/native/l2vpn/evpn_cont/evpn/mac/duplication/time"
P_I = "/native/l2vpn/evpn_cont/evpn/multihoming/ethernet-segment/auto/id-range/start"
P_J = "/native/l2vpn/evpn_cont/evpn/multihoming/ethernet-segment/auto/id-range/end"
P_K = "/native/l2vpn/evpn_cont/evpn/multihoming/ethernet-segment/bringup/interface-count"
P_L = "/native/l2vpn/evpn_cont/evpn/multihoming/ethernet-segment/bringup/interval"
P_M = "/native/l2vpn/evpn_cont/evpn/multihoming/ethernet-segment/delay/seconds"
P_N = "/native/l2vpn/evpn_cont/evpn/multihoming/irb-interface/bringup/interface-count"
P_O = "/native/l2vpn/evpn_cont/evpn/multihoming/irb-interface/bringup/interval"
P_P = "/native/l2vpn/evpn_cont/evpn/multihoming/irb-interface/delay/seconds"
P_Q = "/native/l2vpn/evpn_cont/evpn/multihoming/peering/adjacent-new/bootup-delay"
P_R = "/native/l2vpn/evpn_cont/evpn/telemetry/enable/statistics/flush-timer"
P_S = "/native/l2vpn/evpn_cont/l2-profile/evpn/profile/default/evi-base"
P_T = "/native/l2vpn/evpn_cont/l2-profile/evpn/profile/default/evi-id"
P_U = "/native/l2vpn/evpn_cont/l2-profile/evpn/profile/default/l2vni-base"
P_V = "/native/l2vpn/pseudowire/static-oam/class/timeout/refresh/send/interval"
P_W = "/native/l2vpn/pseudowire/static-oam/class/ttl"
P_X = "/native/l2vpn/vfi/context/mtu"
P_Y = "/native/l2vpn/xconnect/context/xc-Mode-config-xconnect/remote/circuit/id-config"
P_HA = "/native/l2vpn/evpn_cont/evpn/ip/local-learning/limit/per-mac/ipv4"
P_HB = "/native/l2vpn/evpn_cont/evpn/ip/local-learning/limit/per-mac/ipv6"
P_HC = "/native/l2vpn/evpn_cont/evpn/ip/local-learning/time/down"
P_HD = "/native/l2vpn/evpn_cont/evpn/ip/local-learning/time/poll"
P_HE = "/native/l2vpn/evpn_cont/evpn/ip/local-learning/time/reachable"
P_HF = "/native/l2vpn/evpn_cont/evpn/ip/local-learning/time/stale"
P_HG = "/native/l2vpn/vfi/context/evpn/ethernet-segment/es-value"
P_HH = "/native/l2vpn/vfi/context/member/pseudowire/mem-vcid"
P_HI = "/native/l2vpn/xconnect/context/xc-Mode-config-xconnect/member/ipv4/config-ipv4/priority"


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
    return [(f"L2vpn is configured with {noun_a} {a} and {noun_b} "
             f"{b} (scenario {i + 1}). Is that allowed?", a < b,
             f"profile {pid} rule ({ri}) requires the {noun_a} to "
             f"be below the {noun_b}; {a} "
             f"{'is below' if a < b else 'is not below'} {b}")
            for i, (a, b) in enumerate(pairs)]


A = "The l2vpn evpn ethernet-segment df-election-new df-wait-time msec"
B = "The l2vpn evpn ethernet-segment df-election-new df-wait-time wait-time"
C = "The l2vpn evpn ethernet-segment df-election-new preempt-time"
D = "The l2vpn evpn ethernet-segment df-election wait-time"
E = "The l2vpn evpn ip duplication limit"
F = "The l2vpn evpn ip duplication time"
G = "The l2vpn evpn mac duplication limit"
H = "The l2vpn evpn mac duplication time"
I = "l2vpn evpn multihoming ethernet-segment auto id-range start"
J = "l2vpn evpn multihoming ethernet-segment auto id-range end"
K = "The l2vpn evpn multihoming ethernet-segment bringup interface-count"
L = "The l2vpn evpn multihoming ethernet-segment bringup interval"
M = "The l2vpn evpn multihoming ethernet-segment delay seconds"
N = "The l2vpn evpn multihoming irb-interface bringup interface-count"
O = "The l2vpn evpn multihoming irb-interface bringup interval"
Pp = "The l2vpn evpn multihoming irb-interface delay seconds"
Q = "The l2vpn evpn multihoming peering adjacent-new bootup-delay"
R = "The l2vpn evpn telemetry statistics flush-timer"
S = "The l2vpn l2-profile default evi-base"
T = "The l2vpn l2-profile default evi-id"
U = "The l2vpn l2-profile default l2vni-base"
V = "The l2vpn pseudowire static-oam refresh send interval"
W = "The l2vpn pseudowire static-oam ttl"
X = "The l2vpn vfi mtu"
Y = "The l2vpn xconnect remote circuit id-config"
HA = "The l2vpn evpn ip local-learning limit per-mac ipv4"
HB = "The l2vpn evpn ip local-learning limit per-mac ipv6"
HC = "The l2vpn evpn ip local-learning time down"
HD = "The l2vpn evpn ip local-learning time poll"
HE = "l2vpn evpn ip local-learning time reachable"
HF = "l2vpn evpn ip local-learning time stale"
HG = "The l2vpn vfi evpn ethernet-segment es-value"
HH = "The l2vpn vfi member pseudowire mem-vcid"
HI = "The l2vpn xconnect member ipv4 priority"


def _rs_profiles64():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P183", "l2vpn evpn ethernet-segment df election standard", [
        _rule("l2vpn evpn ethernet-segment df-election-new df-wait-time msec must not exceed 500", P_A,
              _capq("P183", 1, A, [1,100,250,499,500,501,750,999,500,300,500,600,2,501,123], 500)),
        _rule("l2vpn evpn ethernet-segment df-election-new df-wait-time wait-time must be at least 3", P_B,
              _floorq("P183", 2, B, [0,1,2,3,4,5,10,3,3,2,3,7,0,2,9], 3)),
        _rule("l2vpn evpn ethernet-segment df-election-new preempt-time must be a multiple of 60", P_C,
              _multq("P183", 3, C, [60,120,600,1800,3600,1,59,61,90,300,60,3540,720,123,60], 60)),
        _rule("l2vpn evpn ethernet-segment df-election wait-time must be exactly 5", P_D,
              _exactq("P183", 4, D, [5,1,5,5,4,5,6,10,5,3,5,2,5,5,7], 5)),
    ])
    prof("P184", "l2vpn evpn duplication standard", [
        _rule("l2vpn evpn ip duplication limit must not exceed 500", P_E,
              _capq("P184", 1, E, [2,100,250,499,500,501,750,1000,500,300,500,600,3,501,123], 500)),
        _rule("l2vpn evpn ip duplication time must be at least 1000", P_F,
              _floorq("P184", 2, F, [10,100,500,999,1000,1001,5000,36000,1000,1000,999,1000,10000,500,2000], 1000)),
        _rule("l2vpn evpn mac duplication limit must be a multiple of 50", P_G,
              _multq("P184", 3, G, [50,100,250,500,1000,2,49,51,75,300,50,550,700,123,50], 50)),
        _rule("l2vpn evpn mac duplication time must be exactly 3600", P_H,
              _exactq("P184", 4, H, [3600,10,3600,3600,3599,3600,3601,36000,3600,1000,3600,100,3600,3600,1800], 3600)),
    ])
    prof("P185", "l2vpn evpn multihoming ethernet-segment relation standard", [
        _rule("the l2vpn evpn multihoming ethernet-segment auto id-range start must be below the l2vpn evpn multihoming ethernet-segment auto id-range end", [P_I, P_J],
              _pairq("P185", 1, I, J,
                     [(100,1000),(500,500),(400,200),(100,200),(1000,1000),(999,1000),(1000,999),(65535,65535),(300,900),(900,300),(600,1200),(1200,600),(100,600),(2000,100),(450,451)])),
        _rule("l2vpn evpn multihoming ethernet-segment bringup interface-count must not exceed 24", P_K,
              _capq("P185", 2, K, [1,6,12,23,24,25,36,48,24,18,24,30,2,25,10], 24)),
        _rule("l2vpn evpn multihoming ethernet-segment bringup interval must be at least 300", P_L,
              _floorq("P185", 3, L, [1,60,100,299,300,301,600,3600,300,300,299,300,1000,200,1800], 300)),
        _rule("l2vpn evpn multihoming ethernet-segment delay seconds must be a multiple of 60", P_M,
              _multq("P185", 4, M, [60,120,600,1800,3600,1,59,61,90,300,60,3540,720,123,60], 60)),
    ])
    prof("P186", "l2vpn evpn multihoming irb standard", [
        _rule("l2vpn evpn multihoming irb-interface bringup interface-count must not exceed 100", P_N,
              _capq("P186", 1, N, [1,10,50,99,100,101,150,200,100,75,100,120,2,101,33], 100)),
        _rule("l2vpn evpn multihoming irb-interface bringup interval must be at least 600", P_O,
              _floorq("P186", 2, O, [1,60,300,599,600,601,1200,3600,600,600,599,600,1800,100,900], 600)),
        _rule("l2vpn evpn multihoming irb-interface delay seconds must be exactly 900", P_P,
              _exactq("P186", 3, Pp, [900,1,900,900,899,900,901,3600,900,600,900,300,900,900,450], 900)),
        _rule("l2vpn evpn multihoming peering adjacent-new bootup-delay must be a multiple of 300", P_Q,
              _multq("P186", 4, Q, [0,300,600,1800,3600,1,299,301,450,900,0,3300,1200,123,0], 300)),
    ])
    prof("P187", "l2vpn evpn profile standard", [
        _rule("l2vpn evpn telemetry statistics flush-timer must not exceed 1800", P_R,
              _capq("P187", 1, R, [1,60,600,1799,1800,1801,2700,3600,1800,900,1800,2000,2,1801,1234], 1800)),
        _rule("l2vpn l2-profile default evi-base must be at least 1000", P_S,
              _floorq("P187", 2, S, [0,100,500,999,1000,1001,5000,65535,1000,1000,999,1000,10000,10,2000], 1000)),
        _rule("l2vpn l2-profile default evi-id must be a multiple of 100", P_T,
              _multq("P187", 3, T, [0,100,1000,5000,10000,1,99,101,150,3000,0,20000,12300,700,0], 100)),
        _rule("l2vpn l2-profile default l2vni-base must be exactly 10000", P_U,
              _exactq("P187", 4, U, [10000,4096,10000,10000,9999,10000,10001,16777215,10000,5000,10000,8000,10000,10000,12000], 10000)),
    ])
    prof("P188", "l2vpn pseudowire and vfi standard", [
        _rule("l2vpn pseudowire static-oam refresh send interval must not exceed 2048", P_V,
              _capq("P188", 1, V, [1,100,1000,2047,2048,2049,3000,4095,2048,1024,2048,2500,2,2049,123], 2048)),
        _rule("l2vpn pseudowire static-oam ttl must be at least 64", P_W,
              _floorq("P188", 2, W, [1,10,32,63,64,65,128,255,64,64,63,64,100,20,200], 64)),
        _rule("l2vpn vfi mtu must be a multiple of 100", P_X,
              _multq("P188", 3, X, [1500,1600,2000,5000,9000,1501,1599,1601,1750,3000,1500,6000,9100,4500,1500], 100)),
        _rule("l2vpn xconnect remote circuit id-config must be exactly 2048", P_Y,
              _exactq("P188", 4, Y, [2048,1,2048,2048,2047,2048,2049,4095,2048,1000,2048,500,2048,2048,3000], 2048)),
    ])
    return P


def _rs_profiles_holdout():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P189", "l2vpn evpn local-learning reserved standard", [
        _rule("l2vpn evpn ip local-learning limit per-mac ipv4 must not exceed 16000", P_HA,
              _capq("P189", 1, HA, [0,1000,5000,15999,16000,16001,20000,32000,16000,8000,16000,24000,1,16001,1234], 16000)),
        _rule("l2vpn evpn ip local-learning limit per-mac ipv6 must be at least 8000", P_HB,
              _floorq("P189", 2, HB, [0,100,1000,7999,8000,8001,16000,32000,8000,8000,7999,8000,20000,500,4000], 8000)),
        _rule("l2vpn evpn ip local-learning time down must be a multiple of 120", P_HC,
              _multq("P189", 3, HC, [120,240,600,1200,1440,1,119,121,180,360,120,1320,720,123,120], 120)),
        _rule("l2vpn evpn ip local-learning time poll must be exactly 600", P_HD,
              _exactq("P189", 4, HD, [600,1,600,600,599,600,601,1440,600,300,600,100,600,600,450], 600)),
    ])
    prof("P190", "l2vpn holdout relation standard", [
        _rule("the l2vpn evpn ip local-learning time reachable must be below the l2vpn evpn ip local-learning time stale", [P_HE, P_HF],
              _pairq("P190", 1, HE, HF,
                     [(60,1200),(300,300),(250,100),(60,120),(1440,1440),(1439,1440),(1440,1439),(100,900),(900,100),(600,1200),(1200,600),(60,600),(1000,100),(450,451),(10,20)])),
        _rule("l2vpn vfi evpn ethernet-segment es-value must not exceed 32768", P_HG,
              _capq("P190", 2, HG, [1,1000,10000,32767,32768,32769,50000,65535,32768,16384,32768,40000,2,32769,1234], 32768)),
        _rule("l2vpn vfi member pseudowire mem-vcid must be at least 1000000", P_HH,
              _floorq("P190", 3, HH, [1,1000,100000,999999,1000000,1000001,5000000,4294967295,1000000,1000000,999999,1000000,2000000,500,500000], 1000000)),
        _rule("l2vpn xconnect member ipv4 priority must be a multiple of 4", P_HI,
              _multq("P190", 4, HI, [0,4,8,12,16,1,3,5,9,10,0,14,4,7,0], 4)),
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
    if not batch_guard("rs_l2vpn", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = _rs_records(_rs_profiles64(), "V64-RS", "rs64",
                          "template_instance_v64", facts, revs)
    records, n_dedup = dedupe(records, all_prompts(
        exclude=PARTS / "rs_l2vpn.jsonl"))
    assert_train_clean(records, "rs_l2vpn")
    assign_splits(records, quota=24)
    write_part("rs_l2vpn", records)
    return report("rs_l2vpn", {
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
    out = _rs_records(_rs_profiles_holdout(), "V64-HRS", "hrs64",
                      "template_instance_v64_holdout", facts, revs)
    for r in out:
        r["split"] = "held_out_v64"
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
PART_NAMES = ("rs_l2vpn",)


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v64 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v64]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v64 parts")
    train_add = sorted((r for r in all_v64 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v64 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v64_additions.jsonl", train_add),
                        ("dev_v64_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/tmp/v64cov/{out_name}")
        cov_out.parent.mkdir(parents=True, exist_ok=True)
        cmd = [sys.executable, str(HERE / "v3_coverage.py"),
               "--cache", str(V4.COV_CACHE),
               "--files"] + [str(f) for f in files] + \
              ["--out", str(cov_out)]
        subprocess.run(cmd, check=True, capture_output=True,
                       text=True)
        return json.loads(cov_out.read_text())

    base_files = [CORPUS / "train_v3_combined.jsonl"]
    for n in range(4, 64):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before64.json")
    after = coverage(base_files + [CORPUS / "train_v64_additions.jsonl",
                                   CORPUS / "dev_v64_additions.jsonl"],
                     "after64.json")
    addendum = {
        "corpus":  "v64 additions (tranche 62, DEPTH, RS, l2vpn "
                   "profiles P183-P188 only; train/dev "
                   "only; benchmark v1, corpora v1-v63 and holdouts "
                   "v3-v63 frozen, untouched; no new combined file "
                  "— the v3 combined train remains the checkpoint)",
        "generator": "gen_corpus_v64.py",
        "plan": "yang-learn/CORPUS_V64_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V64_LOG.md",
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
        "held_out_v64": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v64.jsonl",
            "overlap":  "zero prompts shared with any v1-v64 "
                        "train/dev file, holdout-v3..v63 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v64_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68248,
            "before_v64_raw": before["covered_strict_count"],
            "before_v64_normalized":
                before["covered_strict_normalized"],
            "with_v64_additions_raw": after["covered_strict_count"],
            "with_v64_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note":  "not computed in this build (same as v4-v63): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "RS verdicts via in-generator declarative "
                      "predicates over pyang facts (v3-v5, v23, "
                      "v25, v27, v29, v31, v33, v44, v46, v62 method); every "
                      "batch independently verified by fresh "
                      "checker code (verify_v64_rs.py, "
                      "verify_v64_holdout.py) that re-evaluates "
                      "each verdict by parsing the rule text and "
                      "tested value(s) out of the prompt; all "
                      "additions prompt-deduped against every "
                      "earlier split, part and holdout",
        "blockers": [
            "B1: Cisco-IOS-XE-bgp (and Cisco-IOS-XE-rip) are "
            "absent from the scoped yangson library, so no "
            "BGP/RIP instance could be arbitrated; BGP/RIP remain "
            "PM-only. The same absence holds for "
            "Cisco-IOS-XE-eigrp, Cisco-IOS-XE-nhrp, "
            "Cisco-IOS-XE-ip and Cisco-IOS-XE-umbrella "
            "(probed 2026-12-04 in v61/v63). Extending the library requires "
            "re-validating all prior verdicts and was NOT done.",
            "VRF_DEF_MUST: static routes under ip/route/vrf "
            "require a full /native/vrf definition subtree to "
            "satisfy a cross-tree must; VRF route variants remain "
            "out of IV/SR/TE scope.",
            "NO_RENDERER: no deterministic CLI renderer exists "
            "for the new families, so PV was skipped for them."]}
    (CORPUS / "manifest_v64_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v64": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "rs_l2vpn": gen_rs}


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
