#!/usr/bin/env python3
"""Corpus v273 generator — DEPTH tranche 270 (RS, ATM-subinterface profiles).

Plan: yang-learn/CORPUS_V273_PLAN.md. Corpus v1–v272 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v273/*.jsonl,
corpus/holdout_v273.jsonl, corpus/train_v273_additions.jsonl,
corpus/dev_v273_additions.jsonl, corpus/manifest_v273_addendum.json.

RS method is v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44/v46/v48/v50/v54/v56/v58/v60/v62/v64/v66/v68/v70/v73/v75/v77/v79/v81/v83/v85/v87/v89/v91/v94/v96/v99/v101/v103/v105/v107/v109/v111/v113/v115/v117/v119/v121/v123/v125/v127/v129/v131/v133/v135/v137/v139/v141/v143/v145/v147/v149/v151/v153/v155/v157/v159/v161/v163/v165/v167/v169/v171/v173/v175/v177/v179-v271's, unchanged:
hand-authored deployment profiles (P999–P1004 train, P1005/P1006
holdout) embedded in the prompt; each rule is a declarative
predicate over ATM-subinterface ATM leaves whose base facts come ONLY
from pyang (wide load, via gen_corpus_v4.wide_facts / the v272 classes() table). Source modules
are resolved through the transparent-to-full path index with a
src_modules_any fallback (the v45 _src_for pattern). Profile
verdicts are computed by the in-generator predicates and
re-evaluated independently by verify_v273_rs.py /
verify_v273_holdout.py (fresh code that parses the rule text and
tested value(s) back out of each prompt). Holdout-v273 (P1005/P1006)
is generated BEFORE the train part and its profile ids never
appear in train/dev (asserted). Every profile targets four
DISTINCT leaves (the v23 P32 collision lesson). Supply note
(plan §1): the v272 GO set carries 33 classes (29 range /
4 enumeration); this tranche RS-targets 24 of the 29 range
classes only (the 4 enumeration classes and the 5 remaining
range classes keep their v272 IV/SR/TE depth); the 24 rule
slots cover 24 distinct leaves, so no leaf is reused ACROSS
profiles and none within one profile; disclosed in the plan.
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
PARTS = CORPUS / "parts_v273"
HOLDOUT_FILE = CORPUS / "holdout_v273.jsonl"

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v273_" not in p.name and p.name != "holdout_v273.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v273":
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
    """Holdout profiles P1005/P1006 never appear in train/dev."""
    for r in records:
        blob = r["prompt"] + r["completion"]
        for pid in ("P1005", "P1006"):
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


# ------------------------------------------------- v272 paths
# The 24 RS-targeted range leaves (plan §1) — a subset of the
# range classes of the v272 classes() table, transparent paths
# verbatim from that table (re-derived 2026-12-13: exactly 33
# classes, 29 range / 4 enumeration, matching the v272
# derivation; the 4 enumeration classes and the 5 remaining
# range classes are not RS targets in this tranche).
BASE = "/native/interface/ATM-subinterface/ATM"
P_A = BASE + "/backup/interface/CEM-ACR"
P_B = BASE + "/backup/interface/Loopback"
P_C = BASE + "/backup/interface/MFR"
P_D = BASE + "/ipv6/nd/ra/interval/interval_sec"
P_E = BASE + "/ipv6/nd/ra/specific-route/lifetime"
P_F = BASE + "/pvc/bridge-dot1q/encap"
P_G = BASE + "/pvc/dialer/pool-member"
P_H = BASE + "/pvc/encapsulation-pvc/aal5autoppp/Virtual-Template"
P_I = BASE + "/pvc/encapsulation-pvc/aal5ciscoppp/Virtual-Template"
P_J = BASE + "/pvc/encapsulation-pvc/aal5mux/ppp/Virtual-Template"
P_K = BASE + "/pvc/oam-pvc/loopback-frequency"
P_L = BASE + "/pvc/oam-pvc/manage/loopback-freq"
P_M = BASE + "/pvc/oam/retry/retry-count-DOWN"
P_N = BASE + "/pvc/oam/retry/retry-count-UP"
P_O = BASE + "/pvc/oam/retry/retry-poll-freq"
P_P = BASE + "/pvc/pvc-encapsulation/aal5autoppp/Virtual-Template"
P_Q = BASE + "/pvc/pvc-encapsulation/aal5ciscoppp/Virtual-Template"
P_R = BASE + "/pvc/pvc-encapsulation/aal5mux/ppp/Virtual-Template"
P_S = BASE + "/pvc/vbr-nrt/MCR"
P_T = BASE + "/pvc/vbr-nrt/PCR"
P_U = BASE + "/pvc/vbr-rt/Burst-cell-size"
P_V = BASE + "/pvc/vbr-rt/PCR"
P_W = BASE + "/pvc/xconnect-pw-class/xconnect/vcid"
P_X = BASE + "/pvc/xconnect/backup/peer/priority"

A = "The ATM-subinterface ATM backup interface CEM-ACR"
B = "The ATM-subinterface ATM backup interface Loopback"
C = "The ATM-subinterface ATM backup interface MFR"
D = "The ATM-subinterface ATM ipv-six nd ra interval interval-sec"
E = "The ATM-subinterface ATM ipv-six nd ra specific-route lifetime"
F = "The ATM-subinterface ATM pvc bridge dot-one-q encap"
G = "The ATM-subinterface ATM pvc dialer pool-member"
H = "The ATM-subinterface ATM pvc encapsulation aal-five autoppp Virtual-Template"
I = "The ATM-subinterface ATM pvc encapsulation aal-five ciscoppp Virtual-Template"
J = "The ATM-subinterface ATM pvc encapsulation aal-five mux ppp Virtual-Template"
K = "The ATM-subinterface ATM pvc oam-pvc loopback-frequency"
L = "The ATM-subinterface ATM pvc oam-pvc manage loopback-freq"
M = "The ATM-subinterface ATM pvc oam retry-count-DOWN"
N = "The ATM-subinterface ATM pvc oam retry-count-UP"
O = "The ATM-subinterface ATM pvc oam retry-poll-freq"
P = "The ATM-subinterface ATM pvc pvc-encapsulation aal-five autoppp Virtual-Template"
Q = "The ATM-subinterface ATM pvc pvc-encapsulation aal-five ciscoppp Virtual-Template"
R = "The ATM-subinterface ATM pvc pvc-encapsulation aal-five mux ppp Virtual-Template"
S = "The ATM-subinterface ATM pvc vbr-nrt MCR"
T = "The ATM-subinterface ATM pvc vbr-nrt PCR"
U = "The ATM-subinterface ATM pvc vbr-rt Burst-cell-size"
V = "The ATM-subinterface ATM pvc vbr-rt PCR"
W = "The ATM-subinterface ATM pvc xconnect-pw-class vcid"
X = "The ATM-subinterface ATM pvc xconnect backup peer priority"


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
    return [(f"The device is configured with {noun_a} {a} and "
             f"{noun_b} {b} (scenario {i + 1}). Is that allowed?",
             a < b,
             f"profile {pid} rule ({ri}) requires the {noun_a} to "
             f"be below the {noun_b}; {a} "
             f"{'is below' if a < b else 'is not below'} {b}")
            for i, (a, b) in enumerate(pairs)]


def _rs_profiles273():
    PROFS = []
    def prof(pid, title, rules):
        PROFS.append({"pid": pid, "title": title, "rules": rules})
    prof("P999", "ATM-subinterface backup standard", [
        _rule("ATM-subinterface ATM backup interface CEM-ACR must not exceed 200", P_A,
              _capq("P999", 1, A, [0,10,100,199,200,201,250,255,200,150,200,201,1,201,175], 200)),
        _rule("ATM-subinterface ATM backup interface Loopback must be at least 1000", P_B,
              _floorq("P999", 2, B, [0,100,999,1000,1001,5000,2147483647,1000,1000,999,1000,10000,1,1001,2000], 1000)),
        _rule("ATM-subinterface ATM backup interface MFR must be a multiple of 5", P_C,
              _multq("P999", 3, C, [0,5,100,1000,2000,1,99,123,1000,2005,5,500,77,2147483645,900], 5)),
        _rule("ATM-subinterface ATM ipv-six nd ra interval interval-sec must be exactly 3600", P_D,
              _exactq("P999", 4, D, [3600,4,3600,3600,3599,3600,3601,65535,3600,1800,3600,7200,3600,3600,5], 3600)),
    ])
    prof("P1000", "ATM-subinterface route standard", [
        _rule("ATM-subinterface ATM ipv-six nd ra specific-route lifetime must not exceed 1000000", P_E,
              _capq("P1000", 1, E, [0,100,1000,999999,1000000,1000001,2000000,4294967295,1000000,500000,1000000,1000001,1,1000001,750000], 1000000)),
        _rule("ATM-subinterface ATM pvc bridge dot-one-q encap must be at least 100", P_F,
              _floorq("P1000", 2, F, [1,10,99,100,101,1000,4094,100,100,99,100,2000,2,101,500], 100)),
        _rule("ATM-subinterface ATM pvc dialer pool-member must be a multiple of 5", P_G,
              _multq("P1000", 3, G, [5,10,100,200,250,1,99,123,200,205,5,150,77,255,90], 5)),
        _rule("ATM-subinterface ATM pvc encapsulation aal-five autoppp Virtual-Template must be exactly 100", P_H,
              _exactq("P1000", 4, H, [100,0,100,100,99,100,101,4095,100,50,100,200,100,100,1], 100)),
    ])
    prof("P1001", "ATM-subinterface template standard", [
        _rule("ATM-subinterface ATM pvc encapsulation aal-five ciscoppp Virtual-Template must not exceed 2000", P_I,
              _capq("P1001", 1, I, [0,100,1000,1999,2000,2001,3000,4095,2000,1500,2000,2001,1,2001,1750], 2000)),
        _rule("ATM-subinterface ATM pvc encapsulation aal-five mux ppp Virtual-Template must be at least 10", P_J,
              _floorq("P1001", 2, J, [0,1,9,10,11,100,4095,10,10,9,10,500,2,11,50], 10)),
        _rule("ATM-subinterface ATM pvc oam-pvc loopback-frequency must be a multiple of 5", P_K,
              _multq("P1001", 3, K, [0,5,100,200,500,1,99,123,200,205,5,150,77,595,90], 5)),
        _rule("ATM-subinterface ATM pvc oam-pvc manage loopback-freq must be exactly 100", P_L,
              _exactq("P1001", 4, L, [100,0,100,100,99,100,101,600,100,50,100,200,100,100,1], 100)),
    ])
    prof("P1002", "ATM-subinterface oam standard", [
        _rule("ATM-subinterface ATM pvc oam retry-count-DOWN must not exceed 300", P_M,
              _capq("P1002", 1, M, [1,10,100,299,300,301,500,600,300,150,300,301,2,301,250], 300)),
        _rule("ATM-subinterface ATM pvc oam retry-count-UP must be at least 100", P_N,
              _floorq("P1002", 2, N, [1,10,99,100,101,500,600,100,100,99,100,550,2,101,200], 100)),
        _rule("ATM-subinterface ATM pvc oam retry-poll-freq must be a multiple of 5", P_O,
              _multq("P1002", 3, O, [5,10,100,500,1000,1,99,123,500,505,5,250,77,995,90], 5)),
        _rule("ATM-subinterface ATM pvc pvc-encapsulation aal-five autoppp Virtual-Template must be exactly 100", P_P,
              _exactq("P1002", 4, P, [100,0,100,100,99,100,101,4095,100,50,100,200,100,100,1], 100)),
    ])
    prof("P1003", "ATM-subinterface encap standard", [
        _rule("ATM-subinterface ATM pvc pvc-encapsulation aal-five ciscoppp Virtual-Template must not exceed 2000", P_Q,
              _capq("P1003", 1, Q, [0,100,1000,1999,2000,2001,3000,4095,2000,1500,2000,2001,1,2001,1750], 2000)),
        _rule("ATM-subinterface ATM pvc pvc-encapsulation aal-five mux ppp Virtual-Template must be at least 100", P_R,
              _floorq("P1003", 2, R, [0,10,99,100,101,1000,4095,100,100,99,100,2000,1,101,500], 100)),
        _rule("ATM-subinterface ATM pvc vbr-nrt MCR must be a multiple of 10", P_S,
              _multq("P1003", 3, S, [10,100,1000,10000,20000,55,99,123,1000,1005,50,500,77,24990,90], 10)),
        _rule("ATM-subinterface ATM pvc vbr-nrt PCR must be exactly 5000", P_T,
              _exactq("P1003", 4, T, [5000,48,5000,5000,4999,5000,5001,25000,5000,2500,5000,10000,5000,5000,49], 5000)),
    ])
    prof("P1004", "ATM-subinterface rate standard", [
        _rule("ATM-subinterface ATM pvc vbr-rt Burst-cell-size must not exceed 10000", P_U,
              _capq("P1004", 1, U, [1,100,1000,9999,10000,10001,20000,65535,10000,5000,10000,10001,2,10001,7500], 10000)),
        _rule("ATM-subinterface ATM pvc vbr-rt PCR must be at least 1000", P_V,
              _floorq("P1004", 2, V, [48,100,999,1000,1001,5000,25000,1000,1000,999,1000,10000,49,1001,2000], 1000)),
        _rule("ATM-subinterface ATM pvc xconnect-pw-class vcid must be a multiple of 1000", P_W,
              _multq("P1004", 3, W, [1000,2000,5000,32000,64000,1,999,1500,30000,12300,1000,7000,2500,63999,9000], 1000)),
        _rule("ATM-subinterface ATM pvc xconnect backup peer priority must be exactly 5", P_X,
              _exactq("P1004", 4, X, [5,1,5,5,4,5,6,10,5,2,5,8,5,5,3], 5)),
    ])
    return PROFS


def _rs_profiles_holdout273():
    PROFS = []
    def prof(pid, title, rules):
        PROFS.append({"pid": pid, "title": title, "rules": rules})
    prof("P1005", "ATM-subinterface holdout standard", [
        _rule("ATM-subinterface ATM pvc dialer pool-member must not exceed 200", P_G,
              _capq("P1005", 1, G, [1,10,100,199,200,201,250,255,200,150,200,201,2,201,175], 200)),
        _rule("ATM-subinterface ATM pvc oam retry-count-DOWN must be at least 50", P_M,
              _floorq("P1005", 2, M, [1,10,49,50,51,100,600,50,50,49,50,500,2,51,75], 50)),
        _rule("ATM-subinterface ATM pvc vbr-nrt PCR must not exceed 10000", P_T,
              _capq("P1005", 3, T, [48,100,1000,9999,10000,10001,20000,25000,10000,5000,10000,10001,49,10001,7500], 10000)),
        _rule("ATM-subinterface ATM pvc xconnect backup peer priority must not exceed 8", P_X,
              _capq("P1005", 4, X, [1,2,5,7,8,9,10,8,8,7,8,9,1,9,6], 8)),
    ])
    prof("P1006", "ATM-subinterface holdout second standard", [
        _rule("ATM-subinterface ATM pvc oam retry-poll-freq must not exceed 500", P_O,
              _capq("P1006", 1, O, [1,10,100,499,500,501,900,1000,500,250,500,501,2,501,400], 500)),
        _rule("ATM-subinterface ATM pvc vbr-rt PCR must be exactly 5000", P_V,
              _exactq("P1006", 2, V, [5000,48,5000,5000,4999,5000,5001,25000,5000,2500,5000,10000,5000,5000,49], 5000)),
        _rule("ATM-subinterface ATM pvc xconnect-pw-class vcid must be at least 1000", P_W,
              _floorq("P1006", 3, W, [1,100,999,1000,1001,5000,4294967295,1000,1000,999,1000,10000,2,1001,2000], 1000)),
        _rule("ATM-subinterface ATM pvc oam-pvc manage loopback-freq must not exceed 300", P_L,
              _capq("P1006", 4, L, [0,10,100,299,300,301,500,600,300,150,300,301,1,301,250], 300)),
    ])
    return PROFS


# ------------------------------------------------------------ records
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
    if not batch_guard("rs_atmsub", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = _rs_records(_rs_profiles273(), "V273-RS", "rs273",
                          "template_instance_v273", facts, revs)
    records, n_dedup = dedupe(records, all_prompts(
        exclude=PARTS / "rs_atmsub.jsonl"))
    assert_train_clean(records, "rs_atmsub")
    assign_splits(records, quota=24)
    write_part("rs_atmsub", records)
    return report("rs_atmsub", {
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
    out = _rs_records(_rs_profiles_holdout273(), "V273-HRS", "hrs273",
                      "template_instance_v273_holdout", facts, revs)
    for r in out:
        r["split"] = "held_out_v273"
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
PART_NAMES = ("rs_atmsub",)


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v273 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v273]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v273 parts")
    train_add = sorted((r for r in all_v273 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v273 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v273_additions.jsonl", train_add),
                        ("dev_v273_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/home/hatch/workspace/goals/small-ai-model-for-networking/hidden_files/v273cov/{out_name}")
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
    # v92 added no files (probe-stopped tranche); v93-v234 follow;
    # v235 added no files (probe-stopped tranche); v236-v272 follow
    for n in range(93, 235):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    for n in range(236, 273):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before273.json")
    after = coverage(base_files + [CORPUS / "train_v273_additions.jsonl",
                                   CORPUS / "dev_v273_additions.jsonl"],
                     "after273.json")
    addendum = {
        "corpus":  "v273 additions (tranche 270, DEPTH, RS, "
                   "ATM-subinterface profiles P999-P1004 only; "
                   "train/dev only; benchmark v1, corpora v1-v272 "
                   "and holdouts v3-v272 frozen, untouched; no new "
                   "combined file — the v3 combined train remains "
                   "the checkpoint)",
        "generator": "gen_corpus_v273.py",
        "plan": "yang-learn/CORPUS_V273_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V273_LOG.md",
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
        "held_out_v273": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v273.jsonl",
            "overlap":  "zero prompts shared with any v1-v273 "
                        "train/dev file, holdout-v3..v272 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v273_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68250,
            "before_v273_raw": before["covered_strict_count"],
            "before_v273_normalized":
                before["covered_strict_normalized"],
            "with_v273_additions_raw": after["covered_strict_count"],
            "with_v273_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note":  "not computed in this build (same as v4-v272): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "RS verdicts via in-generator declarative "
                      "predicates over pyang facts (v3-v5, v23, "
                      "v25, v27, v29, v31, v33, v44, v46, v62, v64, "
                      "v66, v68, v70, v73, v75, v77, v79, v81, v83, v85, v87, v89, v91, v94, v96, v99, v101, v103, v105, v107, v109, v111, v113, v115, v117, v119, v121, v123, v125, v127, v129, v131, v133, v135, v137, v139, v141, v143, v145, v147, v149, v151, v153, v155, v157, v159, v161, v163, v165, v167, v169, v171, v173, v175, v177, v179-v271, v273 method); every batch independently "
                      "verified by fresh checker code "
                      "(verify_v273_rs.py, verify_v273_holdout.py) "
                      "that re-evaluates each verdict by parsing "
                      "the rule text and tested value(s) out of "
                      "the prompt; all additions prompt-deduped "
                      "against every earlier split, part and "
                      "holdout",
        "blockers": [
            "B1: Cisco-IOS-XE-bgp (and Cisco-IOS-XE-rip) are "
            "absent from the scoped yangson library, so no "
            "BGP/RIP instance could be arbitrated; BGP/RIP remain "
            "PM-only. The same absence holds for "
            "Cisco-IOS-XE-eigrp, Cisco-IOS-XE-nhrp, "
            "Cisco-IOS-XE-ip and Cisco-IOS-XE-umbrella and for "
            "Cisco-IOS-XE-mdns-gateway (v76) and for "
            "Cisco-IOS-XE-track (v78), and the v92 probe found "
            "the whole /native/ip + /native/ipv6 trees NO-GO "
            "(195 classes, RawMemberError), and the four ospfv3 "
            "multi-area-id-cost classes reject leaf-omitted "
            "SR/TE states (v95/v106/v116/v126/v136/v146), and the isis authentication-lan "
            "mode/options class rejects SR/TE after-states "
            "(v97; repeated in v108/v118/v128/v138/v148/v158/v168), and the 34 NO-GO "
            "ATM-subinterface classes of the v272 probe were "
            "excluded at plan time and 24 of the 29 range classes are in scope for RS in v273 (the 33 GO classes were built for IV/SR/TE in v272; the 4 enumeration classes and the 5 remaining range classes keep that depth and are not RS targets here). Extending the library requires "
            "re-validating all prior verdicts and was NOT done.",
            "VRF_DEF_MUST: static routes under ip/route/vrf "
            "require a full /native/vrf definition subtree to "
            "satisfy a cross-tree must; VRF route variants remain "
            "out of IV/SR/TE scope.",
            "PCS_PARENT_MUST: Port-channel-subinterface ground "
            "stays blocked under the chain-only method (v235).",
            "NO_RENDERER: no deterministic CLI renderer exists "
            "for the new families, so PV was skipped for them."]}
    (CORPUS / "manifest_v273_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v273": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "rs_atmsub": gen_rs}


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
