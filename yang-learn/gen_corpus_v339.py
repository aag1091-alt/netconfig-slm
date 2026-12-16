#!/usr/bin/env python3
"""Corpus v339 generator — DEPTH tranche 336 (RS, AppGigabitEthernet interface-native profiles, full pass).

Plan: yang-learn/CORPUS_V339_PLAN.md. Corpus v1–v338 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v339/*.jsonl,
corpus/holdout_v339.jsonl, corpus/train_v339_additions.jsonl,
corpus/dev_v339_additions.jsonl, corpus/manifest_v339_addendum.json.

RS method is v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44/v46/v62/
v64/v66/v68/v70/v73/v75/v77/v79/v81/v83/v85/v87/v89/v91/v94/v96/
v99/v101/v103/v105/v107/v109/v111/v113/v115/v117/v119/v121/
v123/v125/v127/v129/v131/v133/v135/v137/v139/v141/v143/v145/
v147/v149/v151/v153/v155/v157/v159/v161/v163/v165/v167/v169/
v171/v173/v175/v177/v179-v338's, unchanged:
hand-authored deployment profiles (P1430–P1441 train, P1442/P1443
holdout) embedded in the prompt; each rule is a declarative
predicate over AppGigabitEthernet interface-native leaves whose base facts come ONLY
from pyang (wide load, via gen_corpus_v4.wide_facts / the v164
classes() table). Source modules are resolved through the
transparent-to-full path index with a src_modules_any fallback
(the v45 _src_for pattern). Profile verdicts are computed by the
in-generator predicates and re-evaluated independently by
verify_v339_rs.py / verify_v339_holdout.py (fresh code that
parses the rule text and tested value(s) back out of each
prompt). Holdout-v339 (P1442/P1443) are generated BEFORE the
train part and its profile ids never appear in train/dev
(asserted). Every profile targets DISTINCT leaves within itself
(the v23 P32 collision lesson). Supply note (plan §1): the v164 GO
set carries 113 classes (86 range / 27 enumeration); this
tranche is the SECOND and FINAL RS pass over that supply, FULL-SUPPLY (the
v282–v338 multi-pass precedent): it RS-targets ALL 45
eligible range classes remaining after the v165 pass,
disjoint from the 24 v165 leaves (no eligible classes remain
after this pass; the 17 range classes excluded under the
selection rule and all enumeration classes keep their
v164 IV/SR/TE depth); the 45 rule slots cover 45 distinct leaves,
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
PARTS = CORPUS / "parts_v339"
HOLDOUT_FILE = CORPUS / "holdout_v339.jsonl"

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v339_" not in p.name and p.name != "holdout_v339.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v339":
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
    """Holdout profiles P1442/P1443 never appear in train/dev."""
    for r in records:
        blob = r["prompt"] + r["completion"]
        for pid in ("P1442", "P1443"):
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


# ------------------------------------------------- v164 paths (second/final RS pass, full-supply)
# The 45 RS-targeted range leaves (plan §1) — ALL of
# the 45 eligible range classes of the v164 classes() table
# remaining after the v165 pass, in table order, transparent
# paths verbatim from that table (re-derived 2026-12-16:
# exactly 113 classes, 86 range / 27 enumeration, matching
# the v164 derivation; 17 further range classes are excluded
# under the selection rule (1 width<6, 16 multi-range/typedef)
# and no eligible classes remain after this pass).
P_A = "/native/interface/AppGigabitEthernet/backup/interface/CEM-ACR"
P_B = "/native/interface/AppGigabitEthernet/backup/interface/Loopback"
P_C = "/native/interface/AppGigabitEthernet/backup/interface/MFR"
P_D = "/native/interface/AppGigabitEthernet/carrier-delay/down/msec"
P_E = "/native/interface/AppGigabitEthernet/carrier-delay/down/seconds"
P_F = "/native/interface/AppGigabitEthernet/carrier-delay/up/msec"
P_G = "/native/interface/AppGigabitEthernet/carrier-delay/up/seconds"
P_H = "/native/interface/AppGigabitEthernet/cts/role-based/sgt-map/sgt"
P_I = "/native/interface/AppGigabitEthernet/energywise/level/recurrence/importance/range"
P_J = "/native/interface/AppGigabitEthernet/evpn/ethernet-segment/df-election-new/df-wait-time/wait-time"
P_K = "/native/interface/AppGigabitEthernet/evpn/ethernet-segment/df-election/wait-time"
P_L = "/native/interface/AppGigabitEthernet/l2protocol-tunnel/drop-threshold/lldp/pps_num"
P_M = "/native/interface/AppGigabitEthernet/l2protocol-tunnel/drop-threshold/point-to-point/lacp/pps_num"
P_N = "/native/interface/AppGigabitEthernet/l2protocol-tunnel/drop-threshold/point-to-point/pagp/pps_num"
P_O = "/native/interface/AppGigabitEthernet/l2protocol-tunnel/drop-threshold/point-to-point/udld/pps_num"
P_P = "/native/interface/AppGigabitEthernet/l2protocol-tunnel/drop-threshold/stp/pps_num"
P_Q = "/native/interface/AppGigabitEthernet/l2protocol-tunnel/drop-threshold/vtp/pps_num"
P_R = "/native/interface/AppGigabitEthernet/l2protocol-tunnel/shutdown-threshold/cdp/pps_num"
P_S = "/native/interface/AppGigabitEthernet/l2protocol-tunnel/shutdown-threshold/lldp/pps_num"
P_T = "/native/interface/AppGigabitEthernet/l2protocol-tunnel/shutdown-threshold/point-to-point/lacp/pps_num"
P_U = "/native/interface/AppGigabitEthernet/l2protocol-tunnel/shutdown-threshold/point-to-point/pagp/pps_num"
P_V = "/native/interface/AppGigabitEthernet/l2protocol-tunnel/shutdown-threshold/point-to-point/udld/pps_num"
P_W = "/native/interface/AppGigabitEthernet/l2protocol-tunnel/shutdown-threshold/vtp/pps_num"
P_X = "/native/interface/AppGigabitEthernet/lisp/silent-host/pre-auth/vlan"

A = "The backup interface CEM-ACR"
B = "The backup interface Loopback"
C = "The backup interface MFR"
D = "The carrier-delay down msec"
E = "The carrier-delay down seconds"
F = "The carrier-delay up msec"
G = "The carrier-delay up seconds"
H = "The cts role-based sgt"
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

# --- second block: the further 21 leaves (the v334 design over
# the AppGigabitEthernet counterpart supply), renamed P_Y/P_Z/P_AA-P_AS
P_Y = "/native/interface/AppGigabitEthernet/mpls/traffic-eng/administrative-weight"
P_Z = "/native/interface/AppGigabitEthernet/mpls/traffic-eng/backup-path/Tunnel/name"
P_AA = "/native/interface/AppGigabitEthernet/pagp/port-priority"
P_AB = "/native/interface/AppGigabitEthernet/plim/qos/input/map/ip/precedence/precedence-value1"
P_AC = "/native/interface/AppGigabitEthernet/plim/qos/input/map/ip/precedence/precedence-value2"
P_AD = "/native/interface/AppGigabitEthernet/plim/qos/input/map/ip/precedence/precedence-value3"
P_AE = "/native/interface/AppGigabitEthernet/plim/qos/input/map/ip/precedence/precedence-value4"
P_AF = "/native/interface/AppGigabitEthernet/plim/qos/input/map/ip/precedence/precedence-value5"
P_AG = "/native/interface/AppGigabitEthernet/plim/qos/input/map/ip/precedence/precedence-value6"
P_AH = "/native/interface/AppGigabitEthernet/plim/qos/input/map/ip/precedence/precedence-value7"
P_AI = "/native/interface/AppGigabitEthernet/plim/qos/input/map/ip/precedence/precedence-value8"
P_AJ = "/native/interface/AppGigabitEthernet/plim/qos/input/queue_new/strict-priority/pause/threshold"
P_AK = "/native/interface/AppGigabitEthernet/plim/qos/input/queue_new/zero/pause/threshold"
P_AL = "/native/interface/AppGigabitEthernet/srr-queue/bandwidth/share/weight2"
P_AM = "/native/interface/AppGigabitEthernet/srr-queue/bandwidth/share/weight3"
P_AN = "/native/interface/AppGigabitEthernet/srr-queue/bandwidth/share/weight4"
P_AO = "/native/interface/AppGigabitEthernet/switchport-config/switchport/port-security-config/port-security/maxcount/max-addresses"
P_AP = "/native/interface/AppGigabitEthernet/switchport-config/switchport/private-vlan/trunk/native/vlan/vlans"
P_AQ = "/native/interface/AppGigabitEthernet/uplink-extension/interface/CEM-ACR"
P_AR = "/native/interface/AppGigabitEthernet/uplink-extension/interface/Loopback"
P_AS = "/native/interface/AppGigabitEthernet/uplink-extension/interface/MFR"

Y = "The mpls administrative-weight"
Z = "The mpls backup-path Tunnel name"
AA = "The pagp port-priority"
AB = "The plim precedence-value1"
AC = "The plim precedence-value2"
AD = "The plim precedence-value3"
AE = "The plim precedence-value4"
AF = "The plim precedence-value5"
AG = "The plim precedence-value6"
AH = "The plim precedence-value7"
AI = "The plim precedence-value8"
AJ = "The plim strict-priority pause threshold"
AK = "The plim zero pause threshold"
AL = "The srr-queue share weight2"
AM = "The srr-queue share weight3"
AN = "The srr-queue share weight4"
AO = "The switchport port-security max-addresses"
AP = "The switchport private-vlan trunk native vlans"
AQ = "The uplink-extension interface CEM-ACR"
AR = "The uplink-extension interface Loopback"
AS = "The uplink-extension interface MFR"

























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


def _rs_profiles339():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P1430", "appgigabitethernet backup carrier full pass standard", [
        _rule("backup interface CEM-ACR must not exceed 200", P_A,
              _capq("P1430", 1, A, [0, 1, 100, 199, 200, 200, 201, 255, 200, 100, 200, 201, 0, 201, 228], 200)),
        _rule("backup interface Loopback must be at least 1000000", P_B,
              _floorq("P1430", 2, B, [0, 1, 999999, 1000000, 1000000, 1000001, 2147483647, 1000000, 1000000, 999999, 1000000, 2147483647, 0, 1000001, 1074241823], 1000000)),
        _rule("backup interface MFR must not exceed 1000000000", P_C,
              _capq("P1430", 3, C, [0, 1, 500000000, 999999999, 1000000000, 1000000000, 1000000001, 2147483647, 1000000000, 500000000, 1000000000, 1000000001, 0, 1000000001, 1573741824], 1000000000)),
        _rule("carrier-delay down msec must not exceed 500", P_D,
              _capq("P1430", 4, D, [0, 1, 250, 499, 500, 500, 501, 1000, 500, 250, 500, 501, 0, 501, 750], 500)),
    ])
    prof("P1431", "appgigabitethernet carrier cts full pass standard", [
        _rule("carrier-delay down seconds must be at least 10", P_E,
              _floorq("P1431", 1, E, [0, 1, 9, 10, 10, 11, 60, 10, 10, 9, 10, 60, 0, 11, 35], 10)),
        _rule("carrier-delay up msec must be a multiple of 100", P_F,
              _multq("P1431", 2, F, [100, 200, 300, 400, 500, 101, 102, 103, 600, 700, 104, 800, 105, 900, 1000], 100)),
        _rule("carrier-delay up seconds must be exactly 30", P_G,
              _exactq("P1431", 3, G, [30, 0, 30, 30, 29, 30, 31, 60, 30, 15, 30, 60, 30, 30, 1], 30)),
        _rule("cts role-based sgt must be at least 10000", P_H,
              _floorq("P1431", 4, H, [2, 3, 9999, 10000, 10000, 10001, 65519, 10000, 10000, 9999, 10000, 65519, 2, 10001, 37759], 10000)),
    ])
    prof("P1432", "appgigabitethernet energy evpn l2 drop full pass standard", [
        _rule("energywise recurrence range must be at least 50", P_I,
              _floorq("P1432", 1, I, [1, 2, 49, 50, 50, 51, 100, 50, 50, 49, 50, 100, 1, 51, 75], 50)),
        _rule("evpn df-wait-time wait-time must not exceed 8", P_J,
              _capq("P1432", 2, J, [0, 1, 4, 7, 8, 8, 9, 10, 8, 4, 8, 9, 0, 9, 9], 8)),
        _rule("evpn df-election wait-time must be at least 5", P_K,
              _floorq("P1432", 3, K, [1, 2, 4, 5, 5, 6, 10, 5, 5, 4, 5, 10, 1, 6, 7], 5)),
        _rule("l2protocol lldp drop-threshold must not exceed 2000", P_L,
              _capq("P1432", 4, L, [1, 2, 1000, 1999, 2000, 2000, 2001, 4096, 2000, 1000, 2000, 2001, 1, 2001, 3048], 2000)),
    ])
    prof("P1433", "appgigabitethernet l2 drop full pass standard", [
        _rule("l2protocol lacp drop-threshold must be at least 1000", P_M,
              _floorq("P1433", 1, M, [1, 2, 999, 1000, 1000, 1001, 4096, 1000, 1000, 999, 1000, 4096, 1, 1001, 2548], 1000)),
        _rule("l2protocol pagp drop-threshold must be a multiple of 100", P_N,
              _multq("P1433", 2, N, [100, 200, 300, 400, 500, 101, 102, 103, 600, 700, 104, 800, 105, 900, 1000], 100)),
        _rule("l2protocol udld drop-threshold must not exceed 3000", P_O,
              _capq("P1433", 3, O, [1, 2, 1500, 2999, 3000, 3000, 3001, 4096, 3000, 1500, 3000, 3001, 1, 3001, 3548], 3000)),
        _rule("l2protocol stp drop-threshold must be at least 500", P_P,
              _floorq("P1433", 4, Pp, [1, 2, 499, 500, 500, 501, 4096, 500, 500, 499, 500, 4096, 1, 501, 2298], 500)),
    ])
    prof("P1434", "appgigabitethernet l2 drop shutdown full pass standard", [
        _rule("l2protocol vtp drop-threshold must not exceed 1000", P_Q,
              _capq("P1434", 1, Q, [1, 2, 500, 999, 1000, 1000, 1001, 4096, 1000, 500, 1000, 1001, 1, 1001, 2548], 1000)),
        _rule("l2protocol cdp shutdown-threshold must be at least 2000", P_R,
              _floorq("P1434", 2, R, [1, 2, 1999, 2000, 2000, 2001, 4096, 2000, 2000, 1999, 2000, 4096, 1, 2001, 3048], 2000)),
        _rule("l2protocol lldp shutdown-threshold must be a multiple of 250", P_S,
              _multq("P1434", 3, S, [250, 500, 750, 1000, 1250, 251, 252, 253, 1500, 1750, 254, 2000, 255, 2250, 2500], 250)),
        _rule("l2protocol lacp shutdown-threshold must not exceed 3500", P_T,
              _capq("P1434", 4, T, [1, 2, 1750, 3499, 3500, 3500, 3501, 4096, 3500, 1750, 3500, 3501, 1, 3501, 3798], 3500)),
    ])
    prof("P1435", "appgigabitethernet l2 shutdown lisp full pass standard", [
        _rule("l2protocol pagp shutdown-threshold must be at least 100", P_U,
              _floorq("P1435", 1, U, [1, 2, 99, 100, 100, 101, 4096, 100, 100, 99, 100, 4096, 1, 101, 2098], 100)),
        _rule("l2protocol udld shutdown-threshold must not exceed 2500", P_V,
              _capq("P1435", 2, V, [1, 2, 1250, 2499, 2500, 2500, 2501, 4096, 2500, 1250, 2500, 2501, 1, 2501, 3298], 2500)),
        _rule("l2protocol vtp shutdown-threshold must be a multiple of 200", P_W,
              _multq("P1435", 3, W, [200, 400, 600, 800, 1000, 201, 202, 203, 1200, 1400, 204, 1600, 205, 1800, 2000], 200)),
        _rule("lisp silent-host vlan must not exceed 2000", P_X,
              _capq("P1435", 4, X, [1, 2, 1000, 1999, 2000, 2000, 2001, 4094, 2000, 1000, 2000, 2001, 1, 2001, 3047], 2000)),
    ])
    prof("P1436", "appgigabitethernet mpls pagp precedence full pass standard", [
        _rule("mpls administrative-weight must not exceed 2000000000", P_Y,
              _capq("P1436", 1, Y, [0, 1, 1000000000, 1999999999, 2000000000, 2000000000, 2000000001, 4294967295, 2000000000, 1000000000, 2000000000, 2000000001, 0, 2000000001, 3147483648], 2000000000)),
        _rule("mpls backup-path Tunnel name must be at least 1000000", P_Z,
              _floorq("P1436", 2, Z, [0, 1, 999999, 1000000, 1000000, 1000001, 2147483647, 1000000, 1000000, 999999, 1000000, 2147483647, 0, 1000001, 1074241823], 1000000)),
        _rule("pagp port-priority must be a multiple of 10", P_AA,
              _multq("P1436", 3, AA, [10, 20, 30, 40, 50, 11, 12, 13, 60, 70, 14, 80, 15, 90, 100], 10)),
        _rule("plim precedence-value1 must be exactly 3", P_AB,
              _exactq("P1436", 4, AB, [3, 0, 3, 3, 2, 3, 4, 7, 3, 1, 3, 7, 3, 3, 1], 3)),
    ])
    prof("P1437", "appgigabitethernet plim precedence full pass standard", [
        _rule("plim precedence-value2 must not exceed 5", P_AC,
              _capq("P1437", 1, AC, [0, 1, 2, 4, 5, 5, 6, 7, 5, 2, 5, 6, 0, 6, 6], 5)),
        _rule("plim precedence-value3 must be at least 2", P_AD,
              _floorq("P1437", 2, AD, [0, 1, 1, 2, 2, 3, 7, 2, 2, 1, 2, 7, 0, 3, 4], 2)),
        _rule("plim precedence-value4 must be exactly 4", P_AE,
              _exactq("P1437", 3, AE, [4, 0, 4, 4, 3, 4, 5, 7, 4, 2, 4, 7, 4, 4, 1], 4)),
        _rule("plim precedence-value5 must not exceed 6", P_AF,
              _capq("P1437", 4, AF, [0, 1, 3, 5, 6, 6, 7, 7, 6, 3, 6, 7, 0, 7, 7], 6)),
    ])
    prof("P1438", "appgigabitethernet plim precedence queue full pass standard", [
        _rule("plim precedence-value6 must be at least 1", P_AG,
              _floorq("P1438", 1, AG, [0, 1, 0, 1, 1, 2, 7, 1, 1, 0, 1, 7, 0, 2, 4], 1)),
        _rule("plim precedence-value7 must be exactly 6", P_AH,
              _exactq("P1438", 2, AH, [6, 0, 6, 6, 5, 6, 7, 7, 6, 3, 6, 7, 6, 6, 1], 6)),
        _rule("plim precedence-value8 must not exceed 4", P_AI,
              _capq("P1438", 3, AI, [0, 1, 2, 3, 4, 4, 5, 7, 4, 2, 4, 5, 0, 5, 6], 4)),
        _rule("plim strict-priority pause threshold must be a multiple of 9", P_AJ,
              _multq("P1438", 4, AJ, [9, 18, 27, 36, 45, 10, 11, 12, 54, 63, 13, 72, 14, 81, 90], 9)),
    ])
    prof("P1439", "appgigabitethernet plim queue srr full pass standard", [
        _rule("plim zero pause threshold must not exceed 50", P_AK,
              _capq("P1439", 1, AK, [0, 1, 25, 49, 50, 50, 51, 99, 50, 25, 50, 51, 0, 51, 75], 50)),
        _rule("srr-queue share weight2 must be at least 50", P_AL,
              _floorq("P1439", 2, AL, [1, 2, 49, 50, 50, 51, 255, 50, 50, 49, 50, 255, 1, 51, 152], 50)),
        _rule("srr-queue share weight3 must be a multiple of 10", P_AM,
              _multq("P1439", 3, AM, [10, 20, 30, 40, 50, 11, 12, 13, 60, 70, 14, 80, 15, 90, 100], 10)),
        _rule("srr-queue share weight4 must be exactly 100", P_AN,
              _exactq("P1439", 4, AN, [100, 1, 100, 100, 99, 100, 101, 255, 100, 50, 100, 255, 100, 100, 2], 100)),
    ])
    prof("P1440", "appgigabitethernet switchport uplink full pass standard", [
        _rule("switchport port-security max-addresses must not exceed 2048", P_AO,
              _capq("P1440", 1, AO, [1, 2, 1024, 2047, 2048, 2048, 2049, 4097, 2048, 1024, 2048, 2049, 1, 2049, 3073], 2048)),
        _rule("switchport private-vlan trunk native vlans must be at least 1000", P_AP,
              _floorq("P1440", 2, AP, [1, 2, 999, 1000, 1000, 1001, 4094, 1000, 1000, 999, 1000, 4094, 1, 1001, 2547], 1000)),
        _rule("uplink-extension interface CEM-ACR must be a multiple of 10", P_AQ,
              _multq("P1440", 3, AQ, [10, 20, 30, 40, 50, 11, 12, 13, 60, 70, 14, 80, 15, 90, 100], 10)),
        _rule("uplink-extension interface Loopback must be exactly 1000000", P_AR,
              _exactq("P1440", 4, AR, [1000000, 0, 1000000, 1000000, 999999, 1000000, 1000001, 2147483647, 1000000, 500000, 1000000, 2147483647, 1000000, 1000000, 1], 1000000)),
    ])
    prof("P1441", "appgigabitethernet uplink full pass final standard", [
        _rule("uplink-extension interface MFR must not exceed 1000000", P_AS,
              _capq("P1441", 1, AS, [0, 1, 500000, 999999, 1000000, 1000000, 1000001, 2147483647, 1000000, 500000, 1000000, 1000001, 0, 1000001, 1074241824], 1000000)),
    ])
    return P


def _rs_profiles_holdout339():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P1442", "appgigabitethernet holdout full pass standard", [
        _rule("backup interface CEM-ACR must be at least 100", P_A,
              _floorq("P1442", 1, A, [0, 1, 99, 100, 100, 101, 255, 100, 100, 99, 100, 255, 0, 101, 177], 100)),
        _rule("carrier-delay down msec must be at least 100", P_D,
              _floorq("P1442", 2, D, [0, 1, 99, 100, 100, 101, 1000, 100, 100, 99, 100, 1000, 0, 101, 550], 100)),
        _rule("energywise recurrence range must not exceed 75", P_I,
              _capq("P1442", 3, I, [1, 2, 38, 74, 75, 75, 76, 100, 75, 38, 75, 76, 1, 76, 88], 75)),
        _rule("l2protocol lldp drop-threshold must be at least 500", P_L,
              _floorq("P1442", 4, L, [1, 2, 499, 500, 500, 501, 4096, 500, 500, 499, 500, 4096, 1, 501, 2298], 500)),
    ])
    prof("P1443", "appgigabitethernet holdout full pass relation standard", [
        _rule("backup interface MFR must be at least 500000000", P_C,
              _floorq("P1443", 1, C, [0, 1, 499999999, 500000000, 500000000, 500000001, 2147483647, 500000000, 500000000, 499999999, 500000000, 2147483647, 0, 500000001, 1323741823], 500000000)),
        _rule("carrier-delay up msec must not exceed 800", P_F,
              _capq("P1443", 2, F, [0, 1, 400, 799, 800, 800, 801, 1000, 800, 400, 800, 801, 0, 801, 900], 800)),
        _rule("l2protocol stp drop-threshold must not exceed 3000", P_P,
              _capq("P1443", 3, Pp, [1, 2, 1500, 2999, 3000, 3000, 3001, 4096, 3000, 1500, 3000, 3001, 1, 3001, 3548], 3000)),
        _rule("lisp silent-host vlan must be at least 1000", P_X,
              _floorq("P1443", 4, X, [1, 2, 999, 1000, 1000, 1001, 4094, 1000, 1000, 999, 1000, 4094, 1, 1001, 2547], 1000)),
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
    if not batch_guard("rs_app", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = _rs_records(_rs_profiles339(), "V339-RS", "rs339",
                          "template_instance_v339", facts, revs)
    records, n_dedup = dedupe(records, all_prompts(
        exclude=PARTS / "rs_app.jsonl"))
    assert_train_clean(records, "rs_app")
    assign_splits(records, quota=45)
    write_part("rs_app", records)
    return report("rs_app", {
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
    out = _rs_records(_rs_profiles_holdout339(), "V339-HRS", "hrs339",
                      "template_instance_v339_holdout", facts, revs)
    for r in out:
        r["split"] = "held_out_v339"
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
PART_NAMES = ("rs_app",)


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v339 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v339]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v339 parts")
    train_add = sorted((r for r in all_v339 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v339 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v339_additions.jsonl", train_add),
                        ("dev_v339_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/home/hatch/workspace/goals/small-ai-model-for-networking/hidden_files/v339cov/{out_name}")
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
    # v235 added no files (probe-stopped tranche); v236-v318 follow
    for n in range(93, 235):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    for n in range(236, 339):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before339.json")
    after = coverage(base_files + [CORPUS / "train_v339_additions.jsonl",
                                   CORPUS / "dev_v339_additions.jsonl"],
                     "after339.json")
    addendum = {
        "corpus":  "v339 additions (tranche 336, DEPTH, RS, "
                   "AppGigabitEthernet interface-native profiles P1430-P1441 only (second/final RS pass, full-supply); "
                   "train/dev only; benchmark v1, corpora v1-v338 "
                   "and holdouts v3-v338 frozen, untouched; no new "
                   "combined file — the v3 combined train remains "
                   "the checkpoint)",
        "generator": "gen_corpus_v339.py",
        "plan": "yang-learn/CORPUS_V339_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V339_LOG.md",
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
        "held_out_v339": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v339.jsonl",
            "overlap":  "zero prompts shared with any v1-v339 "
                        "train/dev file, holdout-v3..v338 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v339_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68248,
            "before_v339_raw": before["covered_strict_count"],
            "before_v339_normalized":
                before["covered_strict_normalized"],
            "with_v339_additions_raw": after["covered_strict_count"],
            "with_v339_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note":  "not computed in this build (same as v4-v338): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "RS verdicts via in-generator declarative "
                      "predicates over pyang facts (v3-v5, v23, "
                      "v25, v27, v29, v31, v33, v44, v46, v62, v64, "
                      "v66, v68, v70, v73, v75, v77, v79, v81, v83, v85, v87, v89, v91, v94, v96, v99, v101, v103, v105, v107, v109, v111, v113, v115, v117, v281-v338 method); every batch independently "
                      "verified by fresh checker code "
                      "(verify_v339_rs.py, verify_v339_holdout.py) "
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
            "Cisco-IOS-XE-track (v78), and the three direct radius-server leaves fail as plain members of their own container (v80), and the five snmp pimstdmib period leaves fail on the Cisco-IOS-XE-multicast:pimstdmib member (v84), and all 19 buffers candidates fail (v86), and the four mac classes and two system mmode classes fail (v88), and the 83 smaller-subtree classes fail (v90), and the whole /native/ip + /native/ipv6 trees fail (v92), and the 63 NO-GO AppGigabitEthernet classes of the v164 probe fail, and the four ospfv3 multi-area-id-cost classes reject leaf-omitted SR/TE states (v95/v106/v116/v126/v136/v146/v166), and all 45 remaining selected range classes of the v164 AppGigabitEthernet interface-native supply are in scope for RS in v339 (second/final RS pass, full-supply; v165 covered the first 24, the 113 GO classes were built for IV/SR/TE in v164; no eligible classes remain after this pass, and the 17 range classes excluded under the selection rule (1 width<6, 16 multi-range/typedef) and all 27 enumeration classes keep that depth and are not RS targets here). Extending the library requires "
            "re-validating all prior verdicts and was NOT done.",
            "VRF_DEF_MUST: static routes under ip/route/vrf "
            "require a full /native/vrf definition subtree to "
            "satisfy a cross-tree must; VRF route variants remain "
            "out of IV/SR/TE scope.",
            "NO_RENDERER: no deterministic CLI renderer exists "
            "for the new families, so PV was skipped for them."]}
    (CORPUS / "manifest_v339_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v339": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "rs_app": gen_rs}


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
