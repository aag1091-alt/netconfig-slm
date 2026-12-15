#!/usr/bin/env python3
"""Corpus v291 generator — DEPTH tranche 288 (RS, GigabitEthernet interface-native profiles, second pass).

Plan: yang-learn/CORPUS_V291_PLAN.md. Corpus v1–v290 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v291/*.jsonl,
corpus/holdout_v291.jsonl, corpus/train_v291_additions.jsonl,
corpus/dev_v291_additions.jsonl, corpus/manifest_v291_addendum.json.

RS method is v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44/v46/v62/
v64/v66/v68/v70/v73/v75/v77/v79/v81/v83/v85/v87/v89/v91/v94/
v96/v99/v101/v103/v105/v107/v109/v111/v113/v115/v117/v119/v121/
v123/v125/v127/v129/v131/v133/v135/v137/v139/v141/v143/v145/
v147/v149/v151/v153/v155/v157/v159/v161/v163/v165/v167/v169/
v171/v173/v175/v177/v179-v290's, unchanged:
hand-authored deployment profiles (P1105–P1110 train, P1111/P1112
holdout) embedded in the prompt; each rule is a declarative
predicate over GigabitEthernet leaves whose base facts come ONLY
from pyang (wide load, via gen_corpus_v4.wide_facts / the v93
classes() table). Source modules are resolved through the
transparent-to-full path index with a src_modules_any fallback
(the v45 _src_for pattern). Profile verdicts are computed by the
in-generator predicates and re-evaluated independently by
verify_v291_rs.py / verify_v291_holdout.py (fresh code that
parses the rule text and tested value(s) back out of each
prompt). Holdout-v291 (P1111/P1112) is generated BEFORE the
train part and its profile ids never appear in train/dev
(asserted). Every profile targets four DISTINCT leaves (the
v23 P32 collision lesson). Supply note (plan §1): the v93 GO
set carries 113 classes (86 range / 27 enumeration); this
tranche is the SECOND RS pass over that supply (the v282–v290
multi-pass precedent): it RS-targets 24 further selected range
classes only, disjoint from the 24 v94 first-pass leaves (the
other 38 range classes and the 27 enumeration classes keep
their v93 IV/SR/TE depth); the 24 rule slots cover 24 distinct
leaves, every leaf in exactly 1 train profile, so no leaf is
reused within or across train profiles; the holdout profiles
re-predicate 8 of the train leaves with different predicates
and thresholds; disclosed in the plan.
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
PARTS = CORPUS / "parts_v291"
HOLDOUT_FILE = CORPUS / "holdout_v291.jsonl"

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v291_" not in p.name and p.name != "holdout_v291.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v291":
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
    """Holdout profiles P1111/P1112 never appear in train/dev."""
    for r in records:
        blob = r["prompt"] + r["completion"]
        for pid in ("P1111", "P1112"):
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


# ------------------------------------------------- v93 paths (second RS pass)
# The 24 RS-targeted range leaves (plan §1) — the first 24 eligible of the
# range classes of the v93 classes() table remaining after the v94
# first pass, transparent paths verbatim from that table
# (re-derived 2026-12-14: exactly 113 classes, 86 range / 27
# enumeration, matching the v93 derivation; the other 38 range
# and 27 enumeration classes are not RS targets in this tranche).
P_A = "/native/interface/GigabitEthernet/backup/interface/CEM-ACR"
P_B = "/native/interface/GigabitEthernet/backup/interface/Loopback"
P_C = "/native/interface/GigabitEthernet/backup/interface/MFR"
P_D = "/native/interface/GigabitEthernet/carrier-delay/down/msec"
P_E = "/native/interface/GigabitEthernet/carrier-delay/down/seconds"
P_F = "/native/interface/GigabitEthernet/carrier-delay/up/msec"
P_G = "/native/interface/GigabitEthernet/carrier-delay/up/seconds"
P_H = "/native/interface/GigabitEthernet/cts/role-based/sgt-map/sgt"
P_I = "/native/interface/GigabitEthernet/energywise/level/recurrence/importance/range"
P_J = "/native/interface/GigabitEthernet/evpn/ethernet-segment/df-election-new/df-wait-time/wait-time"
P_K = "/native/interface/GigabitEthernet/evpn/ethernet-segment/df-election/wait-time"
P_L = "/native/interface/GigabitEthernet/l2protocol-tunnel/drop-threshold/lldp/pps_num"
P_M = "/native/interface/GigabitEthernet/l2protocol-tunnel/drop-threshold/point-to-point/lacp/pps_num"
P_N = "/native/interface/GigabitEthernet/l2protocol-tunnel/drop-threshold/point-to-point/pagp/pps_num"
P_O = "/native/interface/GigabitEthernet/l2protocol-tunnel/drop-threshold/point-to-point/udld/pps_num"
P_P = "/native/interface/GigabitEthernet/l2protocol-tunnel/drop-threshold/stp/pps_num"
P_Q = "/native/interface/GigabitEthernet/l2protocol-tunnel/drop-threshold/vtp/pps_num"
P_R = "/native/interface/GigabitEthernet/l2protocol-tunnel/shutdown-threshold/cdp/pps_num"
P_S = "/native/interface/GigabitEthernet/l2protocol-tunnel/shutdown-threshold/lldp/pps_num"
P_T = "/native/interface/GigabitEthernet/l2protocol-tunnel/shutdown-threshold/point-to-point/lacp/pps_num"
P_U = "/native/interface/GigabitEthernet/l2protocol-tunnel/shutdown-threshold/point-to-point/pagp/pps_num"
P_V = "/native/interface/GigabitEthernet/l2protocol-tunnel/shutdown-threshold/point-to-point/udld/pps_num"
P_W = "/native/interface/GigabitEthernet/l2protocol-tunnel/shutdown-threshold/vtp/pps_num"
P_X = "/native/interface/GigabitEthernet/lisp/silent-host/pre-auth/vlan"

A = "The backup interface CEM-ACR"
B = "The backup interface Loopback"
C = "The backup interface MFR"
D = "The carrier-delay down msec"
E = "The carrier-delay down seconds"
F = "The carrier-delay up msec"
G = "The carrier-delay up seconds"
H = "The cts sgt-map sgt"
I = "The energywise importance range"
J = "The evpn df-wait-time wait-time"
K = "The evpn df-election wait-time"
L = "The l2protocol lldp drop-threshold"
M = "The l2protocol lacp drop-threshold"
N = "The l2protocol pagp drop-threshold"
O = "The l2protocol udld drop-threshold"
Pp = "The l2protocol stp drop-threshold"
Q = "The l2protocol vtp drop-threshold"
R = "The l2protocol cdp shutdown-threshold"
S = "The l2protocol lldp shutdown-threshold"
T = "The l2protocol lacp shutdown-threshold"
U = "The l2protocol pagp shutdown-threshold"
V = "The l2protocol udld shutdown-threshold"
W = "The l2protocol vtp shutdown-threshold"
X = "The lisp pre-auth vlan"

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


def _rs_profiles291():
    PROFS = []
    def prof(pid, title, rules):
        PROFS.append({"pid": pid, "title": title, "rules": rules})
    prof("P1105", "GigabitEthernet backup carrier-delay-down standard", [
        _rule("backup interface CEM-ACR must not exceed 200", P_A,
              _capq("P1105", 1, A, [0, 1, 100, 199, 200, 200, 201, 255, 200, 100, 200, 201, 0, 201, 228], 200)),
        _rule("backup interface Loopback must be at least 1000000", P_B,
              _floorq("P1105", 2, B, [0, 1, 999999, 1000000, 1000000, 1000001, 2147483647, 1000000, 1000000, 999999, 1000000, 2147483647, 0, 1000001, 1074241823], 1000000)),
        _rule("backup interface MFR must be a multiple of 1000000", P_C,
              _multq("P1105", 3, C, [1000000, 2000000, 3000000, 4000000, 5000000, 1000001, 1000002, 1000003, 6000000, 7000000, 1000004, 8000000, 1000005, 9000000, 10000000], 1000000)),
        _rule("carrier-delay down msec must be exactly 500", P_D,
              _exactq("P1105", 4, D, [500, 0, 500, 500, 499, 500, 501, 1000, 500, 250, 500, 1000, 500, 500, 1], 500)),
    ])
    prof("P1106", "GigabitEthernet carrier-delay cts standard", [
        _rule("carrier-delay down seconds must not exceed 30", P_E,
              _capq("P1106", 1, E, [0, 1, 15, 29, 30, 30, 31, 60, 30, 15, 30, 31, 0, 31, 45], 30)),
        _rule("carrier-delay up msec must be at least 100", P_F,
              _floorq("P1106", 2, F, [0, 1, 99, 100, 100, 101, 1000, 100, 100, 99, 100, 1000, 0, 101, 550], 100)),
        _rule("carrier-delay up seconds must be a multiple of 5", P_G,
              _multq("P1106", 3, G, [5, 10, 15, 20, 25, 6, 7, 8, 30, 35, 9, 40, 10, 45, 50], 5)),
        _rule("cts sgt-map sgt must be exactly 1000", P_H,
              _exactq("P1106", 4, H, [1000, 2, 1000, 1000, 999, 1000, 1001, 65519, 1000, 501, 1000, 65519, 1000, 1000, 3], 1000)),
    ])
    prof("P1107", "GigabitEthernet energywise evpn l2protocol standard", [
        _rule("energywise importance range must not exceed 50", P_I,
              _capq("P1107", 1, I, [1, 2, 25, 49, 50, 50, 51, 100, 50, 25, 50, 51, 1, 51, 75], 50)),
        _rule("evpn df-wait-time wait-time must be at least 3", P_J,
              _floorq("P1107", 2, J, [0, 1, 2, 3, 3, 4, 10, 3, 3, 2, 3, 10, 0, 4, 6], 3)),
        _rule("evpn df-election wait-time must be exactly 5", P_K,
              _exactq("P1107", 3, K, [5, 1, 5, 5, 4, 5, 6, 10, 5, 3, 5, 10, 5, 5, 2], 5)),
        _rule("l2protocol lldp drop-threshold must be a multiple of 100", P_L,
              _multq("P1107", 4, L, [100, 200, 300, 400, 500, 101, 102, 103, 600, 700, 104, 800, 105, 900, 1000], 100)),
    ])
    prof("P1108", "GigabitEthernet l2protocol drop-threshold standard", [
        _rule("l2protocol lacp drop-threshold must not exceed 2048", P_M,
              _capq("P1108", 1, M, [1, 2, 1024, 2047, 2048, 2048, 2049, 4096, 2048, 1024, 2048, 2049, 1, 2049, 3072], 2048)),
        _rule("l2protocol pagp drop-threshold must be at least 1000", P_N,
              _floorq("P1108", 2, N, [1, 2, 999, 1000, 1000, 1001, 4096, 1000, 1000, 999, 1000, 4096, 1, 1001, 2548], 1000)),
        _rule("l2protocol udld drop-threshold must be a multiple of 100", P_O,
              _multq("P1108", 3, O, [100, 200, 300, 400, 500, 101, 102, 103, 600, 700, 104, 800, 105, 900, 1000], 100)),
        _rule("l2protocol stp drop-threshold must be exactly 2048", P_P,
              _exactq("P1108", 4, Pp, [2048, 1, 2048, 2048, 2047, 2048, 2049, 4096, 2048, 1024, 2048, 4096, 2048, 2048, 2], 2048)),
    ])
    prof("P1109", "GigabitEthernet l2protocol vtp shutdown standard", [
        _rule("l2protocol vtp drop-threshold must not exceed 3000", P_Q,
              _capq("P1109", 1, Q, [1, 2, 1500, 2999, 3000, 3000, 3001, 4096, 3000, 1500, 3000, 3001, 1, 3001, 3548], 3000)),
        _rule("l2protocol cdp shutdown-threshold must be at least 500", P_R,
              _floorq("P1109", 2, R, [1, 2, 499, 500, 500, 501, 4096, 500, 500, 499, 500, 4096, 1, 501, 2298], 500)),
        _rule("l2protocol lldp shutdown-threshold must be a multiple of 100", P_S,
              _multq("P1109", 3, S, [100, 200, 300, 400, 500, 101, 102, 103, 600, 700, 104, 800, 105, 900, 1000], 100)),
        _rule("l2protocol lacp shutdown-threshold must be exactly 1024", P_T,
              _exactq("P1109", 4, T, [1024, 1, 1024, 1024, 1023, 1024, 1025, 4096, 1024, 512, 1024, 4096, 1024, 1024, 2], 1024)),
    ])
    prof("P1110", "GigabitEthernet l2protocol shutdown lisp standard", [
        _rule("l2protocol pagp shutdown-threshold must not exceed 2048", P_U,
              _capq("P1110", 1, U, [1, 2, 1024, 2047, 2048, 2048, 2049, 4096, 2048, 1024, 2048, 2049, 1, 2049, 3072], 2048)),
        _rule("l2protocol udld shutdown-threshold must be at least 2000", P_V,
              _floorq("P1110", 2, V, [1, 2, 1999, 2000, 2000, 2001, 4096, 2000, 2000, 1999, 2000, 4096, 1, 2001, 3048], 2000)),
        _rule("l2protocol vtp shutdown-threshold must be a multiple of 100", P_W,
              _multq("P1110", 3, W, [100, 200, 300, 400, 500, 101, 102, 103, 600, 700, 104, 800, 105, 900, 1000], 100)),
        _rule("lisp pre-auth vlan must not exceed 2000", P_X,
              _capq("P1110", 4, X, [1, 2, 1000, 1999, 2000, 2000, 2001, 4094, 2000, 1000, 2000, 2001, 1, 2001, 3047], 2000)),
    ])
    return PROFS


def _rs_profiles_holdout291():
    PROFS = []
    def prof(pid, title, rules):
        PROFS.append({"pid": pid, "title": title, "rules": rules})
    prof("P1111", "GigabitEthernet holdout second pass standard", [
        _rule("backup interface CEM-ACR must be at least 100", P_A,
              _floorq("P1111", 1, A, [0, 1, 99, 100, 100, 101, 255, 100, 100, 99, 100, 255, 0, 101, 177], 100)),
        _rule("carrier-delay down msec must not exceed 750", P_D,
              _capq("P1111", 2, D, [0, 1, 375, 749, 750, 750, 751, 1000, 750, 375, 750, 751, 0, 751, 875], 750)),
        _rule("cts sgt-map sgt must be at least 5000", P_H,
              _floorq("P1111", 3, H, [2, 3, 4999, 5000, 5000, 5001, 65519, 5000, 5000, 4999, 5000, 65519, 2, 5001, 35259], 5000)),
        _rule("l2protocol lldp drop-threshold must be exactly 2048", P_L,
              _exactq("P1111", 4, L, [2048, 1, 2048, 2048, 2047, 2048, 2049, 4096, 2048, 1024, 2048, 4096, 2048, 2048, 2], 2048)),
    ])
    prof("P1112", "GigabitEthernet holdout second pass relation standard", [
        _rule("l2protocol lacp drop-threshold must be at least 500", P_M,
              _floorq("P1112", 1, M, [1, 2, 499, 500, 500, 501, 4096, 500, 500, 499, 500, 4096, 1, 501, 2298], 500)),
        _rule("l2protocol stp drop-threshold must not exceed 1000", P_P,
              _capq("P1112", 2, Pp, [1, 2, 500, 999, 1000, 1000, 1001, 4096, 1000, 500, 1000, 1001, 1, 1001, 2548], 1000)),
        _rule("l2protocol cdp shutdown-threshold must be a multiple of 250", P_R,
              _multq("P1112", 3, R, [250, 500, 750, 1000, 1250, 251, 252, 253, 1500, 1750, 254, 2000, 255, 2250, 2500], 250)),
        _rule("lisp pre-auth vlan must be a multiple of 10", P_X,
              _multq("P1112", 4, X, [10, 20, 30, 40, 50, 11, 12, 13, 60, 70, 14, 80, 15, 90, 100], 10)),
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
    if not batch_guard("rs_gi", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = _rs_records(_rs_profiles291(), "V291-RS", "rs291",
                          "template_instance_v291", facts, revs)
    records, n_dedup = dedupe(records, all_prompts(
        exclude=PARTS / "rs_gi.jsonl"))
    assert_train_clean(records, "rs_gi")
    assign_splits(records, quota=24)
    write_part("rs_gi", records)
    return report("rs_gi", {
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
    out = _rs_records(_rs_profiles_holdout291(), "V291-HRS", "hrs291",
                      "template_instance_v291_holdout", facts, revs)
    for r in out:
        r["split"] = "held_out_v291"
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
PART_NAMES = ("rs_gi",)


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v291 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v291]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v291 parts")
    train_add = sorted((r for r in all_v291 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v291 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v291_additions.jsonl", train_add),
                        ("dev_v291_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/home/hatch/workspace/goals/small-ai-model-for-networking/hidden_files/v291cov/{out_name}")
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
    # v235 added no files (probe-stopped tranche); v236-v290 follow
    for n in range(93, 235):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    for n in range(236, 291):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before94.json")
    after = coverage(base_files + [CORPUS / "train_v291_additions.jsonl",
                                   CORPUS / "dev_v291_additions.jsonl"],
                     "after94.json")
    addendum = {
        "corpus":  "v291 additions (tranche 288, DEPTH, RS, "
                   "GigabitEthernet profiles P1105-P1110 only (second RS pass); "
                   "train/dev only; benchmark v1, corpora v1-v290 "
                   "and holdouts v3-v290 frozen, untouched; no new "
                   "combined file — the v3 combined train remains "
                   "the checkpoint)",
        "generator": "gen_corpus_v291.py",
        "plan": "yang-learn/CORPUS_V291_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V291_LOG.md",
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
        "held_out_v291": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v291.jsonl",
            "overlap":  "zero prompts shared with any v1-v291 "
                        "train/dev file, holdout-v3..v290 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v291_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68248,
            "before_v291_raw": before["covered_strict_count"],
            "before_v291_normalized":
                before["covered_strict_normalized"],
            "with_v291_additions_raw": after["covered_strict_count"],
            "with_v291_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note":  "not computed in this build (same as v4-v93): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "RS verdicts via in-generator declarative "
                      "predicates over pyang facts (v3-v5, v23, "
                      "v25, v27, v29, v31, v33, v44, v46, v62, v64, "
                      "v66, v68, v70, v73, v75, v77, v79, v81, v83, v85, v87, v89, v91, v94, v281-v290 method); every batch independently "
                      "verified by fresh checker code "
                      "(verify_v291_rs.py, verify_v291_holdout.py) "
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
            "Cisco-IOS-XE-ip and Cisco-IOS-XE-umbrella "
            "(probed 2026-12-04 in v61/v65/v76) and for "
            "Cisco-IOS-XE-mdns-gateway (v76) and "
            "Cisco-IOS-XE-track (v78), and the three direct radius-server leaves fail as plain members of their own container (v80), and the five snmp pimstdmib period leaves fail on the Cisco-IOS-XE-multicast:pimstdmib member (v84), and all 19 buffers candidates fail (v86), and the four mac classes and two system mmode classes fail (v88), and the 83 smaller-subtree classes fail (v90), and the whole /native/ip + /native/ipv6 trees fail (v92), and the 64 GigabitEthernet classes fail (v93), and the 55 NO-GO Port-channel-subinterface classes of the v280 companion probe were excluded at plan time (v281-v290 covered 220 of its 238 range classes for RS; the other 18 range classes and its 47 enumeration classes keep their v280 depth), and 24 further selected range classes of the v93 GigabitEthernet supply are in scope for RS in v291 (second RS pass; v94 covered the first 24, the 113 GO classes were built for IV/SR/TE in v93; the other 21 eligible range classes, the 17 width<6 / multi-range / typedef-chained range classes and the 27 enumeration classes keep that depth and are not RS targets here). Extending the library requires "
            "re-validating all prior verdicts and was NOT done.",
            "VRF_DEF_MUST: static routes under ip/route/vrf "
            "require a full /native/vrf definition subtree to "
            "satisfy a cross-tree must; VRF route variants remain "
            "out of IV/SR/TE scope.",
            "PCS_PARENT_MUST: resolved for "
            "Port-channel-subinterface by the v280 companion-state "
            "extension; remains in force for L2LISP-subinterface / "
            "MFR-subinterface (companion parents are reserved "
            "holdout lists).",
            "NO_RENDERER: no deterministic CLI renderer exists "
            "for the new families, so PV was skipped for them."]}
    (CORPUS / "manifest_v291_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v291": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "rs_gi": gen_rs}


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
