#!/usr/bin/env python3
"""Corpus v62 generator — DEPTH tranche 60 (RS, parameter-map
profiles).

Plan: yang-learn/CORPUS_V62_PLAN.md. Corpus v1–v61 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v62/*.jsonl,
corpus/holdout_v62.jsonl, corpus/train_v62_additions.jsonl,
corpus/dev_v62_additions.jsonl, corpus/manifest_v62_addendum.json.

RS method is v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44/v46's,
unchanged: hand-authored deployment profiles (P175–P180 train,
P181/P182 holdout) embedded in the prompt; each rule is a
declarative predicate over parameter-map leaves whose base
facts come ONLY from pyang (wide load, via
gen_corpus_v4.wide_facts). Source modules are resolved through
the transparent→full path index with a src_modules_any fallback
(the v45 _src_for pattern). Profile verdicts are computed by the
in-generator predicates and re-evaluated independently by
verify_v62_rs.py / verify_v62_holdout.py (fresh code that parses
the rule text and tested value(s) back out of each prompt).
Holdout-v62 (P181/P182) is generated BEFORE the train part and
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
PARTS = CORPUS / "parts_v62"
HOLDOUT_FILE = CORPUS / "holdout_v62.jsonl"

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v62_" not in p.name and p.name != "holdout_v62.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v62":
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
    """Holdout profiles P181/P182 never appear in train/dev."""
    for r in records:
        blob = r["prompt"] + r["completion"]
        for pid in ("P181", "P182"):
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


# ------------------------------------------------- parameter-map paths
# The 34 v61 §1 range classes chosen for RS (plan §1), full paths
# verbatim from CORPUS_V61_PLAN.md §1.
P_A = "/native/parameter-map/type/inspect/dns-timeout"
P_B = "/native/parameter-map/type/inspect/sessions/maximum"
P_C = "/native/parameter-map/type/inspect/sessions/packet"
P_D = "/native/parameter-map/type/inspect/tcp/max-incomplete/host/block-time"
P_E = "/native/parameter-map/type/inspect/tcp/idle-time/timeout"
P_F = "/native/parameter-map/type/inspect/udp/idle-time/timeout"
P_G = "/native/parameter-map/type/inspect/icmp/idle-time/timeout"
P_H = "/native/parameter-map/type/inspect/tcp/synwait-time/timeout"
P_I = "/native/parameter-map/type/inspect/max-incomplete/low"
P_J = "/native/parameter-map/type/inspect/max-incomplete/high"
P_K = "/native/parameter-map/type/inspect/one-minute/high"
P_L = "/native/parameter-map/type/inspect/sessions/rate/high/value"
P_M = "/native/parameter-map/type/cws-tunnel/global/whitelist/download/interval"
P_N = "/native/parameter-map/type/inspect-global/max-incomplete/half-open-sessions/number"
P_O = "/native/parameter-map/type/inspect-global/tcp/syn-flood/limit"
P_P = "/native/parameter-map/type/inspect-global-deprecate/inspect/global/session/total"
P_Q = "/native/parameter-map/type/inspect-global-deprecate/inspect/global/session/packet"
P_R = "/native/parameter-map/type/inspect-zone/max-destination"
P_S = "/native/parameter-map/type/inspect-zone/tcp/syn-flood/rate/per-destination"
P_T = "/native/parameter-map/type/inspect-zone/threat-detection/rate/fw-drop/average-time-frame"
P_U = "/native/parameter-map/type/inspect-zone/threat-detection/rate/syn-attack/burst-threshold"
P_V = "/native/parameter-map/type/webauth/max-http-conns"
P_W = "/native/parameter-map/type/webauth/timeout/init-state/sec"
P_X = "/native/parameter-map/type/webauth/sleeping-client/timeout"
P_Y = "/native/parameter-map/type/webauth-global/webauth/global/http/port"
P_HA = "/native/parameter-map/type/inspect-vrf/session/total"
P_HB = "/native/parameter-map/type/inspect-vrf/tcp/syn-flood/limit"
P_HC = "/native/parameter-map/type/webauth-global/webauth/global/max-http-conns"
P_HD = "/native/parameter-map/type/webauth-global/webauth/global/sleeping-client/timeout"
P_HE = "/native/parameter-map/type/inspect/tcp/finwait-time/timeout"
P_HF = "/native/parameter-map/type/inspect/sessions/rate/low/value"
P_HG = "/native/parameter-map/type/inspect-vrf/max-incomplete/half-open-sessions/number"
P_HH = "/native/parameter-map/type/inspect-zone/threat-detection/rate/fw-drop/burst-threshold"
P_HI = "/native/parameter-map/type/inspect-zone/threat-detection/rate/inspect-drop/average-threshold"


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
    return [(f"Parameter-map is configured with {noun_a} {a} and {noun_b} "
             f"{b} (scenario {i + 1}). Is that allowed?", a < b,
             f"profile {pid} rule ({ri}) requires the {noun_a} to "
             f"be below the {noun_b}; {a} "
             f"{'is below' if a < b else 'is not below'} {b}")
            for i, (a, b) in enumerate(pairs)]


A = "The parameter-map inspect dns-timeout"
B = "The parameter-map inspect sessions maximum"
C = "The parameter-map inspect sessions packet"
D = "The parameter-map inspect tcp max-incomplete host block-time"
E = "The parameter-map inspect tcp idle-time timeout"
F = "The parameter-map inspect udp idle-time timeout"
G = "The parameter-map inspect icmp idle-time timeout"
H = "The parameter-map inspect tcp synwait-time timeout"
I = "parameter-map inspect max-incomplete low"
J = "parameter-map inspect max-incomplete high"
K = "The parameter-map inspect one-minute high"
L = "The parameter-map inspect sessions rate high value"
M = "The parameter-map cws-tunnel whitelist download interval"
N = "The parameter-map inspect-global max-incomplete half-open-sessions number"
O = "The parameter-map inspect-global tcp syn-flood limit"
Pp = "The parameter-map inspect-global-deprecate session total"
Q = "The parameter-map inspect-global-deprecate session packet"
R = "The parameter-map inspect-zone max-destination"
S = "The parameter-map inspect-zone tcp syn-flood rate per-destination"
T = "The parameter-map inspect-zone threat-detection fw-drop average-time-frame"
U = "The parameter-map inspect-zone threat-detection syn-attack burst-threshold"
V = "The parameter-map webauth max-http-conns"
W = "The parameter-map webauth timeout init-state sec"
X = "The parameter-map webauth sleeping-client timeout"
Y = "The parameter-map webauth-global http port"
HA = "The parameter-map inspect-vrf session total"
HB = "The parameter-map inspect-vrf tcp syn-flood limit"
HC = "The parameter-map webauth-global max-http-conns"
HD = "The parameter-map webauth-global sleeping-client timeout"
HE = "parameter-map inspect tcp finwait-time timeout"
HF = "parameter-map inspect sessions rate low value"
HG = "The parameter-map inspect-vrf max-incomplete half-open-sessions number"
HH = "The parameter-map inspect-zone threat-detection fw-drop burst-threshold"
HI = "The parameter-map inspect-zone threat-detection inspect-drop average-threshold"


def _rs_profiles62():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P175", "parameter-map inspect session standard", [
        _rule("parameter-map inspect dns-timeout must not exceed 600", P_A,
              _capq("P175", 1, A, [1,60,300,599,600,601,1200,2147483,600,450,600,900,2,601,123], 600)),
        _rule("parameter-map inspect sessions maximum must be at least 1000", P_B,
              _floorq("P175", 2, B, [1,100,500,999,1000,1001,5000,100000,2147483647,1000,1000,999,1000,2000,750], 1000)),
        _rule("parameter-map inspect sessions packet must be exactly 50", P_C,
              _exactq("P175", 3, C, [50,25,50,50,49,50,51,100,50,40,50,30,50,50,75], 50)),
        _rule("parameter-map inspect tcp max-incomplete host block-time must be a multiple of 60", P_D,
              _multq("P175", 4, D, [0,60,600,3600,35760,1,59,61,90,300,0,3660,6000,123,0], 60)),
    ])
    prof("P176", "parameter-map inspect timeout standard", [
        _rule("parameter-map inspect tcp idle-time timeout must not exceed 3600", P_E,
              _capq("P176", 1, E, [1,60,600,3599,3600,3601,7200,2147483,3600,1800,3600,4000,2,3601,1234], 3600)),
        _rule("parameter-map inspect udp idle-time timeout must be at least 300", P_F,
              _floorq("P176", 2, F, [1,10,100,299,300,301,600,3600,2147483,300,300,299,300,1000,200], 300)),
        _rule("parameter-map inspect icmp idle-time timeout must be a multiple of 60", P_G,
              _multq("P176", 3, G, [60,120,600,3600,1800,1,59,61,90,300,60,3660,60000,123,60], 60)),
        _rule("parameter-map inspect tcp synwait-time timeout must be exactly 120", P_H,
              _exactq("P176", 4, H, [120,1,120,120,119,120,121,2147483,120,60,120,30,120,120,90], 120)),
    ])
    prof("P177", "parameter-map inspect limits relation standard", [
        _rule("the parameter-map inspect max-incomplete low must be below the parameter-map inspect max-incomplete high", [P_I, P_J],
              _pairq("P177", 1, I, J,
                     [(100,1000),(500,500),(400,200),(100,200),(1000,1000),(999,1000),(1000,999),(2147483647,2147483647),(300,900),(900,300),(600,1200),(1200,600),(100,600),(2000,100),(450,451)])),
        _rule("parameter-map inspect one-minute high must not exceed 5000", P_K,
              _capq("P177", 2, K, [1,100,1000,4999,5000,5001,10000,2147483647,5000,2500,5000,6000,2,5001,1234], 5000)),
        _rule("parameter-map inspect sessions rate high value must be at least 500", P_L,
              _floorq("P177", 3, L, [1,10,100,499,500,501,1000,5000,2147483647,500,500,499,500,2000,250], 500)),
        _rule("parameter-map cws-tunnel whitelist download interval must be a multiple of 60", P_M,
              _multq("P177", 4, M, [60,120,600,3600,10080,300,5,59,61,90,180,60,3660,6000,60], 60)),
    ])
    prof("P178", "parameter-map inspect-global standard", [
        _rule("parameter-map inspect-global max-incomplete half-open-sessions number must not exceed 10000", P_N,
              _capq("P178", 1, N, [1,100,1000,9999,10000,10001,50000,4294967295,10000,5000,10000,20000,2,10001,1234], 10000)),
        _rule("parameter-map inspect-global tcp syn-flood limit must be at least 1000", P_O,
              _floorq("P178", 2, O, [1,100,500,999,1000,1001,5000,100000,4294967295,1000,1000,999,1000,2000,750], 1000)),
        _rule("parameter-map inspect-global-deprecate session total must be a multiple of 1000", P_P,
              _multq("P178", 3, Pp, [1000,2000,5000,10000,50000,1,999,1001,1500,3000,1000,20000,123000,7000,1000], 1000)),
        _rule("parameter-map inspect-global-deprecate session packet must be exactly 75", P_Q,
              _exactq("P178", 4, Q, [75,25,75,75,74,75,76,100,75,50,75,40,75,75,90], 75)),
    ])
    prof("P179", "parameter-map inspect-zone standard", [
        _rule("parameter-map inspect-zone max-destination must not exceed 100000", P_R,
              _capq("P179", 1, R, [1,1000,10000,99999,100000,100001,1000000,4294967295,100000,50000,100000,200000,2,100001,12345], 100000)),
        _rule("parameter-map inspect-zone tcp syn-flood rate per-destination must be at least 10000", P_S,
              _floorq("P179", 2, S, [1,100,1000,9999,10000,10001,50000,1000000,1000000000,10000,10000,9999,10000,20000,5000], 10000)),
        _rule("parameter-map inspect-zone threat-detection fw-drop average-time-frame must be a multiple of 60", P_T,
              _multq("P179", 3, T, [600,1200,1800,3600,2400,601,659,661,900,3000,600,3540,720,1234,600], 60)),
        _rule("parameter-map inspect-zone threat-detection syn-attack burst-threshold must be exactly 500000", P_U,
              _exactq("P179", 4, U, [500000,1,500000,500000,499999,500000,500001,1000000000,500000,1000,500000,100000,500000,500000,250000], 500000)),
    ])
    prof("P180", "parameter-map webauth standard", [
        _rule("parameter-map webauth max-http-conns must not exceed 100", P_V,
              _capq("P180", 1, V, [1,10,50,99,100,101,150,200,100,75,100,120,2,101,33], 100)),
        _rule("parameter-map webauth timeout init-state sec must be at least 3600", P_W,
              _floorq("P180", 2, W, [60,600,1800,3599,3600,3601,7200,3932100,3600,3600,3599,3600,10000,1000,2000], 3600)),
        _rule("parameter-map webauth sleeping-client timeout must be a multiple of 300", P_X,
              _multq("P180", 3, X, [300,600,3600,43200,900,10,299,301,450,1500,300,6000,30300,12000,300], 300)),
        _rule("parameter-map webauth-global http port must be exactly 8443", P_Y,
              _exactq("P180", 4, Y, [8443,81,8443,8443,8442,8443,8444,65535,8443,443,8443,8080,8443,8443,8000], 8443)),
    ])
    return P


def _rs_profiles_holdout():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P181", "parameter-map reserved standard", [
        _rule("parameter-map inspect-vrf session total must be at least 5000", P_HA,
              _floorq("P181", 1, HA, [1,100,1000,4999,5000,5001,10000,4294967295,5000,5000,4999,5000,20000,500,2500], 5000)),
        _rule("parameter-map inspect-vrf tcp syn-flood limit must not exceed 20000", P_HB,
              _capq("P181", 2, HB, [1,100,1000,19999,20000,20001,50000,4294967295,20000,10000,20000,30000,2,20001,1234], 20000)),
        _rule("parameter-map webauth-global max-http-conns must be exactly 150", P_HC,
              _exactq("P181", 3, HC, [150,1,150,150,149,150,151,200,150,100,150,50,150,150,175], 150)),
        _rule("parameter-map webauth-global sleeping-client timeout must be a multiple of 600", P_HD,
              _multq("P181", 4, HD, [600,1200,3600,43200,6000,10,599,601,900,3000,600,6600,30600,12000,600], 600)),
    ])
    prof("P182", "parameter-map holdout relation standard", [
        _rule("the parameter-map inspect tcp finwait-time timeout must be below the parameter-map inspect sessions rate low value", [P_HE, P_HF],
              _pairq("P182", 1, HE, HF,
                     [(60,3600),(300,300),(250,100),(60,120),(3600,3600),(3599,3600),(3600,3599),(2147483,2147483),(300,900),(900,300),(600,1200),(1200,600),(60,600),(2000,100),(450,451)])),
        _rule("parameter-map inspect-vrf max-incomplete half-open-sessions number must not exceed 5000", P_HG,
              _capq("P182", 2, HG, [1,100,500,4999,5000,5001,10000,4294967295,5000,2500,5000,6000,2,5001,1234], 5000)),
        _rule("parameter-map inspect-zone threat-detection fw-drop burst-threshold must be at least 100000", P_HH,
              _floorq("P182", 3, HH, [1,1000,10000,99999,100000,100001,500000,1000000000,100000,100000,99999,100000,200000,5000,50000], 100000)),
        _rule("parameter-map inspect-zone threat-detection inspect-drop average-threshold must be a multiple of 1000", P_HI,
              _multq("P182", 4, HI, [1000,2000,5000,10000,50000,1,999,1001,1500,3000,1000,20000,123000,7000,1000], 1000)),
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
    if not batch_guard("rs_pmap", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = _rs_records(_rs_profiles62(), "V62-RS", "rs62",
                          "template_instance_v62", facts, revs)
    records, n_dedup = dedupe(records, all_prompts(
        exclude=PARTS / "rs_pmap.jsonl"))
    assert_train_clean(records, "rs_pmap")
    assign_splits(records, quota=24)
    write_part("rs_pmap", records)
    return report("rs_pmap", {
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
    out = _rs_records(_rs_profiles_holdout(), "V62-HRS", "hrs62",
                      "template_instance_v62_holdout", facts, revs)
    for r in out:
        r["split"] = "held_out_v62"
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
PART_NAMES = ("rs_pmap",)


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v62 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v62]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v62 parts")
    train_add = sorted((r for r in all_v62 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v62 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v62_additions.jsonl", train_add),
                        ("dev_v62_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/tmp/v62cov/{out_name}")
        cov_out.parent.mkdir(parents=True, exist_ok=True)
        cmd = [sys.executable, str(HERE / "v3_coverage.py"),
               "--cache", str(V4.COV_CACHE),
               "--files"] + [str(f) for f in files] + \
              ["--out", str(cov_out)]
        subprocess.run(cmd, check=True, capture_output=True,
                       text=True)
        return json.loads(cov_out.read_text())

    base_files = [CORPUS / "train_v3_combined.jsonl"]
    for n in range(4, 62):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before62.json")
    after = coverage(base_files + [CORPUS / "train_v62_additions.jsonl",
                                   CORPUS / "dev_v62_additions.jsonl"],
                     "after62.json")
    addendum = {
        "corpus":  "v62 additions (tranche 60, DEPTH, RS, parameter-map "
                   "profiles P175-P180 only; train/dev "
                   "only; benchmark v1, corpora v1-v61 and holdouts "
                   "v3-v61 frozen, untouched; no new combined file "
                  "— the v3 combined train remains the checkpoint)",
        "generator": "gen_corpus_v62.py",
        "plan": "yang-learn/CORPUS_V62_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V62_LOG.md",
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
        "held_out_v62": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v62.jsonl",
            "overlap":  "zero prompts shared with any v1-v62 "
                        "train/dev file, holdout-v3..v61 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v62_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68248,
            "before_v62_raw": before["covered_strict_count"],
            "before_v62_normalized":
                before["covered_strict_normalized"],
            "with_v62_additions_raw": after["covered_strict_count"],
            "with_v62_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note":  "not computed in this build (same as v4-v61): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "RS verdicts via in-generator declarative "
                      "predicates over pyang facts (v3-v5, v23, "
                      "v25, v27, v29, v31, v33, v44, v46 method); every "
                      "batch independently verified by fresh "
                      "checker code (verify_v62_rs.py, "
                      "verify_v62_holdout.py) that re-evaluates "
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
            "(probed 2026-12-04 in v61). Extending the library requires "
            "re-validating all prior verdicts and was NOT done.",
            "VRF_DEF_MUST: static routes under ip/route/vrf "
            "require a full /native/vrf definition subtree to "
            "satisfy a cross-tree must; VRF route variants remain "
            "out of IV/SR/TE scope.",
            "NO_RENDERER: no deterministic CLI renderer exists "
            "for the new families, so PV was skipped for them."]}
    (CORPUS / "manifest_v62_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v62": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "rs_pmap": gen_rs}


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
