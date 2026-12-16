#!/usr/bin/env python3
"""Corpus v340 generator — DEPTH tranche 337 (RS, ospfv3-under-AppGigabitEthernet profiles, second pass, full-supply/final pass).

Plan: yang-learn/CORPUS_V340_PLAN.md. Corpus v1–v339 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v340/*.jsonl,
corpus/holdout_v340.jsonl, corpus/train_v340_additions.jsonl,
corpus/dev_v340_additions.jsonl, corpus/manifest_v340_addendum.json.

RS method is v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44/v46/v62/
v64/v66/v68/v70/v73/v75/v77/v79/v81/v83/v85/v87/v89/v91/v94/v96/
v99/v101/v103/v105/v107/v109/v111/v113/v115/v117/v119/v121/
v123/v125/v127/v129/v131/v133/v135/v137/v139/v141/v143/v145/
v147/v149/v151/v153/v155/v157/v159/v161/v163/v165/v167/v169/
v171/v173/v175/v177/v179-v339's, unchanged:
hand-authored deployment profiles (P1444–P1462 train, P1463/P1464
holdout) embedded in the prompt; each rule is a declarative
predicate over ospfv3-under-AppGigabitEthernet leaves whose base facts come ONLY
from pyang (wide load, via gen_corpus_v4.wide_facts / the v166
classes() table). Source modules are resolved through the
transparent-to-full path index with a src_modules_any fallback
(the v45 _src_for pattern). Profile verdicts are computed by the
in-generator predicates and re-evaluated independently by
verify_v340_rs.py / verify_v340_holdout.py (fresh code that
parses the rule text and tested value(s) back out of each
prompt). Holdout-v340 (P1463/P1464) is generated BEFORE the
train part and its profile ids never appear in train/dev
(asserted). Every profile targets DISTINCT leaves within itself
(the v23 P32 collision lesson). Supply note (plan §1): the v166 GO
set carries 103 classes (99 range / 4 enumeration); this
tranche is the SECOND and FINAL RS pass over that supply, FULL-SUPPLY (the
v282–v339 multi-pass precedent): it RS-targets ALL 75
eligible range classes remaining after the v167 first pass,
disjoint from the 24 v167 first-pass leaves (no eligible range
classes remain after this pass; the 4 enumeration classes keep
their v166 IV/SR/TE depth); the 75 rule slots cover 75 distinct leaves,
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
PARTS = CORPUS / "parts_v340"
HOLDOUT_FILE = CORPUS / "holdout_v340.jsonl"

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v340_" not in p.name and p.name != "holdout_v340.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v340":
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
    """Holdout profiles P1463/P1464 never appear in train/dev."""
    for r in records:
        blob = r["prompt"] + r["completion"]
        for pid in ("P1463", "P1464"):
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


# ------------------------------------------------- v166 paths (second/final RS pass, full-supply)
# The 75 RS-targeted range leaves (plan §1) — ALL the
# eligible range classes of the v166 classes() table remaining
# after the v167 first pass, in table order, transparent paths
# verbatim from that table (re-derived 2026-12-16: exactly 103
# classes, 99 range / 4 enumeration, matching the v166
# derivation; no eligible range classes remain and the 4
# enumeration classes are not RS targets in this tranche).
P_A = "/native/interface/AppGigabitEthernet/ospfv3/cost-config/dynamic/hysteresis/threshold"
P_B = "/native/interface/AppGigabitEthernet/ospfv3/cost-config/dynamic/weight/L2-factor/value"
P_C = "/native/interface/AppGigabitEthernet/ospfv3/cost-config/dynamic/weight/latency/value"
P_D = "/native/interface/AppGigabitEthernet/ospfv3/cost-config/dynamic/weight/resources/value"
P_E = "/native/interface/AppGigabitEthernet/ospfv3/cost-config/dynamic/weight/throughput/value"
P_F = "/native/interface/AppGigabitEthernet/ospfv3/cost/dynamic/default"
P_G = "/native/interface/AppGigabitEthernet/ospfv3/cost/dynamic/hysteresis/percent"
P_H = "/native/interface/AppGigabitEthernet/ospfv3/cost/dynamic/hysteresis/threshold"
P_I = "/native/interface/AppGigabitEthernet/ospfv3/cost/dynamic/weight/L2-factor/value"
P_J = "/native/interface/AppGigabitEthernet/ospfv3/cost/dynamic/weight/latency/value"
P_K = "/native/interface/AppGigabitEthernet/ospfv3/cost/dynamic/weight/resources/value"
P_L = "/native/interface/AppGigabitEthernet/ospfv3/cost/dynamic/weight/throughput/value"
P_M = "/native/interface/AppGigabitEthernet/ospfv3/manet/peering/link-metrics-config/link-metrics-value"
P_N = "/native/interface/AppGigabitEthernet/ospfv3/multi-area-config/multi-area-id-cost/cost"
P_O = "/native/interface/AppGigabitEthernet/ospfv3/multi-area/cost"
P_P = "/native/interface/AppGigabitEthernet/ospfv3/process-id/cost-config/dynamic/default"
P_Q = "/native/interface/AppGigabitEthernet/ospfv3/process-id/cost-config/dynamic/hysteresis/percent"
P_R = "/native/interface/AppGigabitEthernet/ospfv3/process-id/cost-config/dynamic/weight/L2-factor/value"
P_S = "/native/interface/AppGigabitEthernet/ospfv3/process-id/cost-config/dynamic/weight/latency/value"
P_T = "/native/interface/AppGigabitEthernet/ospfv3/process-id/cost-config/dynamic/weight/resources/value"
P_U = "/native/interface/AppGigabitEthernet/ospfv3/process-id/cost-config/dynamic/weight/throughput/value"
P_V = "/native/interface/AppGigabitEthernet/ospfv3/process-id/cost/dynamic/default"
P_W = "/native/interface/AppGigabitEthernet/ospfv3/process-id/cost/dynamic/hysteresis/percent"
P_X = "/native/interface/AppGigabitEthernet/ospfv3/process-id/cost/dynamic/hysteresis/threshold"

A = "The ospfv3 cost-config hysteresis threshold"
B = "The ospfv3 cost-config L2-factor weight"
C = "The ospfv3 cost-config latency weight"
D = "The ospfv3 cost-config resources weight"
E = "The ospfv3 cost-config throughput weight"
F = "The ospfv3 cost dynamic default"
G = "The ospfv3 cost hysteresis percent"
H = "The ospfv3 cost hysteresis threshold"
I = "The ospfv3 cost L2-factor weight"
J = "The ospfv3 cost latency weight"
K = "The ospfv3 cost resources weight"
L = "The ospfv3 cost throughput weight"
M = "The ospfv3 link-metrics value"
N = "The ospfv3 multi-area-id cost"
O = "The ospfv3 multi-area cost"
Pp = "The process ospfv3 cost-config dynamic default"
Q = "The process ospfv3 cost-config hysteresis percent"
R = "The process ospfv3 cost-config L2-factor weight"
S = "The process ospfv3 cost-config latency weight"
T = "The process ospfv3 cost-config resources weight"
U = "The process ospfv3 cost-config throughput weight"
V = "The process ospfv3 cost dynamic default"
W = "The process ospfv3 cost hysteresis percent"
X = "The process ospfv3 cost hysteresis threshold"

# --- second block: the next 24 leaves (the v336 design over
# the FastEthernet counterpart supply), renamed Y/Z/AA-AV
P_Y = "/native/interface/AppGigabitEthernet/ospfv3/process-id/cost/dynamic/weight/L2-factor/value"
P_Z = "/native/interface/AppGigabitEthernet/ospfv3/process-id/cost/dynamic/weight/resources/value"
P_AA = "/native/interface/AppGigabitEthernet/ospfv3/process-id/cost/dynamic/weight/throughput/value"
P_AB = "/native/interface/AppGigabitEthernet/ospfv3/process-id/cost/value"
P_AC = "/native/interface/AppGigabitEthernet/ospfv3/process-id/hello-interval"
P_AD = "/native/interface/AppGigabitEthernet/ospfv3/process-id/ipv4/cost-config/dynamic/default"
P_AE = "/native/interface/AppGigabitEthernet/ospfv3/process-id/ipv4/cost-config/dynamic/hysteresis/percent"
P_AF = "/native/interface/AppGigabitEthernet/ospfv3/process-id/ipv4/cost-config/dynamic/hysteresis/threshold"
P_AG = "/native/interface/AppGigabitEthernet/ospfv3/process-id/ipv4/cost-config/dynamic/weight/L2-factor/value"
P_AH = "/native/interface/AppGigabitEthernet/ospfv3/process-id/ipv4/cost-config/dynamic/weight/latency/value"
P_AI = "/native/interface/AppGigabitEthernet/ospfv3/process-id/ipv4/cost-config/dynamic/weight/resources/value"
P_AJ = "/native/interface/AppGigabitEthernet/ospfv3/process-id/ipv4/cost-config/dynamic/weight/throughput/value"
P_AK = "/native/interface/AppGigabitEthernet/ospfv3/process-id/ipv4/cost-config/value"
P_AL = "/native/interface/AppGigabitEthernet/ospfv3/process-id/ipv4/cost/dynamic/default"
P_AM = "/native/interface/AppGigabitEthernet/ospfv3/process-id/ipv4/cost/dynamic/hysteresis/percent"
P_AN = "/native/interface/AppGigabitEthernet/ospfv3/process-id/ipv4/cost/dynamic/hysteresis/threshold"
P_AO = "/native/interface/AppGigabitEthernet/ospfv3/process-id/ipv4/cost/dynamic/weight/L2-factor/value"
P_AP = "/native/interface/AppGigabitEthernet/ospfv3/process-id/ipv4/cost/dynamic/weight/latency/value"
P_AQ = "/native/interface/AppGigabitEthernet/ospfv3/process-id/ipv4/cost/dynamic/weight/resources/value"
P_AR = "/native/interface/AppGigabitEthernet/ospfv3/process-id/ipv4/cost/dynamic/weight/throughput/value"
P_AS = "/native/interface/AppGigabitEthernet/ospfv3/process-id/ipv4/dead-interval"
P_AT = "/native/interface/AppGigabitEthernet/ospfv3/process-id/ipv4/manet/peering/link-metrics-config/link-metrics-value"
P_AU = "/native/interface/AppGigabitEthernet/ospfv3/process-id/ipv4/multi-area-config/multi-area-id-cost/cost"
P_AV = "/native/interface/AppGigabitEthernet/ospfv3/process-id/ipv4/multi-area/cost"
Y = "The process ospfv3 cost L2-factor weight"
Z = "The process ospfv3 cost resources weight"
AA = "The process ospfv3 cost throughput weight"
AB = "The process ospfv3 cost value"
AC = "The process ospfv3 hello-interval"
AD = "The process ipv4 ospfv3 cost-config dynamic default"
AE = "The process ipv4 ospfv3 cost-config hysteresis percent"
AF = "The process ipv4 ospfv3 cost-config hysteresis threshold"
AG = "The process ipv4 ospfv3 cost-config L2-factor weight"
AH = "The process ipv4 ospfv3 cost-config latency weight"
AI = "The process ipv4 ospfv3 cost-config resources weight"
AJ = "The process ipv4 ospfv3 cost-config throughput weight"
AK = "The process ipv4 ospfv3 cost-config value"
AL = "The process ipv4 ospfv3 cost dynamic default"
AM = "The process ipv4 ospfv3 cost hysteresis percent"
AN = "The process ipv4 ospfv3 cost hysteresis threshold"
AO = "The process ipv4 ospfv3 cost L2-factor weight"
AP = "The process ipv4 ospfv3 cost latency weight"
AQ = "The process ipv4 ospfv3 cost resources weight"
AR = "The process ipv4 ospfv3 cost throughput weight"
AS = "The process ipv4 ospfv3 dead-interval"
AT = "The process ipv4 ospfv3 link-metrics value"
AU = "The process ipv4 ospfv3 multi-area-id cost"
AV = "The process ipv4 ospfv3 multi-area cost"

# --- third block: the final 27 leaves (the v337 design over
# the FastEthernet counterpart supply), renamed AW-BW
P_AW = "/native/interface/AppGigabitEthernet/ospfv3/process-id/ipv4/retransmit-interval"
P_AX = "/native/interface/AppGigabitEthernet/ospfv3/process-id/ipv4/transmit-delay"
P_AY = "/native/interface/AppGigabitEthernet/ospfv3/process-id/ipv6/cost-config/dynamic/hysteresis/percent"
P_AZ = "/native/interface/AppGigabitEthernet/ospfv3/process-id/ipv6/cost-config/dynamic/hysteresis/threshold"
P_BA = "/native/interface/AppGigabitEthernet/ospfv3/process-id/ipv6/cost-config/dynamic/weight/L2-factor/value"
P_BB = "/native/interface/AppGigabitEthernet/ospfv3/process-id/ipv6/cost-config/dynamic/weight/latency/value"
P_BC = "/native/interface/AppGigabitEthernet/ospfv3/process-id/ipv6/cost-config/dynamic/weight/resources/value"
P_BD = "/native/interface/AppGigabitEthernet/ospfv3/process-id/ipv6/cost-config/dynamic/weight/throughput/value"
P_BE = "/native/interface/AppGigabitEthernet/ospfv3/process-id/ipv6/cost-config/value"
P_BF = "/native/interface/AppGigabitEthernet/ospfv3/process-id/ipv6/cost/dynamic/default"
P_BG = "/native/interface/AppGigabitEthernet/ospfv3/process-id/ipv6/cost/dynamic/hysteresis/percent"
P_BH = "/native/interface/AppGigabitEthernet/ospfv3/process-id/ipv6/cost/dynamic/hysteresis/threshold"
P_BI = "/native/interface/AppGigabitEthernet/ospfv3/process-id/ipv6/cost/dynamic/weight/L2-factor/value"
P_BJ = "/native/interface/AppGigabitEthernet/ospfv3/process-id/ipv6/cost/dynamic/weight/latency/value"
P_BK = "/native/interface/AppGigabitEthernet/ospfv3/process-id/ipv6/cost/dynamic/weight/resources/value"
P_BL = "/native/interface/AppGigabitEthernet/ospfv3/process-id/ipv6/cost/dynamic/weight/throughput/value"
P_BM = "/native/interface/AppGigabitEthernet/ospfv3/process-id/ipv6/cost/value"
P_BN = "/native/interface/AppGigabitEthernet/ospfv3/process-id/ipv6/dead-interval"
P_BO = "/native/interface/AppGigabitEthernet/ospfv3/process-id/ipv6/hello-interval"
P_BP = "/native/interface/AppGigabitEthernet/ospfv3/process-id/ipv6/manet/peering/link-metrics-config/link-metrics-value"
P_BQ = "/native/interface/AppGigabitEthernet/ospfv3/process-id/ipv6/multi-area-config/multi-area-id-cost/cost"
P_BR = "/native/interface/AppGigabitEthernet/ospfv3/process-id/ipv6/priority"
P_BS = "/native/interface/AppGigabitEthernet/ospfv3/process-id/ipv6/retransmit-interval"
P_BT = "/native/interface/AppGigabitEthernet/ospfv3/process-id/multi-area-config/multi-area-id-cost/cost"
AW = "The process ipv4 ospfv3 retransmit-interval"
AX = "The process ipv4 ospfv3 transmit-delay"
AY = "The process ipv6 ospfv3 cost-config hysteresis percent"
AZ = "The process ipv6 ospfv3 cost-config hysteresis threshold"
BA = "The process ipv6 ospfv3 cost-config L2-factor weight"
BB = "The process ipv6 ospfv3 cost-config latency weight"
BC = "The process ipv6 ospfv3 cost-config resources weight"
BD = "The process ipv6 ospfv3 cost-config throughput weight"
BE = "The process ipv6 ospfv3 cost-config value"
BF = "The process ipv6 ospfv3 cost dynamic default"
BG = "The process ipv6 ospfv3 cost hysteresis percent"
BH = "The process ipv6 ospfv3 cost hysteresis threshold"
BI = "The process ipv6 ospfv3 cost L2-factor weight"
BJ = "The process ipv6 ospfv3 cost latency weight"
BK = "The process ipv6 ospfv3 cost resources weight"
BL = "The process ipv6 ospfv3 cost throughput weight"
BM = "The process ipv6 ospfv3 cost value"
BN = "The process ipv6 ospfv3 dead-interval"
BO = "The process ipv6 ospfv3 hello-interval"
BP = "The process ipv6 ospfv3 link-metrics value"
BQ = "The process ipv6 ospfv3 multi-area-id cost"
BR = "The process ipv6 ospfv3 priority"
BS = "The process ipv6 ospfv3 retransmit-interval"
BT = "The process ospfv3 multi-area-id cost"
P_BU = "/native/interface/AppGigabitEthernet/ospfv3/process-id/retransmit-interval"
P_BV = "/native/interface/AppGigabitEthernet/ospfv3/process-id/transmit-delay"
P_BW = "/native/interface/AppGigabitEthernet/ospfv3/transmit-delay"
BU = "The process ospfv3 retransmit-interval"
BV = "The process ospfv3 transmit-delay"
BW = "The ospfv3 transmit-delay"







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


def _rs_profiles340():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P1444", "ospfv3 cost-config full pass standard", [
        _rule("ospfv3 cost-config hysteresis threshold must not exceed 32768", P_A,
              _capq("P1444", 1, A, [0, 1, 16384, 32767, 32768, 32768, 32769, 65535, 32768, 16384, 32768, 32769, 0, 32769, 49152], 32768)),
        _rule("ospfv3 cost-config L2-factor weight must be at least 10", P_B,
              _floorq("P1444", 2, B, [0, 1, 9, 10, 10, 11, 100, 10, 10, 9, 10, 100, 0, 11, 55], 10)),
        _rule("ospfv3 cost-config latency weight must be a multiple of 5", P_C,
              _multq("P1444", 3, C, [5, 10, 15, 20, 25, 6, 7, 8, 30, 35, 9, 40, 10, 45, 50], 5)),
        _rule("ospfv3 cost-config resources weight must be exactly 50", P_D,
              _exactq("P1444", 4, D, [50, 0, 50, 50, 49, 50, 51, 100, 50, 25, 50, 100, 50, 50, 1], 50)),
    ])
    prof("P1445", "ospfv3 cost-config cost full pass standard", [
        _rule("ospfv3 cost-config throughput weight must not exceed 75", P_E,
              _capq("P1445", 1, E, [0, 1, 37, 74, 75, 75, 76, 100, 75, 37, 75, 76, 0, 76, 88], 75)),
        _rule("ospfv3 cost dynamic default must be at least 1000", P_F,
              _floorq("P1445", 2, F, [0, 1, 999, 1000, 1000, 1001, 65535, 1000, 1000, 999, 1000, 65535, 0, 1001, 33267], 1000)),
        _rule("ospfv3 cost hysteresis percent must be a multiple of 5", P_G,
              _multq("P1445", 3, G, [5, 10, 15, 20, 25, 6, 7, 8, 30, 35, 9, 40, 10, 45, 50], 5)),
        _rule("ospfv3 cost hysteresis threshold must be exactly 10000", P_H,
              _exactq("P1445", 4, H, [10000, 0, 10000, 10000, 9999, 10000, 10001, 65535, 10000, 5000, 10000, 65535, 10000, 10000, 1], 10000)),
    ])
    prof("P1446", "ospfv3 cost weight full pass standard", [
        _rule("ospfv3 cost L2-factor weight must not exceed 80", P_I,
              _capq("P1446", 1, I, [0, 1, 40, 79, 80, 80, 81, 100, 80, 40, 80, 81, 0, 81, 90], 80)),
        _rule("ospfv3 cost latency weight must be at least 20", P_J,
              _floorq("P1446", 2, J, [0, 1, 19, 20, 20, 21, 100, 20, 20, 19, 20, 100, 0, 21, 60], 20)),
        _rule("ospfv3 cost resources weight must be a multiple of 10", P_K,
              _multq("P1446", 3, K, [10, 20, 30, 40, 50, 11, 12, 13, 60, 70, 14, 80, 15, 90, 100], 10)),
        _rule("ospfv3 cost throughput weight must be exactly 40", P_L,
              _exactq("P1446", 4, L, [40, 0, 40, 40, 39, 40, 41, 100, 40, 20, 40, 100, 40, 40, 1], 40)),
    ])
    prof("P1447", "ospfv3 manet multi-area full pass standard", [
        _rule("ospfv3 link-metrics value must not exceed 60000", P_M,
              _capq("P1447", 1, M, [0, 1, 30000, 59999, 60000, 60000, 60001, 65535, 60000, 30000, 60000, 60001, 0, 60001, 62768], 60000)),
        _rule("ospfv3 multi-area-id cost must be at least 500", P_N,
              _floorq("P1447", 2, N, [1, 2, 499, 500, 500, 501, 65535, 500, 500, 499, 500, 65535, 1, 501, 33017], 500)),
        _rule("ospfv3 multi-area cost must be a multiple of 1000", P_O,
              _multq("P1447", 3, O, [1000, 2000, 3000, 4000, 5000, 1001, 1002, 1003, 6000, 7000, 1004, 8000, 1005, 9000, 10000], 1000)),
        _rule("process ospfv3 cost-config dynamic default must be exactly 32768", P_P,
              _exactq("P1447", 4, Pp, [32768, 0, 32768, 32768, 32767, 32768, 32769, 65535, 32768, 16384, 32768, 65535, 32768, 32768, 1], 32768)),
    ])
    prof("P1448", "ospfv3 process cost-config full pass standard", [
        _rule("process ospfv3 cost-config hysteresis percent must not exceed 90", P_Q,
              _capq("P1448", 1, Q, [1, 2, 45, 89, 90, 90, 91, 100, 90, 45, 90, 91, 1, 91, 95], 90)),
        _rule("process ospfv3 cost-config L2-factor weight must be at least 10", P_R,
              _floorq("P1448", 2, R, [0, 1, 9, 10, 10, 11, 100, 10, 10, 9, 10, 100, 0, 11, 55], 10)),
        _rule("process ospfv3 cost-config latency weight must be a multiple of 5", P_S,
              _multq("P1448", 3, S, [5, 10, 15, 20, 25, 6, 7, 8, 30, 35, 9, 40, 10, 45, 50], 5)),
        _rule("process ospfv3 cost-config resources weight must be exactly 70", P_T,
              _exactq("P1448", 4, T, [70, 0, 70, 70, 69, 70, 71, 100, 70, 35, 70, 100, 70, 70, 1], 70)),
    ])
    prof("P1449", "ospfv3 process cost full pass standard", [
        _rule("process ospfv3 cost-config throughput weight must not exceed 60", P_U,
              _capq("P1449", 1, U, [0, 1, 30, 59, 60, 60, 61, 100, 60, 30, 60, 61, 0, 61, 80], 60)),
        _rule("process ospfv3 cost dynamic default must be at least 2000", P_V,
              _floorq("P1449", 2, V, [0, 1, 1999, 2000, 2000, 2001, 65535, 2000, 2000, 1999, 2000, 65535, 0, 2001, 33767], 2000)),
        _rule("process ospfv3 cost hysteresis percent must be a multiple of 5", P_W,
              _multq("P1449", 3, W, [5, 10, 15, 20, 25, 6, 7, 8, 30, 35, 9, 40, 10, 45, 50], 5)),
        _rule("process ospfv3 cost hysteresis threshold must be exactly 5000", P_X,
              _exactq("P1449", 4, X, [5000, 0, 5000, 5000, 4999, 5000, 5001, 65535, 5000, 2500, 5000, 65535, 5000, 5000, 1], 5000)),
    ])
    prof("P1450", "ospfv3 process cost weight full pass standard", [
        _rule("process ospfv3 cost L2-factor weight must not exceed 80", P_Y,
              _capq("P1450", 1, Y, [0, 1, 40, 79, 80, 80, 81, 100, 80, 40, 80, 81, 0, 81, 90], 80)),
        _rule("process ospfv3 cost resources weight must be at least 20", P_Z,
              _floorq("P1450", 2, Z, [0, 1, 19, 20, 20, 21, 100, 20, 20, 19, 20, 100, 0, 21, 60], 20)),
        _rule("process ospfv3 cost throughput weight must be a multiple of 10", P_AA,
              _multq("P1450", 3, AA, [10, 20, 30, 40, 50, 11, 12, 13, 60, 70, 14, 80, 15, 90, 100], 10)),
        _rule("process ospfv3 cost value must be exactly 5000", P_AB,
              _exactq("P1450", 4, AB, [5000, 1, 5000, 5000, 4999, 5000, 5001, 65535, 5000, 2500, 5000, 65535, 5000, 5000, 2], 5000)),
    ])
    prof("P1451", "ospfv3 process hello ipv4 cost-config full pass standard", [
        _rule("process ospfv3 hello-interval must not exceed 30", P_AC,
              _capq("P1451", 1, AC, [1, 2, 15, 29, 30, 30, 31, 65535, 30, 15, 30, 31, 1, 31, 32783], 30)),
        _rule("process ipv4 ospfv3 cost-config dynamic default must be at least 1000", P_AD,
              _floorq("P1451", 2, AD, [0, 1, 999, 1000, 1000, 1001, 65535, 1000, 1000, 999, 1000, 65535, 0, 1001, 33267], 1000)),
        _rule("process ipv4 ospfv3 cost-config hysteresis percent must be a multiple of 5", P_AE,
              _multq("P1451", 3, AE, [5, 10, 15, 20, 25, 6, 7, 8, 30, 35, 9, 40, 10, 45, 50], 5)),
        _rule("process ipv4 ospfv3 cost-config hysteresis threshold must be exactly 10000", P_AF,
              _exactq("P1451", 4, AF, [10000, 0, 10000, 10000, 9999, 10000, 10001, 65535, 10000, 5000, 10000, 65535, 10000, 10000, 1], 10000)),
    ])
    prof("P1452", "ospfv3 process ipv4 cost-config weight full pass standard", [
        _rule("process ipv4 ospfv3 cost-config L2-factor weight must not exceed 75", P_AG,
              _capq("P1452", 1, AG, [0, 1, 37, 74, 75, 75, 76, 100, 75, 37, 75, 76, 0, 76, 88], 75)),
        _rule("process ipv4 ospfv3 cost-config latency weight must be at least 10", P_AH,
              _floorq("P1452", 2, AH, [0, 1, 9, 10, 10, 11, 100, 10, 10, 9, 10, 100, 0, 11, 55], 10)),
        _rule("process ipv4 ospfv3 cost-config resources weight must be a multiple of 5", P_AI,
              _multq("P1452", 3, AI, [5, 10, 15, 20, 25, 6, 7, 8, 30, 35, 9, 40, 10, 45, 50], 5)),
        _rule("process ipv4 ospfv3 cost-config throughput weight must be exactly 50", P_AJ,
              _exactq("P1452", 4, AJ, [50, 0, 50, 50, 49, 50, 51, 100, 50, 25, 50, 100, 50, 50, 1], 50)),
    ])
    prof("P1453", "ospfv3 process ipv4 cost-config cost full pass standard", [
        _rule("process ipv4 ospfv3 cost-config value must not exceed 50000", P_AK,
              _capq("P1453", 1, AK, [1, 2, 25000, 49999, 50000, 50000, 50001, 65535, 50000, 25000, 50000, 50001, 1, 50001, 57768], 50000)),
        _rule("process ipv4 ospfv3 cost dynamic default must be at least 2000", P_AL,
              _floorq("P1453", 2, AL, [0, 1, 1999, 2000, 2000, 2001, 65535, 2000, 2000, 1999, 2000, 65535, 0, 2001, 33767], 2000)),
        _rule("process ipv4 ospfv3 cost hysteresis percent must be a multiple of 5", P_AM,
              _multq("P1453", 3, AM, [5, 10, 15, 20, 25, 6, 7, 8, 30, 35, 9, 40, 10, 45, 50], 5)),
        _rule("process ipv4 ospfv3 cost hysteresis threshold must be exactly 5000", P_AN,
              _exactq("P1453", 4, AN, [5000, 0, 5000, 5000, 4999, 5000, 5001, 65535, 5000, 2500, 5000, 65535, 5000, 5000, 1], 5000)),
    ])
    prof("P1454", "ospfv3 process ipv4 cost weight full pass standard", [
        _rule("process ipv4 ospfv3 cost L2-factor weight must not exceed 80", P_AO,
              _capq("P1454", 1, AO, [0, 1, 40, 79, 80, 80, 81, 100, 80, 40, 80, 81, 0, 81, 90], 80)),
        _rule("process ipv4 ospfv3 cost latency weight must be at least 20", P_AP,
              _floorq("P1454", 2, AP, [0, 1, 19, 20, 20, 21, 100, 20, 20, 19, 20, 100, 0, 21, 60], 20)),
        _rule("process ipv4 ospfv3 cost resources weight must be a multiple of 10", P_AQ,
              _multq("P1454", 3, AQ, [10, 20, 30, 40, 50, 11, 12, 13, 60, 70, 14, 80, 15, 90, 100], 10)),
        _rule("process ipv4 ospfv3 cost throughput weight must be exactly 40", P_AR,
              _exactq("P1454", 4, AR, [40, 0, 40, 40, 39, 40, 41, 100, 40, 20, 40, 100, 40, 40, 1], 40)),
    ])
    prof("P1455", "ospfv3 process ipv4 interval multi-area full pass standard", [
        _rule("process ipv4 ospfv3 dead-interval must not exceed 120", P_AS,
              _capq("P1455", 1, AS, [1, 2, 60, 119, 120, 120, 121, 65535, 120, 60, 120, 121, 1, 121, 32828], 120)),
        _rule("process ipv4 ospfv3 link-metrics value must be at least 1000", P_AT,
              _floorq("P1455", 2, AT, [0, 1, 999, 1000, 1000, 1001, 65535, 1000, 1000, 999, 1000, 65535, 0, 1001, 33267], 1000)),
        _rule("process ipv4 ospfv3 multi-area-id cost must be a multiple of 1000", P_AU,
              _multq("P1455", 3, AU, [1000, 2000, 3000, 4000, 5000, 1001, 1002, 1003, 6000, 7000, 1004, 8000, 1005, 9000, 10000], 1000)),
        _rule("process ipv4 ospfv3 multi-area cost must be exactly 12345", P_AV,
              _exactq("P1455", 4, AV, [12345, 1, 12345, 12345, 12344, 12345, 12346, 65535, 12345, 6173, 12345, 65535, 12345, 12345, 2], 12345)),
    ])
    prof("P1456", "ospfv3 process ipv4 interval ipv6 cost-config full pass standard", [
        _rule("process ipv4 ospfv3 retransmit-interval must not exceed 120", P_AW,
              _capq("P1456", 1, AW, [1, 2, 60, 119, 120, 120, 121, 65535, 120, 60, 120, 121, 1, 121, 32828], 120)),
        _rule("process ipv4 ospfv3 transmit-delay must be at least 10", P_AX,
              _floorq("P1456", 2, AX, [1, 2, 9, 10, 10, 11, 65535, 10, 10, 9, 10, 65535, 1, 11, 32772], 10)),
        _rule("process ipv6 ospfv3 cost-config hysteresis percent must be a multiple of 5", P_AY,
              _multq("P1456", 3, AY, [5, 10, 15, 20, 25, 6, 7, 8, 30, 35, 9, 40, 10, 45, 50], 5)),
        _rule("process ipv6 ospfv3 cost-config hysteresis threshold must be exactly 10000", P_AZ,
              _exactq("P1456", 4, AZ, [10000, 0, 10000, 10000, 9999, 10000, 10001, 65535, 10000, 5000, 10000, 65535, 10000, 10000, 1], 10000)),
    ])
    prof("P1457", "ospfv3 process ipv6 cost-config weight full pass standard", [
        _rule("process ipv6 ospfv3 cost-config L2-factor weight must not exceed 75", P_BA,
              _capq("P1457", 1, BA, [0, 1, 37, 74, 75, 75, 76, 100, 75, 37, 75, 76, 0, 76, 88], 75)),
        _rule("process ipv6 ospfv3 cost-config latency weight must be at least 10", P_BB,
              _floorq("P1457", 2, BB, [0, 1, 9, 10, 10, 11, 100, 10, 10, 9, 10, 100, 0, 11, 55], 10)),
        _rule("process ipv6 ospfv3 cost-config resources weight must be a multiple of 5", P_BC,
              _multq("P1457", 3, BC, [5, 10, 15, 20, 25, 6, 7, 8, 30, 35, 9, 40, 10, 45, 50], 5)),
        _rule("process ipv6 ospfv3 cost-config throughput weight must be exactly 50", P_BD,
              _exactq("P1457", 4, BD, [50, 0, 50, 50, 49, 50, 51, 100, 50, 25, 50, 100, 50, 50, 1], 50)),
    ])
    prof("P1458", "ospfv3 process ipv6 cost-config cost full pass standard", [
        _rule("process ipv6 ospfv3 cost-config value must not exceed 50000", P_BE,
              _capq("P1458", 1, BE, [1, 2, 25000, 49999, 50000, 50000, 50001, 65535, 50000, 25000, 50000, 50001, 1, 50001, 57768], 50000)),
        _rule("process ipv6 ospfv3 cost dynamic default must be at least 2000", P_BF,
              _floorq("P1458", 2, BF, [0, 1, 1999, 2000, 2000, 2001, 65535, 2000, 2000, 1999, 2000, 65535, 0, 2001, 33767], 2000)),
        _rule("process ipv6 ospfv3 cost hysteresis percent must be a multiple of 5", P_BG,
              _multq("P1458", 3, BG, [5, 10, 15, 20, 25, 6, 7, 8, 30, 35, 9, 40, 10, 45, 50], 5)),
        _rule("process ipv6 ospfv3 cost hysteresis threshold must be exactly 5000", P_BH,
              _exactq("P1458", 4, BH, [5000, 0, 5000, 5000, 4999, 5000, 5001, 65535, 5000, 2500, 5000, 65535, 5000, 5000, 1], 5000)),
    ])
    prof("P1459", "ospfv3 process ipv6 cost weight full pass standard", [
        _rule("process ipv6 ospfv3 cost L2-factor weight must not exceed 80", P_BI,
              _capq("P1459", 1, BI, [0, 1, 40, 79, 80, 80, 81, 100, 80, 40, 80, 81, 0, 81, 90], 80)),
        _rule("process ipv6 ospfv3 cost latency weight must be at least 20", P_BJ,
              _floorq("P1459", 2, BJ, [0, 1, 19, 20, 20, 21, 100, 20, 20, 19, 20, 100, 0, 21, 60], 20)),
        _rule("process ipv6 ospfv3 cost resources weight must be a multiple of 10", P_BK,
              _multq("P1459", 3, BK, [10, 20, 30, 40, 50, 11, 12, 13, 60, 70, 14, 80, 15, 90, 100], 10)),
        _rule("process ipv6 ospfv3 cost throughput weight must be exactly 40", P_BL,
              _exactq("P1459", 4, BL, [40, 0, 40, 40, 39, 40, 41, 100, 40, 20, 40, 100, 40, 40, 1], 40)),
    ])
    prof("P1460", "ospfv3 process ipv6 cost interval full pass standard", [
        _rule("process ipv6 ospfv3 cost value must not exceed 30000", P_BM,
              _capq("P1460", 1, BM, [1, 2, 15000, 29999, 30000, 30000, 30001, 65535, 30000, 15000, 30000, 30001, 1, 30001, 47768], 30000)),
        _rule("process ipv6 ospfv3 dead-interval must be at least 60", P_BN,
              _floorq("P1460", 2, BN, [1, 2, 59, 60, 60, 61, 65535, 60, 60, 59, 60, 65535, 1, 61, 32797], 60)),
        _rule("process ipv6 ospfv3 hello-interval must be a multiple of 1000", P_BO,
              _multq("P1460", 3, BO, [1000, 2000, 3000, 4000, 5000, 1001, 1002, 1003, 6000, 7000, 1004, 8000, 1005, 9000, 10000], 1000)),
        _rule("process ipv6 ospfv3 link-metrics value must be exactly 12345", P_BP,
              _exactq("P1460", 4, BP, [12345, 0, 12345, 12345, 12344, 12345, 12346, 65535, 12345, 6172, 12345, 65535, 12345, 12345, 1], 12345)),
    ])
    prof("P1461", "ospfv3 process ipv6 multi-area priority full pass standard", [
        _rule("process ipv6 ospfv3 multi-area-id cost must not exceed 50000", P_BQ,
              _capq("P1461", 1, BQ, [1, 2, 25000, 49999, 50000, 50000, 50001, 65535, 50000, 25000, 50000, 50001, 1, 50001, 57768], 50000)),
        _rule("process ipv6 ospfv3 priority must be at least 10", P_BR,
              _floorq("P1461", 2, BR, [0, 1, 9, 10, 10, 11, 255, 10, 10, 9, 10, 255, 0, 11, 132], 10)),
        _rule("process ipv6 ospfv3 retransmit-interval must be a multiple of 100", P_BS,
              _multq("P1461", 3, BS, [100, 200, 300, 400, 500, 101, 102, 103, 600, 700, 104, 800, 105, 900, 1000], 100)),
        _rule("process ospfv3 multi-area-id cost must be exactly 20000", P_BT,
              _exactq("P1461", 4, BT, [20000, 1, 20000, 20000, 19999, 20000, 20001, 65535, 20000, 10000, 20000, 65535, 20000, 20000, 2], 20000)),
    ])
    prof("P1462", "ospfv3 process interval full pass final standard", [
        _rule("process ospfv3 retransmit-interval must not exceed 60000", P_BU,
              _capq("P1462", 1, BU, [1, 2, 30000, 59999, 60000, 60000, 60001, 65535, 60000, 30000, 60000, 60001, 1, 60001, 62768], 60000)),
        _rule("process ospfv3 transmit-delay must be at least 1000", P_BV,
              _floorq("P1462", 2, BV, [1, 2, 999, 1000, 1000, 1001, 65535, 1000, 1000, 999, 1000, 65535, 1, 1001, 33267], 1000)),
        _rule("ospfv3 transmit-delay must be a multiple of 1000", P_BW,
              _multq("P1462", 3, BW, [1000, 2000, 3000, 4000, 5000, 1001, 1002, 1003, 6000, 7000, 1004, 8000, 1005, 9000, 10000], 1000)),
    ])
    return P


def _rs_profiles_holdout340():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P1463", "ospfv3 holdout full pass standard", [
        _rule("ospfv3 cost-config hysteresis threshold must be at least 1000", P_A,
              _floorq("P1463", 1, A, [0, 1, 999, 1000, 1000, 1001, 65535, 1000, 1000, 999, 1000, 65535, 0, 1001, 33267], 1000)),
        _rule("ospfv3 cost dynamic default must not exceed 50000", P_F,
              _capq("P1463", 2, F, [0, 1, 25000, 49999, 50000, 50000, 50001, 65535, 50000, 25000, 50000, 50001, 0, 50001, 57768], 50000)),
        _rule("ospfv3 cost latency weight must not exceed 90", P_J,
              _capq("P1463", 3, J, [0, 1, 45, 89, 90, 90, 91, 100, 90, 45, 90, 91, 0, 91, 95], 90)),
        _rule("ospfv3 multi-area cost must be exactly 12345", P_O,
              _exactq("P1463", 4, O, [12345, 1, 12345, 12345, 12344, 12345, 12346, 65535, 12345, 6173, 12345, 65535, 12345, 12345, 2], 12345)),
    ])
    prof("P1464", "ospfv3 holdout full pass relation standard", [
        _rule("ospfv3 cost-config latency weight must not exceed 60", P_C,
              _capq("P1464", 1, C, [0, 1, 30, 59, 60, 60, 61, 100, 60, 30, 60, 61, 0, 61, 80], 60)),
        _rule("ospfv3 link-metrics value must be a multiple of 1000", P_M,
              _multq("P1464", 2, M, [1000, 2000, 3000, 4000, 5000, 1001, 1002, 1003, 6000, 7000, 1004, 8000, 1005, 9000, 10000], 1000)),
        _rule("process ospfv3 cost-config hysteresis percent must be at least 20", P_Q,
              _floorq("P1464", 3, Q, [1, 2, 19, 20, 20, 21, 100, 20, 20, 19, 20, 100, 1, 21, 60], 20)),
        _rule("process ospfv3 cost-config throughput weight must be at least 30", P_U,
              _floorq("P1464", 4, U, [0, 1, 29, 30, 30, 31, 100, 30, 30, 29, 30, 100, 0, 31, 65], 30)),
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
    if not batch_guard("rs_ageospf", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = _rs_records(_rs_profiles340(), "V340-RS", "rs340",
                          "template_instance_v340", facts, revs)
    records, n_dedup = dedupe(records, all_prompts(
        exclude=PARTS / "rs_ageospf.jsonl"))
    assert_train_clean(records, "rs_ageospf")
    assign_splits(records, quota=75)
    write_part("rs_ageospf", records)
    return report("rs_ageospf", {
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
    out = _rs_records(_rs_profiles_holdout340(), "V340-HRS", "hrs340",
                      "template_instance_v340_holdout", facts, revs)
    for r in out:
        r["split"] = "held_out_v340"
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
PART_NAMES = ("rs_ageospf",)


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v340 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v340]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v340 parts")
    train_add = sorted((r for r in all_v340 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v340 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v340_additions.jsonl", train_add),
                        ("dev_v340_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/home/hatch/workspace/goals/small-ai-model-for-networking/hidden_files/v340cov/{out_name}")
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
    # v235 added no files (probe-stopped tranche); v236-v339 follow
    for n in range(93, 235):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    for n in range(236, 340):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before340.json")
    after = coverage(base_files + [CORPUS / "train_v340_additions.jsonl",
                                   CORPUS / "dev_v340_additions.jsonl"],
                     "after340.json")
    addendum = {
        "corpus":  "v340 additions (tranche 337, DEPTH, RS, "
                   "ospfv3-under-AppGigabitEthernet profiles P1444-P1462 only (second/final RS pass, full-supply); "
                   "train/dev only; benchmark v1, corpora v1-v339 "
                   "and holdouts v3-v339 frozen, untouched; no new "
                   "combined file — the v3 combined train remains "
                   "the checkpoint)",
        "generator": "gen_corpus_v340.py",
        "plan": "yang-learn/CORPUS_V340_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V340_LOG.md",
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
        "held_out_v340": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v340.jsonl",
            "overlap":  "zero prompts shared with any v1-v340 "
                        "train/dev file, holdout-v3..v339 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v340_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68248,
            "before_v340_raw": before["covered_strict_count"],
            "before_v340_normalized":
                before["covered_strict_normalized"],
            "with_v340_additions_raw": after["covered_strict_count"],
            "with_v340_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note":  "not computed in this build (same as v4-v339): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "RS verdicts via in-generator declarative "
                      "predicates over pyang facts (v3-v5, v23, "
                      "v25, v27, v29, v31, v33, v44, v46, v62, v64, "
                      "v66, v68, v70, v73, v75, v77, v79, v81, v83, v85, v87, v89, v91, v94, v96, v99, v101, v103, v105, v107, v109, v111, v113, v115-v339 method); every batch independently "
                      "verified by fresh checker code "
                      "(verify_v340_rs.py, verify_v340_holdout.py) "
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
            "Cisco-IOS-XE-track (v78), and the three direct radius-server leaves fail as plain members of their own container (v80), and the five snmp pimstdmib period leaves fail on the Cisco-IOS-XE-multicast:pimstdmib member (v84), and all 19 buffers candidates fail (v86), and the four mac classes and two system mmode classes fail (v88), and the 83 smaller-subtree classes fail (v90), and the whole /native/ip + /native/ipv6 trees fail (v92), and the 63 NO-GO AppGigabitEthernet classes of the v164 probe fail, and the four ospfv3 multi-area-id-cost classes reject leaf-omitted SR/TE states (v95/v106/v116/v126/v136/v146/v166), and all 75 remaining selected range classes of the v166 ospfv3-under-AppGigabitEthernet supply are in scope for RS in v340 (second/final RS pass, full-supply; v167 covered the first 24, the 103 GO classes were built for IV/SR/TE in v166; no eligible range classes remain after this pass and the 4 enumeration classes keep that depth and are not RS targets here). Extending the library requires "
            "re-validating all prior verdicts and was NOT done.",
            "VRF_DEF_MUST: static routes under ip/route/vrf "
            "require a full /native/vrf definition subtree to "
            "satisfy a cross-tree must; VRF route variants remain "
            "out of IV/SR/TE scope.",
            "NO_RENDERER: no deterministic CLI renderer exists "
            "for the new families, so PV was skipped for them."]}
    (CORPUS / "manifest_v340_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v340": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "rs_ageospf": gen_rs}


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
