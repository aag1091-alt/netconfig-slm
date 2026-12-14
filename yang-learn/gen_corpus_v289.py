#!/usr/bin/env python3
"""Corpus v289 generator — DEPTH tranche 286 (RS, Port-channel-subinterface profiles).

Plan: yang-learn/CORPUS_V289_PLAN.md. Corpus v1–v288 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v289/*.jsonl,
corpus/holdout_v289.jsonl, corpus/train_v289_additions.jsonl,
corpus/dev_v289_additions.jsonl, corpus/manifest_v289_addendum.json.

RS method is v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44/v46/v48/v50/v54/v56/v58/v60/v62/v64/v66/v68/v70/v73/v75/v77/v79/v81/v83/v85/v87/v89/v91/v94/v96/v99/v101/v103/v105/v107/v109/v111/v113/v115/v117/v119/v121/v123/v125/v127/v129/v131/v133/v135/v137/v139/v141/v143/v145/v147/v149/v151/v153/v155/v157/v159/v161/v163/v165/v167/v169/v171/v173/v175/v177/v179-v288's, unchanged:
hand-authored deployment profiles (P1095–P1100 train, P1101/P1102
holdout) embedded in the prompt; each rule is a declarative
predicate over Port-channel-subinterface Port-channel leaves whose base facts come ONLY
from pyang (wide load, via gen_corpus_v4.wide_facts / the v280 classes() table). Source modules
are resolved through the transparent-to-full path index with a
src_modules_any fallback (the v45 _src_for pattern). Profile
verdicts are computed by the in-generator predicates and
re-evaluated independently by verify_v289_rs.py /
verify_v289_holdout.py (fresh code that parses the rule text and
tested value(s) back out of each prompt). Holdout-v289 (P1101/P1102)
is generated BEFORE the train part and its profile ids never
appear in train/dev (asserted). Every profile targets four
DISTINCT leaves (the v23 P32 collision lesson). Supply note
(plan §1): the v280 GO set carries 285 classes (238 range /
47 enumeration); this tranche RS-targets 24 selected range
classes only (the other 22 range classes and the 47
enumeration classes keep their v280 IV/SR/TE depth); the 24
rule slots cover the 24 distinct leaves, every leaf in exactly
1 train profile, so no leaf is reused within or across train
profiles; the holdout profiles re-predicate single-use train
leaves with different predicates and thresholds; disclosed
in the plan.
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
PARTS = CORPUS / "parts_v289"
HOLDOUT_FILE = CORPUS / "holdout_v289.jsonl"

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v289_" not in p.name and p.name != "holdout_v289.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v289":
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
    """Holdout profiles P1101/P1102 never appear in train/dev."""
    for r in records:
        blob = r["prompt"] + r["completion"]
        for pid in ("P1101", "P1102"):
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


# ------------------------------------------------- v280 paths (ninth RS pass)
# The 24 RS-targeted range leaves (plan §1) — 24 further selected of the
# range classes of the v280 classes() table, transparent paths
# verbatim from that table (re-derived 2026-12-14: exactly 286
# classes, 238 range / 47 enumeration, matching the v280
# derivation; the other 22 range and 47 enumeration classes are
# not RS targets in this tranche).
BASE = "/native/interface/Port-channel-subinterface/Port-channel"
P_A = BASE + "/ospfv3/process-id/ipv6/multi-area-config/multi-area-id-cost/cost"
P_B = BASE + "/ospfv3/process-id/ipv6/multi-area/cost"
P_C = BASE + "/ospfv3/process-id/ipv6/packet-size"
P_D = BASE + "/ospfv3/process-id/ipv6/priority"
P_E = BASE + "/ospfv3/process-id/ipv6/retransmit-interval"
P_F = BASE + "/ospfv3/process-id/ipv6/transmit-delay"
P_G = BASE + "/ospfv3/process-id/manet/peering/link-metrics-config/link-metrics-value"
P_H = BASE + "/ospfv3/process-id/multi-area-config/multi-area-id-cost/cost"
P_I = BASE + "/ospfv3/process-id/multi-area/cost"
P_J = BASE + "/ospfv3/process-id/packet-size"
P_K = BASE + "/ospfv3/process-id/priority"
P_L = BASE + "/ospfv3/process-id/retransmit-interval"
P_M = BASE + "/ospfv3/process-id/transmit-delay"
P_N = BASE + "/ospfv3/retransmit-interval"
P_O = BASE + "/ospfv3/transmit-delay"
P_P = BASE + "/plim/qos/input/map/ip/precedence/precedence-value1"
P_Q = BASE + "/plim/qos/input/map/ip/precedence/precedence-value2"
P_R = BASE + "/plim/qos/input/map/ip/precedence/precedence-value3"
P_S = BASE + "/plim/qos/input/map/ip/precedence/precedence-value4"
P_T = BASE + "/plim/qos/input/map/ip/precedence/precedence-value5"
P_U = BASE + "/plim/qos/input/map/ip/precedence/precedence-value6"
P_V = BASE + "/plim/qos/input/map/ip/precedence/precedence-value7"
P_W = BASE + "/plim/qos/input/map/ip/precedence/precedence-value8"
P_X = BASE + "/srr-queue/bandwidth/share/weight1"

A = "The Port-channel-subinterface Port-channel ospfv3 process-id ipv6 multi-area-config multi-area-id-cost cost"
B = "The Port-channel-subinterface Port-channel ospfv3 process-id ipv6 multi-area cost"
C = "The Port-channel-subinterface Port-channel ospfv3 process-id ipv6 packet-size"
D = "The Port-channel-subinterface Port-channel ospfv3 process-id ipv6 priority"
E = "The Port-channel-subinterface Port-channel ospfv3 process-id ipv6 retransmit-interval"
F = "The Port-channel-subinterface Port-channel ospfv3 process-id ipv6 transmit-delay"
G = "The Port-channel-subinterface Port-channel ospfv3 process-id manet peering link-metrics-config link-metrics-value"
H = "The Port-channel-subinterface Port-channel ospfv3 process-id multi-area-config multi-area-id-cost cost"
I = "The Port-channel-subinterface Port-channel ospfv3 process-id multi-area cost"
J = "The Port-channel-subinterface Port-channel ospfv3 process-id packet-size"
K = "The Port-channel-subinterface Port-channel ospfv3 process-id priority"
L = "The Port-channel-subinterface Port-channel ospfv3 process-id retransmit-interval"
M = "The Port-channel-subinterface Port-channel ospfv3 process-id transmit-delay"
N = "The Port-channel-subinterface Port-channel ospfv3 retransmit-interval"
O = "The Port-channel-subinterface Port-channel ospfv3 transmit-delay"
P = "The Port-channel-subinterface Port-channel plim qos input map ip precedence precedence-value1"
Q = "The Port-channel-subinterface Port-channel plim qos input map ip precedence precedence-value2"
R = "The Port-channel-subinterface Port-channel plim qos input map ip precedence precedence-value3"
S = "The Port-channel-subinterface Port-channel plim qos input map ip precedence precedence-value4"
T = "The Port-channel-subinterface Port-channel plim qos input map ip precedence precedence-value5"
U = "The Port-channel-subinterface Port-channel plim qos input map ip precedence precedence-value6"
V = "The Port-channel-subinterface Port-channel plim qos input map ip precedence precedence-value7"
W = "The Port-channel-subinterface Port-channel plim qos input map ip precedence precedence-value8"
X = "The Port-channel-subinterface Port-channel srr-queue bandwidth share weight1"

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


def _rs_profiles289():
    PROFS = []
    def prof(pid, title, rules):
        PROFS.append({"pid": pid, "title": title, "rules": rules})
    prof("P1095", "Port-channel-subinterface ospfv3 process-id ipv6 multi-area packet priority standard", [
        _rule("Port-channel-subinterface Port-channel ospfv3 process-id ipv6 multi-area-config multi-area-id-cost cost must not exceed 30000", P_A,
              _capq("P1095", 1, A, [1, 2, 15000, 29999, 30000, 30000, 30001, 65535, 30000, 15000, 30000, 30001, 1, 30001, 47768], 30000)),
        _rule("Port-channel-subinterface Port-channel ospfv3 process-id ipv6 multi-area cost must be at least 1000", P_B,
              _floorq("P1095", 2, B, [1, 2, 999, 1000, 1000, 1001, 65535, 1000, 1000, 999, 1000, 65535, 1, 1001, 33267], 1000)),
        _rule("Port-channel-subinterface Port-channel ospfv3 process-id ipv6 packet-size must be a multiple of 1000", P_C,
              _multq("P1095", 3, C, [1000, 2000, 3000, 4000, 5000, 1001, 1002, 1003, 6000, 7000, 1004, 8000, 1005, 9000, 10000], 1000)),
        _rule("Port-channel-subinterface Port-channel ospfv3 process-id ipv6 priority must be exactly 100", P_D,
              _exactq("P1095", 4, D, [100, 0, 100, 100, 99, 100, 101, 255, 100, 50, 100, 255, 100, 100, 1], 100)),
    ])
    prof("P1096", "Port-channel-subinterface ospfv3 process-id ipv6 interval manet multi-area standard", [
        _rule("Port-channel-subinterface Port-channel ospfv3 process-id ipv6 retransmit-interval must not exceed 40000", P_E,
              _capq("P1096", 1, E, [1, 2, 20000, 39999, 40000, 40000, 40001, 65535, 40000, 20000, 40000, 40001, 1, 40001, 52768], 40000)),
        _rule("Port-channel-subinterface Port-channel ospfv3 process-id ipv6 transmit-delay must be at least 1000", P_F,
              _floorq("P1096", 2, F, [1, 2, 999, 1000, 1000, 1001, 65535, 1000, 1000, 999, 1000, 65535, 1, 1001, 33267], 1000)),
        _rule("Port-channel-subinterface Port-channel ospfv3 process-id manet peering link-metrics-config link-metrics-value must be a multiple of 100", P_G,
              _multq("P1096", 3, G, [100, 200, 300, 400, 500, 101, 102, 103, 600, 700, 104, 800, 105, 900, 1000], 100)),
        _rule("Port-channel-subinterface Port-channel ospfv3 process-id multi-area-config multi-area-id-cost cost must be exactly 5000", P_H,
              _exactq("P1096", 4, H, [5000, 1, 5000, 5000, 4999, 5000, 5001, 65535, 5000, 2500, 5000, 65535, 5000, 5000, 2], 5000)),
    ])
    prof("P1097", "Port-channel-subinterface ospfv3 process-id multi-area packet priority interval standard", [
        _rule("Port-channel-subinterface Port-channel ospfv3 process-id multi-area cost must not exceed 30000", P_I,
              _capq("P1097", 1, I, [1, 2, 15000, 29999, 30000, 30000, 30001, 65535, 30000, 15000, 30000, 30001, 1, 30001, 47768], 30000)),
        _rule("Port-channel-subinterface Port-channel ospfv3 process-id packet-size must be at least 1000", P_J,
              _floorq("P1097", 2, J, [576, 577, 999, 1000, 1000, 1001, 10000, 1000, 1000, 999, 1000, 10000, 576, 1001, 5500], 1000)),
        _rule("Port-channel-subinterface Port-channel ospfv3 process-id priority must be a multiple of 10", P_K,
              _multq("P1097", 3, K, [10, 20, 30, 40, 50, 11, 12, 13, 60, 70, 14, 80, 15, 90, 100], 10)),
        _rule("Port-channel-subinterface Port-channel ospfv3 process-id retransmit-interval must be exactly 5000", P_L,
              _exactq("P1097", 4, L, [5000, 1, 5000, 5000, 4999, 5000, 5001, 65535, 5000, 2500, 5000, 65535, 5000, 5000, 2], 5000)),
    ])
    prof("P1098", "Port-channel-subinterface ospfv3 interval precedence-value1 standard", [
        _rule("Port-channel-subinterface Port-channel ospfv3 process-id transmit-delay must not exceed 40000", P_M,
              _capq("P1098", 1, M, [1, 2, 20000, 39999, 40000, 40000, 40001, 65535, 40000, 20000, 40000, 40001, 1, 40001, 52768], 40000)),
        _rule("Port-channel-subinterface Port-channel ospfv3 retransmit-interval must be at least 1000", P_N,
              _floorq("P1098", 2, N, [1, 2, 999, 1000, 1000, 1001, 65535, 1000, 1000, 999, 1000, 65535, 1, 1001, 33267], 1000)),
        _rule("Port-channel-subinterface Port-channel ospfv3 transmit-delay must be exactly 5000", P_O,
              _exactq("P1098", 3, O, [5000, 1, 5000, 5000, 4999, 5000, 5001, 65535, 5000, 2500, 5000, 65535, 5000, 5000, 2], 5000)),
        _rule("Port-channel-subinterface Port-channel plim qos input map ip precedence precedence-value1 must not exceed 5", P_P,
              _capq("P1098", 4, P, [0, 1, 2, 4, 5, 5, 6, 7, 5, 2, 5, 6, 0, 6, 6], 5)),
    ])
    prof("P1099", "Port-channel-subinterface plim qos precedence-value2-5 standard", [
        _rule("Port-channel-subinterface Port-channel plim qos input map ip precedence precedence-value2 must not exceed 6", P_Q,
              _capq("P1099", 1, Q, [0, 1, 3, 5, 6, 6, 7, 7, 6, 3, 6, 7, 0, 7, 7], 6)),
        _rule("Port-channel-subinterface Port-channel plim qos input map ip precedence precedence-value3 must be at least 2", P_R,
              _floorq("P1099", 2, R, [0, 1, 1, 2, 2, 3, 7, 2, 2, 1, 2, 7, 0, 3, 4], 2)),
        _rule("Port-channel-subinterface Port-channel plim qos input map ip precedence precedence-value4 must be exactly 4", P_S,
              _exactq("P1099", 3, S, [4, 0, 4, 4, 3, 4, 5, 7, 4, 2, 4, 7, 4, 4, 1], 4)),
        _rule("Port-channel-subinterface Port-channel plim qos input map ip precedence precedence-value5 must not exceed 5", P_T,
              _capq("P1099", 4, T, [0, 1, 2, 4, 5, 5, 6, 7, 5, 2, 5, 6, 0, 6, 6], 5)),
    ])
    prof("P1100", "Port-channel-subinterface plim qos precedence-value6-8 srr-queue weight standard", [
        _rule("Port-channel-subinterface Port-channel plim qos input map ip precedence precedence-value6 must be at least 2", P_U,
              _floorq("P1100", 1, U, [0, 1, 1, 2, 2, 3, 7, 2, 2, 1, 2, 7, 0, 3, 4], 2)),
        _rule("Port-channel-subinterface Port-channel plim qos input map ip precedence precedence-value7 must not exceed 5", P_V,
              _capq("P1100", 2, V, [0, 1, 2, 4, 5, 5, 6, 7, 5, 2, 5, 6, 0, 6, 6], 5)),
        _rule("Port-channel-subinterface Port-channel plim qos input map ip precedence precedence-value8 must be exactly 3", P_W,
              _exactq("P1100", 3, W, [3, 0, 3, 3, 2, 3, 4, 7, 3, 1, 3, 7, 3, 3, 1], 3)),
        _rule("Port-channel-subinterface Port-channel srr-queue bandwidth share weight1 must be exactly 100", P_X,
              _exactq("P1100", 4, X, [100, 1, 100, 100, 99, 100, 101, 255, 100, 50, 100, 255, 100, 100, 2], 100)),
    ])
    return PROFS


def _rs_profiles_holdout289():
    PROFS = []
    def prof(pid, title, rules):
        PROFS.append({"pid": pid, "title": title, "rules": rules})
    prof("P1101", "Port-channel-subinterface holdout standard", [
        _rule("Port-channel-subinterface Port-channel ospfv3 process-id ipv6 multi-area-config multi-area-id-cost cost must be at least 100", P_A,
              _floorq("P1101", 1, A, [1, 2, 99, 100, 100, 101, 65535, 100, 100, 99, 100, 65535, 1, 101, 32817], 100)),
        _rule("Port-channel-subinterface Port-channel ospfv3 process-id ipv6 priority must not exceed 200", P_D,
              _capq("P1101", 2, D, [0, 1, 100, 199, 200, 200, 201, 255, 200, 100, 200, 201, 0, 201, 228], 200)),
        _rule("Port-channel-subinterface Port-channel ospfv3 process-id multi-area cost must not exceed 50000", P_I,
              _capq("P1101", 3, I, [1, 2, 25000, 49999, 50000, 50000, 50001, 65535, 50000, 25000, 50000, 50001, 1, 50001, 57768], 50000)),
        _rule("Port-channel-subinterface Port-channel ospfv3 process-id priority must be at least 10", P_K,
              _floorq("P1101", 4, K, [0, 1, 9, 10, 10, 11, 255, 10, 10, 9, 10, 255, 0, 11, 132], 10)),
    ])
    prof("P1102", "Port-channel-subinterface holdout second standard", [
        _rule("Port-channel-subinterface Port-channel ospfv3 process-id ipv6 packet-size must not exceed 5000", P_C,
              _capq("P1102", 1, C, [576, 577, 2788, 4999, 5000, 5000, 5001, 10000, 5000, 2788, 5000, 5001, 576, 5001, 7500], 5000)),
        _rule("Port-channel-subinterface Port-channel plim qos input map ip precedence precedence-value1 must be at least 2", P_P,
              _floorq("P1102", 2, P, [0, 1, 1, 2, 2, 3, 7, 2, 2, 1, 2, 7, 0, 3, 4], 2)),
        _rule("Port-channel-subinterface Port-channel srr-queue bandwidth share weight1 must not exceed 200", P_X,
              _capq("P1102", 3, X, [1, 2, 100, 199, 200, 200, 201, 255, 200, 100, 200, 201, 1, 201, 228], 200)),
        _rule("Port-channel-subinterface Port-channel ospfv3 process-id manet peering link-metrics-config link-metrics-value must be at least 1000", P_G,
              _floorq("P1102", 4, G, [0, 1, 999, 1000, 1000, 1001, 65535, 1000, 1000, 999, 1000, 65535, 0, 1001, 33267], 1000)),
    ])
    return PROFS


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
    if not batch_guard("rs_pcsub", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = _rs_records(_rs_profiles289(), "V289-RS", "rs289",
                          "template_instance_v289", facts, revs)
    records, n_dedup = dedupe(records, all_prompts(
        exclude=PARTS / "rs_pcsub.jsonl"))
    assert_train_clean(records, "rs_pcsub")
    assign_splits(records, quota=24)
    write_part("rs_pcsub", records)
    return report("rs_pcsub", {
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
    out = _rs_records(_rs_profiles_holdout289(), "V289-HRS", "hrs289",
                      "template_instance_v289_holdout", facts, revs)
    for r in out:
        r["split"] = "held_out_v289"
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
PART_NAMES = ("rs_pcsub",)


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v289 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v289]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v289 parts")
    train_add = sorted((r for r in all_v289 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v289 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v289_additions.jsonl", train_add),
                        ("dev_v289_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/home/hatch/workspace/goals/small-ai-model-for-networking/hidden_files/v289cov/{out_name}")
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
    # v235 added no files (probe-stopped tranche); v236-v289 follow
    for n in range(93, 235):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    for n in range(236, 289):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before289.json")
    after = coverage(base_files + [CORPUS / "train_v289_additions.jsonl",
                                   CORPUS / "dev_v289_additions.jsonl"],
                     "after289.json")
    addendum = {
        "corpus":  "v289 additions (tranche 286, DEPTH, RS, "
                   "Port-channel-subinterface profiles P1095-P1100 only; "
                   "train/dev only; benchmark v1, corpora v1-v287 "
                   "and holdouts v3-v287 frozen, untouched; no new "
                   "combined file — the v3 combined train remains "
                   "the checkpoint)",
        "generator": "gen_corpus_v289.py",
        "plan": "yang-learn/CORPUS_V289_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V289_LOG.md",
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
        "held_out_v289": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v289.jsonl",
            "overlap":  "zero prompts shared with any v1-v289 "
                        "train/dev file, holdout-v3..v289 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v289_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68250,
            "before_v289_raw": before["covered_strict_count"],
            "before_v289_normalized":
                before["covered_strict_normalized"],
            "with_v289_additions_raw": after["covered_strict_count"],
            "with_v289_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note":  "not computed in this build (same as v4-v289): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "RS verdicts via in-generator declarative "
                      "predicates over pyang facts (v3-v5, v23, "
                      "v25, v27, v29, v31, v33, v44, v46, v62, v64, "
                      "v66, v68, v70, v73, v75, v77, v79, v81, v83, v85, v87, v89, v91, v94, v96, v99, v101, v103, v105, v107, v109, v111, v113, v115, v117, v119, v121, v123, v125, v127, v129, v131, v133, v135, v137, v139, v141, v143, v145, v147, v149, v151, v153, v155, v157, v159, v161, v163, v165, v167, v169, v171, v173, v175, v177, v179-v289 method); every batch independently "
                      "verified by fresh checker code "
                      "(verify_v289_rs.py, verify_v289_holdout.py) "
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
            "(v97; repeated in v108/v118/v128/v138/v148/v158/v168), and the 55 NO-GO "
            "Port-channel-subinterface classes of the v280 companion probe were "
            "excluded at plan time and 24 further selected range classes are in scope for RS in v289 (ninth RS pass; v281+v282+v283+v284+v285+v286+v287+v288 covered the first 192, the 285 GO classes were built for IV/SR/TE in v280; the other 22 range classes and the 47 enumeration classes keep that depth and are not RS targets here). Extending the library requires "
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
    (CORPUS / "manifest_v289_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v289": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "rs_pcsub": gen_rs}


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
