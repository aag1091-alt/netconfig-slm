#!/usr/bin/env python3
"""Corpus v298 generator — DEPTH tranche 295 (RS, TenGigabitEthernet interface-native profiles, second pass).

Plan: yang-learn/CORPUS_V298_PLAN.md. Corpus v1–v297 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v298/*.jsonl,
corpus/holdout_v298.jsonl, corpus/train_v298_additions.jsonl,
corpus/dev_v298_additions.jsonl, corpus/manifest_v298_addendum.json.

RS method is v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44/v46/v62/
v64/v66/v68/v70/v73/v75/v77/v79/v81/v83/v85/v87/v89/v91/v94/
v96/v99/v101/v103/v105/v107/v109/v111/v113/v115/v117/v119/v121/
v123/v125/v127/v129/v131/v133/v135/v137/v139/v141/v143/v145/
v147/v149/v151/v153/v155/v157/v159/v161/v163/v165/v167/v169/
v171/v173/v175/v177/v179-v297's, unchanged:
hand-authored deployment profiles (P1152–P1157 train, P1158/P1159
holdout) embedded in the prompt; each rule is a declarative
predicate over TenGigabitEthernet interface-native leaves whose base facts come ONLY
from pyang (wide load, via gen_corpus_v4.wide_facts / the v104
classes() table). Source modules are resolved through the
transparent-to-full path index with a src_modules_any fallback
(the v45 _src_for pattern). Profile verdicts are computed by the
in-generator predicates and re-evaluated independently by
verify_v298_rs.py / verify_v298_holdout.py (fresh code that
parses the rule text and tested value(s) back out of each
prompt). Holdout-v298 (P1158/P1159) are generated BEFORE the
train part and its profile ids never appear in train/dev
(asserted). Every profile targets DISTINCT leaves within itself
(the v23 P32 collision lesson). Supply note (plan §1): the v104 GO
set carries 113 classes (86 range / 27 enumeration); this
tranche is the SECOND RS pass over that supply (the
v282–v297 multi-pass precedent): it RS-targets the FIRST 24
eligible range classes remaining after the v105 pass,
disjoint from the 24 v105 leaves (21 eligible classes remain
for a third pass; the 17 range classes excluded under the
selection rule and all enumeration classes keep their
v104 IV/SR/TE depth); the 24 rule slots cover 24 distinct leaves,
every leaf in exactly 1 train profile, so no leaf is reused
within or across train profiles; the holdout profiles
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
PARTS = CORPUS / "parts_v298"
HOLDOUT_FILE = CORPUS / "holdout_v298.jsonl"

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v298_" not in p.name and p.name != "holdout_v298.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v298":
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
    """Holdout profiles P1158/P1159 never appear in train/dev."""
    for r in records:
        blob = r["prompt"] + r["completion"]
        for pid in ("P1158", "P1159"):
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


# ------------------------------------------------- v104 paths (second RS pass)
# The 24 RS-targeted range leaves (plan §1) — the first 24 of
# the 45 eligible range classes of the v104 classes() table
# remaining after the v105 pass, in table order, transparent
# paths verbatim from that table (re-derived 2026-12-14:
# exactly 113 classes, 86 range / 27 enumeration, matching
# the v104 derivation; 17 further range classes are excluded
# under the selection rule (1 width<6, 16 multi-range/typedef)
# and 21 eligible classes remain for the third pass).
P_A = "/native/interface/TenGigabitEthernet/backup/interface/CEM-ACR"
P_B = "/native/interface/TenGigabitEthernet/backup/interface/Loopback"
P_C = "/native/interface/TenGigabitEthernet/backup/interface/MFR"
P_D = "/native/interface/TenGigabitEthernet/carrier-delay/down/msec"
P_E = "/native/interface/TenGigabitEthernet/carrier-delay/down/seconds"
P_F = "/native/interface/TenGigabitEthernet/carrier-delay/up/msec"
P_G = "/native/interface/TenGigabitEthernet/carrier-delay/up/seconds"
P_H = "/native/interface/TenGigabitEthernet/cts/role-based/sgt-map/sgt"
P_I = "/native/interface/TenGigabitEthernet/energywise/level/recurrence/importance/range"
P_J = "/native/interface/TenGigabitEthernet/evpn/ethernet-segment/df-election-new/df-wait-time/wait-time"
P_K = "/native/interface/TenGigabitEthernet/evpn/ethernet-segment/df-election/wait-time"
P_L = "/native/interface/TenGigabitEthernet/l2protocol-tunnel/drop-threshold/lldp/pps_num"
P_M = "/native/interface/TenGigabitEthernet/l2protocol-tunnel/drop-threshold/point-to-point/lacp/pps_num"
P_N = "/native/interface/TenGigabitEthernet/l2protocol-tunnel/drop-threshold/point-to-point/pagp/pps_num"
P_O = "/native/interface/TenGigabitEthernet/l2protocol-tunnel/drop-threshold/point-to-point/udld/pps_num"
P_P = "/native/interface/TenGigabitEthernet/l2protocol-tunnel/drop-threshold/stp/pps_num"
P_Q = "/native/interface/TenGigabitEthernet/l2protocol-tunnel/drop-threshold/vtp/pps_num"
P_R = "/native/interface/TenGigabitEthernet/l2protocol-tunnel/shutdown-threshold/cdp/pps_num"
P_S = "/native/interface/TenGigabitEthernet/l2protocol-tunnel/shutdown-threshold/lldp/pps_num"
P_T = "/native/interface/TenGigabitEthernet/l2protocol-tunnel/shutdown-threshold/point-to-point/lacp/pps_num"
P_U = "/native/interface/TenGigabitEthernet/l2protocol-tunnel/shutdown-threshold/point-to-point/pagp/pps_num"
P_V = "/native/interface/TenGigabitEthernet/l2protocol-tunnel/shutdown-threshold/point-to-point/udld/pps_num"
P_W = "/native/interface/TenGigabitEthernet/l2protocol-tunnel/shutdown-threshold/vtp/pps_num"
P_X = "/native/interface/TenGigabitEthernet/lisp/silent-host/pre-auth/vlan"

A = "The backup interface CEM-ACR"
B = "The backup interface Loopback"
C = "The backup interface MFR"
D = "The carrier-delay down msec"
E = "The carrier-delay down seconds"
F = "The carrier-delay up msec"
G = "The carrier-delay up seconds"
H = "The cts sgt-map sgt"
I = "The energywise recurrence range"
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
X = "The lisp silent-host vlan"



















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


def _rs_profiles298():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P1152", "tengig backup carrier second pass standard", [
        _rule("backup interface CEM-ACR must not exceed 200", P_A,
              _capq("P1152", 1, A, [0, 1, 100, 199, 200, 200, 201, 255, 200, 100, 200, 201, 0, 201, 228], 200)),
        _rule("backup interface Loopback must be at least 1000000", P_B,
              _floorq("P1152", 2, B, [0, 1, 999999, 1000000, 1000000, 1000001, 2147483647, 1000000, 1000000, 999999, 1000000, 2147483647, 0, 1000001, 1074241823], 1000000)),
        _rule("backup interface MFR must not exceed 1000000000", P_C,
              _capq("P1152", 3, C, [0, 1, 500000000, 999999999, 1000000000, 1000000000, 1000000001, 2147483647, 1000000000, 500000000, 1000000000, 1000000001, 0, 1000000001, 1573741824], 1000000000)),
        _rule("carrier-delay down msec must not exceed 500", P_D,
              _capq("P1152", 4, D, [0, 1, 250, 499, 500, 500, 501, 1000, 500, 250, 500, 501, 0, 501, 750], 500)),
    ])
    prof("P1153", "tengig carrier cts second pass standard", [
        _rule("carrier-delay down seconds must be at least 10", P_E,
              _floorq("P1153", 1, E, [0, 1, 9, 10, 10, 11, 60, 10, 10, 9, 10, 60, 0, 11, 35], 10)),
        _rule("carrier-delay up msec must be a multiple of 100", P_F,
              _multq("P1153", 2, F, [100, 200, 300, 400, 500, 101, 102, 103, 600, 700, 104, 800, 105, 900, 1000], 100)),
        _rule("carrier-delay up seconds must be exactly 30", P_G,
              _exactq("P1153", 3, G, [30, 0, 30, 30, 29, 30, 31, 60, 30, 15, 30, 60, 30, 30, 1], 30)),
        _rule("cts sgt-map sgt must not exceed 60000", P_H,
              _capq("P1153", 4, H, [2, 3, 30001, 59999, 60000, 60000, 60001, 65519, 60000, 30001, 60000, 60001, 2, 60001, 62760], 60000)),
    ])
    prof("P1154", "tengig energy evpn l2 drop second pass standard", [
        _rule("energywise recurrence range must be at least 50", P_I,
              _floorq("P1154", 1, I, [1, 2, 49, 50, 50, 51, 100, 50, 50, 49, 50, 100, 1, 51, 75], 50)),
        _rule("evpn df-wait-time wait-time must not exceed 8", P_J,
              _capq("P1154", 2, J, [0, 1, 4, 7, 8, 8, 9, 10, 8, 4, 8, 9, 0, 9, 9], 8)),
        _rule("evpn df-election wait-time must be at least 5", P_K,
              _floorq("P1154", 3, K, [1, 2, 4, 5, 5, 6, 10, 5, 5, 4, 5, 10, 1, 6, 7], 5)),
        _rule("l2protocol lldp drop-threshold must not exceed 2000", P_L,
              _capq("P1154", 4, L, [1, 2, 1000, 1999, 2000, 2000, 2001, 4096, 2000, 1000, 2000, 2001, 1, 2001, 3048], 2000)),
    ])
    prof("P1155", "tengig l2 drop second pass standard", [
        _rule("l2protocol lacp drop-threshold must be at least 1000", P_M,
              _floorq("P1155", 1, M, [1, 2, 999, 1000, 1000, 1001, 4096, 1000, 1000, 999, 1000, 4096, 1, 1001, 2548], 1000)),
        _rule("l2protocol pagp drop-threshold must be a multiple of 100", P_N,
              _multq("P1155", 2, N, [100, 200, 300, 400, 500, 101, 102, 103, 600, 700, 104, 800, 105, 900, 1000], 100)),
        _rule("l2protocol udld drop-threshold must not exceed 3000", P_O,
              _capq("P1155", 3, O, [1, 2, 1500, 2999, 3000, 3000, 3001, 4096, 3000, 1500, 3000, 3001, 1, 3001, 3548], 3000)),
        _rule("l2protocol stp drop-threshold must be at least 500", P_P,
              _floorq("P1155", 4, Pp, [1, 2, 499, 500, 500, 501, 4096, 500, 500, 499, 500, 4096, 1, 501, 2298], 500)),
    ])
    prof("P1156", "tengig l2 shutdown second pass standard", [
        _rule("l2protocol vtp drop-threshold must not exceed 1000", P_Q,
              _capq("P1156", 1, Q, [1, 2, 500, 999, 1000, 1000, 1001, 4096, 1000, 500, 1000, 1001, 1, 1001, 2548], 1000)),
        _rule("l2protocol cdp shutdown-threshold must be at least 2000", P_R,
              _floorq("P1156", 2, R, [1, 2, 1999, 2000, 2000, 2001, 4096, 2000, 2000, 1999, 2000, 4096, 1, 2001, 3048], 2000)),
        _rule("l2protocol lldp shutdown-threshold must be a multiple of 250", P_S,
              _multq("P1156", 3, S, [250, 500, 750, 1000, 1250, 251, 252, 253, 1500, 1750, 254, 2000, 255, 2250, 2500], 250)),
        _rule("l2protocol lacp shutdown-threshold must not exceed 3500", P_T,
              _capq("P1156", 4, T, [1, 2, 1750, 3499, 3500, 3500, 3501, 4096, 3500, 1750, 3500, 3501, 1, 3501, 3798], 3500)),
    ])
    prof("P1157", "tengig l2 shutdown lisp second pass standard", [
        _rule("l2protocol pagp shutdown-threshold must be at least 100", P_U,
              _floorq("P1157", 1, U, [1, 2, 99, 100, 100, 101, 4096, 100, 100, 99, 100, 4096, 1, 101, 2098], 100)),
        _rule("l2protocol udld shutdown-threshold must not exceed 2500", P_V,
              _capq("P1157", 2, V, [1, 2, 1250, 2499, 2500, 2500, 2501, 4096, 2500, 1250, 2500, 2501, 1, 2501, 3298], 2500)),
        _rule("l2protocol vtp shutdown-threshold must be a multiple of 200", P_W,
              _multq("P1157", 3, W, [200, 400, 600, 800, 1000, 201, 202, 203, 1200, 1400, 204, 1600, 205, 1800, 2000], 200)),
        _rule("lisp silent-host vlan must not exceed 2000", P_X,
              _capq("P1157", 4, X, [1, 2, 1000, 1999, 2000, 2000, 2001, 4094, 2000, 1000, 2000, 2001, 1, 2001, 3047], 2000)),
    ])
    return P


def _rs_profiles_holdout298():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P1158", "tengig holdout second pass standard", [
        _rule("backup interface CEM-ACR must be at least 100", P_A,
              _floorq("P1158", 1, A, [0, 1, 99, 100, 100, 101, 255, 100, 100, 99, 100, 255, 0, 101, 177], 100)),
        _rule("carrier-delay down msec must be at least 100", P_D,
              _floorq("P1158", 2, D, [0, 1, 99, 100, 100, 101, 1000, 100, 100, 99, 100, 1000, 0, 101, 550], 100)),
        _rule("cts sgt-map sgt must be at least 10000", P_H,
              _floorq("P1158", 3, H, [2, 3, 9999, 10000, 10000, 10001, 65519, 10000, 10000, 9999, 10000, 65519, 2, 10001, 37759], 10000)),
        _rule("l2protocol lldp drop-threshold must be at least 500", P_L,
              _floorq("P1158", 4, L, [1, 2, 499, 500, 500, 501, 4096, 500, 500, 499, 500, 4096, 1, 501, 2298], 500)),
    ])
    prof("P1159", "tengig holdout second pass relation standard", [
        _rule("backup interface MFR must be at least 500000000", P_C,
              _floorq("P1159", 1, C, [0, 1, 499999999, 500000000, 500000000, 500000001, 2147483647, 500000000, 500000000, 499999999, 500000000, 2147483647, 0, 500000001, 1323741823], 500000000)),
        _rule("carrier-delay up msec must not exceed 800", P_F,
              _capq("P1159", 2, F, [0, 1, 400, 799, 800, 800, 801, 1000, 800, 400, 800, 801, 0, 801, 900], 800)),
        _rule("l2protocol stp drop-threshold must not exceed 3000", P_P,
              _capq("P1159", 3, Pp, [1, 2, 1500, 2999, 3000, 3000, 3001, 4096, 3000, 1500, 3000, 3001, 1, 3001, 3548], 3000)),
        _rule("lisp silent-host vlan must be at least 1000", P_X,
              _floorq("P1159", 4, X, [1, 2, 999, 1000, 1000, 1001, 4094, 1000, 1000, 999, 1000, 4094, 1, 1001, 2547], 1000)),
    ])
    return P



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
    if not batch_guard("rs_tengig", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = _rs_records(_rs_profiles298(), "V298-RS", "rs298",
                          "template_instance_v298", facts, revs)
    records, n_dedup = dedupe(records, all_prompts(
        exclude=PARTS / "rs_tengig.jsonl"))
    assert_train_clean(records, "rs_tengig")
    assign_splits(records, quota=24)
    write_part("rs_tengig", records)
    return report("rs_tengig", {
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
    out = _rs_records(_rs_profiles_holdout298(), "V298-HRS", "hrs298",
                      "template_instance_v298_holdout", facts, revs)
    for r in out:
        r["split"] = "held_out_v298"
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
PART_NAMES = ("rs_tengig",)


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v298 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v298]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v298 parts")
    train_add = sorted((r for r in all_v298 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v298 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v298_additions.jsonl", train_add),
                        ("dev_v298_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/home/hatch/workspace/goals/small-ai-model-for-networking/hidden_files/v298cov/{out_name}")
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
    # v235 added no files (probe-stopped tranche); v236-v297 follow
    for n in range(93, 235):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    for n in range(236, 298):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before296.json")
    after = coverage(base_files + [CORPUS / "train_v298_additions.jsonl",
                                   CORPUS / "dev_v298_additions.jsonl"],
                     "after296.json")
    addendum = {
        "corpus":  "v298 additions (tranche 295, DEPTH, RS, "
                   "TenGigabitEthernet interface-native profiles P1152-P1157 only (second RS pass); "
                   "train/dev only; benchmark v1, corpora v1-v297 "
                   "and holdouts v3-v297 frozen, untouched; no new "
                   "combined file — the v3 combined train remains "
                   "the checkpoint)",
        "generator": "gen_corpus_v298.py",
        "plan": "yang-learn/CORPUS_V298_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V298_LOG.md",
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
        "held_out_v298": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v298.jsonl",
            "overlap":  "zero prompts shared with any v1-v298 "
                        "train/dev file, holdout-v3..v297 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v298_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68248,
            "before_v298_raw": before["covered_strict_count"],
            "before_v298_normalized":
                before["covered_strict_normalized"],
            "with_v298_additions_raw": after["covered_strict_count"],
            "with_v298_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note":  "not computed in this build (same as v4-v297): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "RS verdicts via in-generator declarative "
                      "predicates over pyang facts (v3-v5, v23, "
                      "v25, v27, v29, v31, v33, v44, v46, v62, v64, "
                      "v66, v68, v70, v73, v75, v77, v79, v81, v83, v85, v87, v89, v91, v94, v96, v281-v297 method); every batch independently "
                      "verified by fresh checker code "
                      "(verify_v298_rs.py, verify_v298_holdout.py) "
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
            "Cisco-IOS-XE-track (v78), and the three direct radius-server leaves fail as plain members of their own container (v80), and the five snmp pimstdmib period leaves fail on the Cisco-IOS-XE-multicast:pimstdmib member (v84), and all 19 buffers candidates fail (v86), and the four mac classes and two system mmode classes fail (v88), and the 83 smaller-subtree classes fail (v90), and the whole /native/ip + /native/ipv6 trees fail (v92), and the 64 GigabitEthernet classes fail (v93), and the four ospfv3 multi-area-id-cost classes reject leaf-omitted SR/TE states (v95), and the first 24 of the 45 remaining selected range classes of the v104 TenGigabitEthernet interface-native supply are in scope for RS in v298 (second RS pass; v105 covered the first 24, the 113 GO classes were built for IV/SR/TE in v104; 21 eligible classes remain for a third pass, and the 17 range classes excluded under the selection rule (1 width<6, 16 multi-range/typedef) and all 27 enumeration classes keep that depth and are not RS targets here). Extending the library requires "
            "re-validating all prior verdicts and was NOT done.",
            "VRF_DEF_MUST: static routes under ip/route/vrf "
            "require a full /native/vrf definition subtree to "
            "satisfy a cross-tree must; VRF route variants remain "
            "out of IV/SR/TE scope.",
            "NO_RENDERER: no deterministic CLI renderer exists "
            "for the new families, so PV was skipped for them."]}
    (CORPUS / "manifest_v298_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v298": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "rs_tengig": gen_rs}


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
