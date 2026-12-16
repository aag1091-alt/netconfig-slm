#!/usr/bin/env python3
"""Corpus v315 generator — DEPTH tranche 312 (RS, ospfv3-under-FiftyGigabitEthernet profiles, third pass).

Plan: yang-learn/CORPUS_V315_PLAN.md. Corpus v1–v314 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v315/*.jsonl,
corpus/holdout_v315.jsonl, corpus/train_v315_additions.jsonl,
corpus/dev_v315_additions.jsonl, corpus/manifest_v315_addendum.json.

RS method is v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44/v46/v62/
v64/v66/v68/v70/v73/v75/v77/v79/v81/v83/v85/v87/v89/v91/v94/v96/
v99/v101/v103/v105/v107/v109/v111/v113/v115/v117/v119/v121/
v123/v125/v127/v129/v131/v133/v135/v137/v139/v141/v143/v145/
v147/v149/v151/v153/v155/v157/v159/v161/v163/v165/v167/v169/
v171/v173/v175/v177/v179-v314's, unchanged:
hand-authored deployment profiles (P1269–P1274 train, P1275/P1276
holdout) embedded in the prompt; each rule is a declarative
predicate over ospfv3-under-FiftyGigabitEthernet leaves whose base facts come ONLY
from pyang (wide load, via gen_corpus_v4.wide_facts / the v126
classes() table). Source modules are resolved through the
transparent-to-full path index with a src_modules_any fallback
(the v45 _src_for pattern). Profile verdicts are computed by the
in-generator predicates and re-evaluated independently by
verify_v315_rs.py / verify_v315_holdout.py (fresh code that
parses the rule text and tested value(s) back out of each
prompt). Holdout-v315 (P1275/P1276) is generated BEFORE the
train part and its profile ids never appear in train/dev
(asserted). Every profile targets DISTINCT leaves within itself
(the v23 P32 collision lesson). Supply note (plan §1): the v126 GO
set carries 103 classes (99 range / 4 enumeration); this
tranche is the THIRD RS pass over that supply (the
v282–v314 multi-pass precedent): it RS-targets the first 24
eligible range classes remaining after the v127 first pass and
the v314 second pass, disjoint from the 48 v127+v314 leaves
(the other 27 eligible range classes and the 4 enumeration
classes keep their v126 IV/SR/TE depth); the 24 rule slots
cover 24 distinct leaves,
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
PARTS = CORPUS / "parts_v315"
HOLDOUT_FILE = CORPUS / "holdout_v315.jsonl"

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v315_" not in p.name and p.name != "holdout_v315.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v315":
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
    """Holdout profiles P1275/P1276 never appear in train/dev."""
    for r in records:
        blob = r["prompt"] + r["completion"]
        for pid in ("P1275", "P1276"):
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


# ------------------------------------------------- v126 paths (third RS pass)
# The 24 RS-targeted range leaves (plan §1) — the first 24
# eligible range classes of the v126 classes() table remaining
# after the v127 first pass and the v314 second pass, in table
# order, transparent paths verbatim from that table (re-derived
# 2026-12-15: exactly 103 classes, 99 range / 4 enumeration,
# matching the v126 derivation; the other 27 eligible range and
# 4 enumeration classes are not RS targets in this tranche).
P_A = "/native/interface/FiftyGigabitEthernet/ospfv3/process-id/cost/dynamic/weight/L2-factor/value"
P_B = "/native/interface/FiftyGigabitEthernet/ospfv3/process-id/cost/dynamic/weight/resources/value"
P_C = "/native/interface/FiftyGigabitEthernet/ospfv3/process-id/cost/dynamic/weight/throughput/value"
P_D = "/native/interface/FiftyGigabitEthernet/ospfv3/process-id/cost/value"
P_E = "/native/interface/FiftyGigabitEthernet/ospfv3/process-id/hello-interval"
P_F = "/native/interface/FiftyGigabitEthernet/ospfv3/process-id/ipv4/cost-config/dynamic/default"
P_G = "/native/interface/FiftyGigabitEthernet/ospfv3/process-id/ipv4/cost-config/dynamic/hysteresis/percent"
P_H = "/native/interface/FiftyGigabitEthernet/ospfv3/process-id/ipv4/cost-config/dynamic/hysteresis/threshold"
P_I = "/native/interface/FiftyGigabitEthernet/ospfv3/process-id/ipv4/cost-config/dynamic/weight/L2-factor/value"
P_J = "/native/interface/FiftyGigabitEthernet/ospfv3/process-id/ipv4/cost-config/dynamic/weight/latency/value"
P_K = "/native/interface/FiftyGigabitEthernet/ospfv3/process-id/ipv4/cost-config/dynamic/weight/resources/value"
P_L = "/native/interface/FiftyGigabitEthernet/ospfv3/process-id/ipv4/cost-config/dynamic/weight/throughput/value"
P_M = "/native/interface/FiftyGigabitEthernet/ospfv3/process-id/ipv4/cost-config/value"
P_N = "/native/interface/FiftyGigabitEthernet/ospfv3/process-id/ipv4/cost/dynamic/default"
P_O = "/native/interface/FiftyGigabitEthernet/ospfv3/process-id/ipv4/cost/dynamic/hysteresis/percent"
P_P = "/native/interface/FiftyGigabitEthernet/ospfv3/process-id/ipv4/cost/dynamic/hysteresis/threshold"
P_Q = "/native/interface/FiftyGigabitEthernet/ospfv3/process-id/ipv4/cost/dynamic/weight/L2-factor/value"
P_R = "/native/interface/FiftyGigabitEthernet/ospfv3/process-id/ipv4/cost/dynamic/weight/latency/value"
P_S = "/native/interface/FiftyGigabitEthernet/ospfv3/process-id/ipv4/cost/dynamic/weight/resources/value"
P_T = "/native/interface/FiftyGigabitEthernet/ospfv3/process-id/ipv4/cost/dynamic/weight/throughput/value"
P_U = "/native/interface/FiftyGigabitEthernet/ospfv3/process-id/ipv4/dead-interval"
P_V = "/native/interface/FiftyGigabitEthernet/ospfv3/process-id/ipv4/manet/peering/link-metrics-config/link-metrics-value"
P_W = "/native/interface/FiftyGigabitEthernet/ospfv3/process-id/ipv4/multi-area-config/multi-area-id-cost/cost"
P_X = "/native/interface/FiftyGigabitEthernet/ospfv3/process-id/ipv4/multi-area/cost"

A = "The process ospfv3 cost L2-factor weight"
B = "The process ospfv3 cost resources weight"
C = "The process ospfv3 cost throughput weight"
D = "The process ospfv3 cost value"
E = "The process ospfv3 hello-interval"
F = "The process ipv4 ospfv3 cost-config dynamic default"
G = "The process ipv4 ospfv3 cost-config hysteresis percent"
H = "The process ipv4 ospfv3 cost-config hysteresis threshold"
I = "The process ipv4 ospfv3 cost-config L2-factor weight"
J = "The process ipv4 ospfv3 cost-config latency weight"
K = "The process ipv4 ospfv3 cost-config resources weight"
L = "The process ipv4 ospfv3 cost-config throughput weight"
M = "The process ipv4 ospfv3 cost-config value"
N = "The process ipv4 ospfv3 cost dynamic default"
O = "The process ipv4 ospfv3 cost hysteresis percent"
Pp = "The process ipv4 ospfv3 cost hysteresis threshold"
Q = "The process ipv4 ospfv3 cost L2-factor weight"
R = "The process ipv4 ospfv3 cost latency weight"
S = "The process ipv4 ospfv3 cost resources weight"
T = "The process ipv4 ospfv3 cost throughput weight"
U = "The process ipv4 ospfv3 dead-interval"
V = "The process ipv4 ospfv3 link-metrics value"
W = "The process ipv4 ospfv3 multi-area-id cost"
X = "The process ipv4 ospfv3 multi-area cost"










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


def _rs_profiles315():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P1269", "ospfv3 process cost weight third pass standard", [
        _rule("process ospfv3 cost L2-factor weight must not exceed 80", P_A,
              _capq("P1269", 1, A, [0, 1, 40, 79, 80, 80, 81, 100, 80, 40, 80, 81, 0, 81, 90], 80)),
        _rule("process ospfv3 cost resources weight must be at least 20", P_B,
              _floorq("P1269", 2, B, [0, 1, 19, 20, 20, 21, 100, 20, 20, 19, 20, 100, 0, 21, 60], 20)),
        _rule("process ospfv3 cost throughput weight must be a multiple of 10", P_C,
              _multq("P1269", 3, C, [10, 20, 30, 40, 50, 11, 12, 13, 60, 70, 14, 80, 15, 90, 100], 10)),
        _rule("process ospfv3 cost value must be exactly 5000", P_D,
              _exactq("P1269", 4, D, [5000, 1, 5000, 5000, 4999, 5000, 5001, 65535, 5000, 2500, 5000, 65535, 5000, 5000, 2], 5000)),
    ])
    prof("P1270", "ospfv3 process hello ipv4 cost-config third pass standard", [
        _rule("process ospfv3 hello-interval must not exceed 30", P_E,
              _capq("P1270", 1, E, [1, 2, 15, 29, 30, 30, 31, 65535, 30, 15, 30, 31, 1, 31, 32783], 30)),
        _rule("process ipv4 ospfv3 cost-config dynamic default must be at least 1000", P_F,
              _floorq("P1270", 2, F, [0, 1, 999, 1000, 1000, 1001, 65535, 1000, 1000, 999, 1000, 65535, 0, 1001, 33267], 1000)),
        _rule("process ipv4 ospfv3 cost-config hysteresis percent must be a multiple of 5", P_G,
              _multq("P1270", 3, G, [5, 10, 15, 20, 25, 6, 7, 8, 30, 35, 9, 40, 10, 45, 50], 5)),
        _rule("process ipv4 ospfv3 cost-config hysteresis threshold must be exactly 10000", P_H,
              _exactq("P1270", 4, H, [10000, 0, 10000, 10000, 9999, 10000, 10001, 65535, 10000, 5000, 10000, 65535, 10000, 10000, 1], 10000)),
    ])
    prof("P1271", "ospfv3 process ipv4 cost-config weight third pass standard", [
        _rule("process ipv4 ospfv3 cost-config L2-factor weight must not exceed 75", P_I,
              _capq("P1271", 1, I, [0, 1, 37, 74, 75, 75, 76, 100, 75, 37, 75, 76, 0, 76, 88], 75)),
        _rule("process ipv4 ospfv3 cost-config latency weight must be at least 10", P_J,
              _floorq("P1271", 2, J, [0, 1, 9, 10, 10, 11, 100, 10, 10, 9, 10, 100, 0, 11, 55], 10)),
        _rule("process ipv4 ospfv3 cost-config resources weight must be a multiple of 5", P_K,
              _multq("P1271", 3, K, [5, 10, 15, 20, 25, 6, 7, 8, 30, 35, 9, 40, 10, 45, 50], 5)),
        _rule("process ipv4 ospfv3 cost-config throughput weight must be exactly 50", P_L,
              _exactq("P1271", 4, L, [50, 0, 50, 50, 49, 50, 51, 100, 50, 25, 50, 100, 50, 50, 1], 50)),
    ])
    prof("P1272", "ospfv3 process ipv4 cost-config cost third pass standard", [
        _rule("process ipv4 ospfv3 cost-config value must not exceed 50000", P_M,
              _capq("P1272", 1, M, [1, 2, 25000, 49999, 50000, 50000, 50001, 65535, 50000, 25000, 50000, 50001, 1, 50001, 57768], 50000)),
        _rule("process ipv4 ospfv3 cost dynamic default must be at least 2000", P_N,
              _floorq("P1272", 2, N, [0, 1, 1999, 2000, 2000, 2001, 65535, 2000, 2000, 1999, 2000, 65535, 0, 2001, 33767], 2000)),
        _rule("process ipv4 ospfv3 cost hysteresis percent must be a multiple of 5", P_O,
              _multq("P1272", 3, O, [5, 10, 15, 20, 25, 6, 7, 8, 30, 35, 9, 40, 10, 45, 50], 5)),
        _rule("process ipv4 ospfv3 cost hysteresis threshold must be exactly 5000", P_P,
              _exactq("P1272", 4, Pp, [5000, 0, 5000, 5000, 4999, 5000, 5001, 65535, 5000, 2500, 5000, 65535, 5000, 5000, 1], 5000)),
    ])
    prof("P1273", "ospfv3 process ipv4 cost weight third pass standard", [
        _rule("process ipv4 ospfv3 cost L2-factor weight must not exceed 80", P_Q,
              _capq("P1273", 1, Q, [0, 1, 40, 79, 80, 80, 81, 100, 80, 40, 80, 81, 0, 81, 90], 80)),
        _rule("process ipv4 ospfv3 cost latency weight must be at least 20", P_R,
              _floorq("P1273", 2, R, [0, 1, 19, 20, 20, 21, 100, 20, 20, 19, 20, 100, 0, 21, 60], 20)),
        _rule("process ipv4 ospfv3 cost resources weight must be a multiple of 10", P_S,
              _multq("P1273", 3, S, [10, 20, 30, 40, 50, 11, 12, 13, 60, 70, 14, 80, 15, 90, 100], 10)),
        _rule("process ipv4 ospfv3 cost throughput weight must be exactly 40", P_T,
              _exactq("P1273", 4, T, [40, 0, 40, 40, 39, 40, 41, 100, 40, 20, 40, 100, 40, 40, 1], 40)),
    ])
    prof("P1274", "ospfv3 process ipv4 interval multi-area third pass standard", [
        _rule("process ipv4 ospfv3 dead-interval must not exceed 120", P_U,
              _capq("P1274", 1, U, [1, 2, 60, 119, 120, 120, 121, 65535, 120, 60, 120, 121, 1, 121, 32828], 120)),
        _rule("process ipv4 ospfv3 link-metrics value must be at least 1000", P_V,
              _floorq("P1274", 2, V, [0, 1, 999, 1000, 1000, 1001, 65535, 1000, 1000, 999, 1000, 65535, 0, 1001, 33267], 1000)),
        _rule("process ipv4 ospfv3 multi-area-id cost must be a multiple of 1000", P_W,
              _multq("P1274", 3, W, [1000, 2000, 3000, 4000, 5000, 1001, 1002, 1003, 6000, 7000, 1004, 8000, 1005, 9000, 10000], 1000)),
        _rule("process ipv4 ospfv3 multi-area cost must be exactly 12345", P_X,
              _exactq("P1274", 4, X, [12345, 1, 12345, 12345, 12344, 12345, 12346, 65535, 12345, 6173, 12345, 65535, 12345, 12345, 2], 12345)),
    ])
    return P


def _rs_profiles_holdout315():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P1275", "ospfv3 holdout third pass standard", [
        _rule("process ospfv3 cost L2-factor weight must be at least 30", P_A,
              _floorq("P1275", 1, A, [0, 1, 29, 30, 30, 31, 100, 30, 30, 29, 30, 100, 0, 31, 65], 30)),
        _rule("process ipv4 ospfv3 cost-config dynamic default must not exceed 50000", P_F,
              _capq("P1275", 2, F, [0, 1, 25000, 49999, 50000, 50000, 50001, 65535, 50000, 25000, 50000, 50001, 0, 50001, 57768], 50000)),
        _rule("process ipv4 ospfv3 cost-config latency weight must not exceed 90", P_J,
              _capq("P1275", 3, J, [0, 1, 45, 89, 90, 90, 91, 100, 90, 45, 90, 91, 0, 91, 95], 90)),
        _rule("process ipv4 ospfv3 multi-area cost must be exactly 23456", P_X,
              _exactq("P1275", 4, X, [23456, 1, 23456, 23456, 23455, 23456, 23457, 65535, 23456, 11728, 23456, 65535, 23456, 23456, 2], 23456)),
    ])
    prof("P1276", "ospfv3 holdout third pass relation standard", [
        _rule("process ospfv3 cost throughput weight must not exceed 60", P_C,
              _capq("P1276", 1, C, [0, 1, 30, 59, 60, 60, 61, 100, 60, 30, 60, 61, 0, 61, 80], 60)),
        _rule("process ipv4 ospfv3 cost-config value must be a multiple of 1000", P_M,
              _multq("P1276", 2, M, [1000, 2000, 3000, 4000, 5000, 1001, 1002, 1003, 6000, 7000, 1004, 8000, 1005, 9000, 10000], 1000)),
        _rule("process ipv4 ospfv3 cost L2-factor weight must be at least 30", P_Q,
              _floorq("P1276", 3, Q, [0, 1, 29, 30, 30, 31, 100, 30, 30, 29, 30, 100, 0, 31, 65], 30)),
        _rule("process ipv4 ospfv3 dead-interval must be at least 60", P_U,
              _floorq("P1276", 4, U, [1, 2, 59, 60, 60, 61, 65535, 60, 60, 59, 60, 65535, 1, 61, 32797], 60)),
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
    if not batch_guard("rs_50ospf", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = _rs_records(_rs_profiles315(), "V315-RS", "rs315",
                          "template_instance_v315", facts, revs)
    records, n_dedup = dedupe(records, all_prompts(
        exclude=PARTS / "rs_50ospf.jsonl"))
    assert_train_clean(records, "rs_50ospf")
    assign_splits(records, quota=24)
    write_part("rs_50ospf", records)
    return report("rs_50ospf", {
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
    out = _rs_records(_rs_profiles_holdout315(), "V315-HRS", "hrs315",
                      "template_instance_v315_holdout", facts, revs)
    for r in out:
        r["split"] = "held_out_v315"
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
PART_NAMES = ("rs_50ospf",)


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v315 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v315]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v315 parts")
    train_add = sorted((r for r in all_v315 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v315 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v315_additions.jsonl", train_add),
                        ("dev_v315_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/home/hatch/workspace/goals/small-ai-model-for-networking/hidden_files/v315cov/{out_name}")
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
    # v235 added no files (probe-stopped tranche); v236-v314 follow
    for n in range(93, 235):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    for n in range(236, 315):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before315.json")
    after = coverage(base_files + [CORPUS / "train_v315_additions.jsonl",
                                   CORPUS / "dev_v315_additions.jsonl"],
                     "after315.json")
    addendum = {
        "corpus":  "v315 additions (tranche 312, DEPTH, RS, "
                   "ospfv3-under-FiftyGigabitEthernet profiles P1269-P1274 only (third RS pass); "
                   "train/dev only; benchmark v1, corpora v1-v314 "
                   "and holdouts v3-v314 frozen, untouched; no new "
                   "combined file — the v3 combined train remains "
                   "the checkpoint)",
        "generator": "gen_corpus_v315.py",
        "plan": "yang-learn/CORPUS_V315_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V315_LOG.md",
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
        "held_out_v315": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v315.jsonl",
            "overlap":  "zero prompts shared with any v1-v315 "
                        "train/dev file, holdout-v3..v314 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v315_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68248,
            "before_v315_raw": before["covered_strict_count"],
            "before_v315_normalized":
                before["covered_strict_normalized"],
            "with_v315_additions_raw": after["covered_strict_count"],
            "with_v315_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note":  "not computed in this build (same as v4-v314): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "RS verdicts via in-generator declarative "
                      "predicates over pyang facts (v3-v5, v23, "
                      "v25, v27, v29, v31, v33, v44, v46, v62, v64, "
                      "v66, v68, v70, v73, v75, v77, v79, v81, v83, v85, v87, v89, v91, v94, v96, v99, v101, v103, v105, v107, v109, v111, v113, v115-v314 method); every batch independently "
                      "verified by fresh checker code "
                      "(verify_v315_rs.py, verify_v315_holdout.py) "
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
            "Cisco-IOS-XE-track (v78), and the three direct radius-server leaves fail as plain members of their own container (v80), and the five snmp pimstdmib period leaves fail on the Cisco-IOS-XE-multicast:pimstdmib member (v84), and all 19 buffers candidates fail (v86), and the four mac classes and two system mmode classes fail (v88), and the 83 smaller-subtree classes fail (v90), and the whole /native/ip + /native/ipv6 trees fail (v92), and the 62 NO-GO FiftyGigabitEthernet classes of the v124 probe fail, and the four ospfv3 multi-area-id-cost classes reject leaf-omitted SR/TE states (v95/v106/v116/v126), and 24 further selected range classes of the v126 ospfv3-under-FiftyGigabitEthernet supply are in scope for RS in v315 (third RS pass; v127 covered the first 24 and v314 the next 24, the 103 GO classes were built for IV/SR/TE in v126; the other 27 eligible range classes and the 4 enumeration classes keep that depth and are not RS targets here). Extending the library requires "
            "re-validating all prior verdicts and was NOT done.",
            "VRF_DEF_MUST: static routes under ip/route/vrf "
            "require a full /native/vrf definition subtree to "
            "satisfy a cross-tree must; VRF route variants remain "
            "out of IV/SR/TE scope.",
            "NO_RENDERER: no deterministic CLI renderer exists "
            "for the new families, so PV was skipped for them."]}
    (CORPUS / "manifest_v315_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v315": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "rs_50ospf": gen_rs}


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
