#!/usr/bin/env python3
"""Corpus v307 generator — DEPTH tranche 304 (RS, ospfv3-under-FortyGigabitEthernet profiles, second pass).

Plan: yang-learn/CORPUS_V307_PLAN.md. Corpus v1–v306 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v307/*.jsonl,
corpus/holdout_v307.jsonl, corpus/train_v307_additions.jsonl,
corpus/dev_v307_additions.jsonl, corpus/manifest_v307_addendum.json.

RS method is v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44/v46/v62/
v64/v66/v68/v70/v73/v75/v77/v79/v81/v83/v85/v87/v89/v91/v94/v96/
v99/v101/v103/v105/v107/v109/v111/v113/v115/v117/v119/v121/
v123/v125/v127/v129/v131/v133/v135/v137/v139/v141/v143/v145/
v147/v149/v151/v153/v155/v157/v159/v161/v163/v165/v167/v169/
v171/v173/v175/v177/v179-v306's, unchanged:
hand-authored deployment profiles (P1214–P1219 train, P1220/P1221
holdout) embedded in the prompt; each rule is a declarative
predicate over ospfv3-under-FortyGigabitEthernet leaves whose base facts come ONLY
from pyang (wide load, via gen_corpus_v4.wide_facts / the v116
classes() table). Source modules are resolved through the
transparent-to-full path index with a src_modules_any fallback
(the v45 _src_for pattern). Profile verdicts are computed by the
in-generator predicates and re-evaluated independently by
verify_v307_rs.py / verify_v307_holdout.py (fresh code that
parses the rule text and tested value(s) back out of each
prompt). Holdout-v307 (P1220/P1221) is generated BEFORE the
train part and its profile ids never appear in train/dev
(asserted). Every profile targets DISTINCT leaves within itself
(the v23 P32 collision lesson). Supply note (plan §1): the v116 GO
set carries 103 classes (99 range / 4 enumeration); this
tranche is the SECOND RS pass over that supply (the
v282–v306 multi-pass precedent): it RS-targets the first 24
eligible range classes remaining after the v117 first pass only,
disjoint from the 24 v117 first-pass leaves (the other 51
eligible range classes and the 4 enumeration classes keep their
v116 IV/SR/TE depth); the 24 rule slots cover 24 distinct leaves,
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
PARTS = CORPUS / "parts_v307"
HOLDOUT_FILE = CORPUS / "holdout_v307.jsonl"

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v307_" not in p.name and p.name != "holdout_v307.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v307":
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
    """Holdout profiles P1220/P1221 never appear in train/dev."""
    for r in records:
        blob = r["prompt"] + r["completion"]
        for pid in ("P1220", "P1221"):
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


# ------------------------------------------------- v116 paths (second RS pass)
# The 24 RS-targeted range leaves (plan §1) — the first 24
# eligible range classes of the v116 classes() table remaining
# after the v117 first pass, in table order, transparent paths
# verbatim from that table (re-derived 2026-12-15: exactly 103
# classes, 99 range / 4 enumeration, matching the v116
# derivation; the other 51 eligible range and 4 enumeration
# classes are not RS targets in this tranche).
P_A = "/native/interface/FortyGigabitEthernet/ospfv3/cost-config/dynamic/hysteresis/threshold"
P_B = "/native/interface/FortyGigabitEthernet/ospfv3/cost-config/dynamic/weight/L2-factor/value"
P_C = "/native/interface/FortyGigabitEthernet/ospfv3/cost-config/dynamic/weight/latency/value"
P_D = "/native/interface/FortyGigabitEthernet/ospfv3/cost-config/dynamic/weight/resources/value"
P_E = "/native/interface/FortyGigabitEthernet/ospfv3/cost-config/dynamic/weight/throughput/value"
P_F = "/native/interface/FortyGigabitEthernet/ospfv3/cost/dynamic/default"
P_G = "/native/interface/FortyGigabitEthernet/ospfv3/cost/dynamic/hysteresis/percent"
P_H = "/native/interface/FortyGigabitEthernet/ospfv3/cost/dynamic/hysteresis/threshold"
P_I = "/native/interface/FortyGigabitEthernet/ospfv3/cost/dynamic/weight/L2-factor/value"
P_J = "/native/interface/FortyGigabitEthernet/ospfv3/cost/dynamic/weight/latency/value"
P_K = "/native/interface/FortyGigabitEthernet/ospfv3/cost/dynamic/weight/resources/value"
P_L = "/native/interface/FortyGigabitEthernet/ospfv3/cost/dynamic/weight/throughput/value"
P_M = "/native/interface/FortyGigabitEthernet/ospfv3/manet/peering/link-metrics-config/link-metrics-value"
P_N = "/native/interface/FortyGigabitEthernet/ospfv3/multi-area-config/multi-area-id-cost/cost"
P_O = "/native/interface/FortyGigabitEthernet/ospfv3/multi-area/cost"
P_P = "/native/interface/FortyGigabitEthernet/ospfv3/process-id/cost-config/dynamic/default"
P_Q = "/native/interface/FortyGigabitEthernet/ospfv3/process-id/cost-config/dynamic/hysteresis/percent"
P_R = "/native/interface/FortyGigabitEthernet/ospfv3/process-id/cost-config/dynamic/weight/L2-factor/value"
P_S = "/native/interface/FortyGigabitEthernet/ospfv3/process-id/cost-config/dynamic/weight/latency/value"
P_T = "/native/interface/FortyGigabitEthernet/ospfv3/process-id/cost-config/dynamic/weight/resources/value"
P_U = "/native/interface/FortyGigabitEthernet/ospfv3/process-id/cost-config/dynamic/weight/throughput/value"
P_V = "/native/interface/FortyGigabitEthernet/ospfv3/process-id/cost/dynamic/default"
P_W = "/native/interface/FortyGigabitEthernet/ospfv3/process-id/cost/dynamic/hysteresis/percent"
P_X = "/native/interface/FortyGigabitEthernet/ospfv3/process-id/cost/dynamic/hysteresis/threshold"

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


def _rs_profiles307():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P1214", "ospfv3 cost-config second pass standard", [
        _rule("ospfv3 cost-config hysteresis threshold must not exceed 32768", P_A,
              _capq("P1214", 1, A, [0, 1, 16384, 32767, 32768, 32768, 32769, 65535, 32768, 16384, 32768, 32769, 0, 32769, 49152], 32768)),
        _rule("ospfv3 cost-config L2-factor weight must be at least 10", P_B,
              _floorq("P1214", 2, B, [0, 1, 9, 10, 10, 11, 100, 10, 10, 9, 10, 100, 0, 11, 55], 10)),
        _rule("ospfv3 cost-config latency weight must be a multiple of 5", P_C,
              _multq("P1214", 3, C, [5, 10, 15, 20, 25, 6, 7, 8, 30, 35, 9, 40, 10, 45, 50], 5)),
        _rule("ospfv3 cost-config resources weight must be exactly 50", P_D,
              _exactq("P1214", 4, D, [50, 0, 50, 50, 49, 50, 51, 100, 50, 25, 50, 100, 50, 50, 1], 50)),
    ])
    prof("P1215", "ospfv3 cost-config cost second pass standard", [
        _rule("ospfv3 cost-config throughput weight must not exceed 75", P_E,
              _capq("P1215", 1, E, [0, 1, 37, 74, 75, 75, 76, 100, 75, 37, 75, 76, 0, 76, 88], 75)),
        _rule("ospfv3 cost dynamic default must be at least 1000", P_F,
              _floorq("P1215", 2, F, [0, 1, 999, 1000, 1000, 1001, 65535, 1000, 1000, 999, 1000, 65535, 0, 1001, 33267], 1000)),
        _rule("ospfv3 cost hysteresis percent must be a multiple of 5", P_G,
              _multq("P1215", 3, G, [5, 10, 15, 20, 25, 6, 7, 8, 30, 35, 9, 40, 10, 45, 50], 5)),
        _rule("ospfv3 cost hysteresis threshold must be exactly 10000", P_H,
              _exactq("P1215", 4, H, [10000, 0, 10000, 10000, 9999, 10000, 10001, 65535, 10000, 5000, 10000, 65535, 10000, 10000, 1], 10000)),
    ])
    prof("P1216", "ospfv3 cost weight second pass standard", [
        _rule("ospfv3 cost L2-factor weight must not exceed 80", P_I,
              _capq("P1216", 1, I, [0, 1, 40, 79, 80, 80, 81, 100, 80, 40, 80, 81, 0, 81, 90], 80)),
        _rule("ospfv3 cost latency weight must be at least 20", P_J,
              _floorq("P1216", 2, J, [0, 1, 19, 20, 20, 21, 100, 20, 20, 19, 20, 100, 0, 21, 60], 20)),
        _rule("ospfv3 cost resources weight must be a multiple of 10", P_K,
              _multq("P1216", 3, K, [10, 20, 30, 40, 50, 11, 12, 13, 60, 70, 14, 80, 15, 90, 100], 10)),
        _rule("ospfv3 cost throughput weight must be exactly 40", P_L,
              _exactq("P1216", 4, L, [40, 0, 40, 40, 39, 40, 41, 100, 40, 20, 40, 100, 40, 40, 1], 40)),
    ])
    prof("P1217", "ospfv3 manet multi-area second pass standard", [
        _rule("ospfv3 link-metrics value must not exceed 60000", P_M,
              _capq("P1217", 1, M, [0, 1, 30000, 59999, 60000, 60000, 60001, 65535, 60000, 30000, 60000, 60001, 0, 60001, 62768], 60000)),
        _rule("ospfv3 multi-area-id cost must be at least 500", P_N,
              _floorq("P1217", 2, N, [1, 2, 499, 500, 500, 501, 65535, 500, 500, 499, 500, 65535, 1, 501, 33017], 500)),
        _rule("ospfv3 multi-area cost must be a multiple of 1000", P_O,
              _multq("P1217", 3, O, [1000, 2000, 3000, 4000, 5000, 1001, 1002, 1003, 6000, 7000, 1004, 8000, 1005, 9000, 10000], 1000)),
        _rule("process ospfv3 cost-config dynamic default must be exactly 32768", P_P,
              _exactq("P1217", 4, Pp, [32768, 0, 32768, 32768, 32767, 32768, 32769, 65535, 32768, 16384, 32768, 65535, 32768, 32768, 1], 32768)),
    ])
    prof("P1218", "ospfv3 process cost-config second pass standard", [
        _rule("process ospfv3 cost-config hysteresis percent must not exceed 90", P_Q,
              _capq("P1218", 1, Q, [1, 2, 45, 89, 90, 90, 91, 100, 90, 45, 90, 91, 1, 91, 95], 90)),
        _rule("process ospfv3 cost-config L2-factor weight must be at least 10", P_R,
              _floorq("P1218", 2, R, [0, 1, 9, 10, 10, 11, 100, 10, 10, 9, 10, 100, 0, 11, 55], 10)),
        _rule("process ospfv3 cost-config latency weight must be a multiple of 5", P_S,
              _multq("P1218", 3, S, [5, 10, 15, 20, 25, 6, 7, 8, 30, 35, 9, 40, 10, 45, 50], 5)),
        _rule("process ospfv3 cost-config resources weight must be exactly 70", P_T,
              _exactq("P1218", 4, T, [70, 0, 70, 70, 69, 70, 71, 100, 70, 35, 70, 100, 70, 70, 1], 70)),
    ])
    prof("P1219", "ospfv3 process cost second pass standard", [
        _rule("process ospfv3 cost-config throughput weight must not exceed 60", P_U,
              _capq("P1219", 1, U, [0, 1, 30, 59, 60, 60, 61, 100, 60, 30, 60, 61, 0, 61, 80], 60)),
        _rule("process ospfv3 cost dynamic default must be at least 2000", P_V,
              _floorq("P1219", 2, V, [0, 1, 1999, 2000, 2000, 2001, 65535, 2000, 2000, 1999, 2000, 65535, 0, 2001, 33767], 2000)),
        _rule("process ospfv3 cost hysteresis percent must be a multiple of 5", P_W,
              _multq("P1219", 3, W, [5, 10, 15, 20, 25, 6, 7, 8, 30, 35, 9, 40, 10, 45, 50], 5)),
        _rule("process ospfv3 cost hysteresis threshold must be exactly 5000", P_X,
              _exactq("P1219", 4, X, [5000, 0, 5000, 5000, 4999, 5000, 5001, 65535, 5000, 2500, 5000, 65535, 5000, 5000, 1], 5000)),
    ])
    return P


def _rs_profiles_holdout307():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P1220", "ospfv3 holdout second pass standard", [
        _rule("ospfv3 cost-config hysteresis threshold must be at least 1000", P_A,
              _floorq("P1220", 1, A, [0, 1, 999, 1000, 1000, 1001, 65535, 1000, 1000, 999, 1000, 65535, 0, 1001, 33267], 1000)),
        _rule("ospfv3 cost dynamic default must not exceed 50000", P_F,
              _capq("P1220", 2, F, [0, 1, 25000, 49999, 50000, 50000, 50001, 65535, 50000, 25000, 50000, 50001, 0, 50001, 57768], 50000)),
        _rule("ospfv3 cost latency weight must not exceed 90", P_J,
              _capq("P1220", 3, J, [0, 1, 45, 89, 90, 90, 91, 100, 90, 45, 90, 91, 0, 91, 95], 90)),
        _rule("ospfv3 multi-area cost must be exactly 12345", P_O,
              _exactq("P1220", 4, O, [12345, 1, 12345, 12345, 12344, 12345, 12346, 65535, 12345, 6173, 12345, 65535, 12345, 12345, 2], 12345)),
    ])
    prof("P1221", "ospfv3 holdout second pass relation standard", [
        _rule("ospfv3 cost-config latency weight must not exceed 60", P_C,
              _capq("P1221", 1, C, [0, 1, 30, 59, 60, 60, 61, 100, 60, 30, 60, 61, 0, 61, 80], 60)),
        _rule("ospfv3 link-metrics value must be a multiple of 1000", P_M,
              _multq("P1221", 2, M, [1000, 2000, 3000, 4000, 5000, 1001, 1002, 1003, 6000, 7000, 1004, 8000, 1005, 9000, 10000], 1000)),
        _rule("process ospfv3 cost-config hysteresis percent must be at least 20", P_Q,
              _floorq("P1221", 3, Q, [1, 2, 19, 20, 20, 21, 100, 20, 20, 19, 20, 100, 1, 21, 60], 20)),
        _rule("process ospfv3 cost-config throughput weight must be at least 30", P_U,
              _floorq("P1221", 4, U, [0, 1, 29, 30, 30, 31, 100, 30, 30, 29, 30, 100, 0, 31, 65], 30)),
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
    if not batch_guard("rs_fospf", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = _rs_records(_rs_profiles307(), "V307-RS", "rs307",
                          "template_instance_v307", facts, revs)
    records, n_dedup = dedupe(records, all_prompts(
        exclude=PARTS / "rs_fospf.jsonl"))
    assert_train_clean(records, "rs_fospf")
    assign_splits(records, quota=24)
    write_part("rs_fospf", records)
    return report("rs_fospf", {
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
    out = _rs_records(_rs_profiles_holdout307(), "V307-HRS", "hrs307",
                      "template_instance_v307_holdout", facts, revs)
    for r in out:
        r["split"] = "held_out_v307"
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
PART_NAMES = ("rs_fospf",)


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v307 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v307]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v307 parts")
    train_add = sorted((r for r in all_v307 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v307 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v307_additions.jsonl", train_add),
                        ("dev_v307_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/home/hatch/workspace/goals/small-ai-model-for-networking/hidden_files/v307cov/{out_name}")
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
    # v235 added no files (probe-stopped tranche); v236-v306 follow
    for n in range(93, 235):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    for n in range(236, 307):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before307.json")
    after = coverage(base_files + [CORPUS / "train_v307_additions.jsonl",
                                   CORPUS / "dev_v307_additions.jsonl"],
                     "after307.json")
    addendum = {
        "corpus":  "v307 additions (tranche 304, DEPTH, RS, "
                   "ospfv3-under-FortyGigabitEthernet profiles P1214-P1219 only (second RS pass); "
                   "train/dev only; benchmark v1, corpora v1-v306 "
                   "and holdouts v3-v306 frozen, untouched; no new "
                   "combined file — the v3 combined train remains "
                   "the checkpoint)",
        "generator": "gen_corpus_v307.py",
        "plan": "yang-learn/CORPUS_V307_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V307_LOG.md",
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
        "held_out_v307": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v307.jsonl",
            "overlap":  "zero prompts shared with any v1-v307 "
                        "train/dev file, holdout-v3..v306 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v307_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68248,
            "before_v307_raw": before["covered_strict_count"],
            "before_v307_normalized":
                before["covered_strict_normalized"],
            "with_v307_additions_raw": after["covered_strict_count"],
            "with_v307_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note":  "not computed in this build (same as v4-v306): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "RS verdicts via in-generator declarative "
                      "predicates over pyang facts (v3-v5, v23, "
                      "v25, v27, v29, v31, v33, v44, v46, v62, v64, "
                      "v66, v68, v70, v73, v75, v77, v79, v81, v83, v85, v87, v89, v91, v94, v96, v99, v101, v103, v105, v107, v109, v111, v113, v115, v117, v281-v306 method); every batch independently "
                      "verified by fresh checker code "
                      "(verify_v307_rs.py, verify_v307_holdout.py) "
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
            "Cisco-IOS-XE-track (v78), and the three direct radius-server leaves fail as plain members of their own container (v80), and the five snmp pimstdmib period leaves fail on the Cisco-IOS-XE-multicast:pimstdmib member (v84), and all 19 buffers candidates fail (v86), and the four mac classes and two system mmode classes fail (v88), and the 83 smaller-subtree classes fail (v90), and the whole /native/ip + /native/ipv6 trees fail (v92), and the 63 NO-GO FortyGigabitEthernet classes of the v114 probe fail, and the four ospfv3 multi-area-id-cost classes reject leaf-omitted SR/TE states (v95/v106/v116), and 24 further selected range classes of the v116 ospfv3-under-FortyGigabitEthernet supply are in scope for RS in v307 (second RS pass; v117 covered the first 24, the 103 GO classes were built for IV/SR/TE in v116; the other 51 eligible range classes and the 4 enumeration classes keep that depth and are not RS targets here). Extending the library requires "
            "re-validating all prior verdicts and was NOT done.",
            "VRF_DEF_MUST: static routes under ip/route/vrf "
            "require a full /native/vrf definition subtree to "
            "satisfy a cross-tree must; VRF route variants remain "
            "out of IV/SR/TE scope.",
            "NO_RENDERER: no deterministic CLI renderer exists "
            "for the new families, so PV was skipped for them."]}
    (CORPUS / "manifest_v307_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v307": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "rs_fospf": gen_rs}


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
