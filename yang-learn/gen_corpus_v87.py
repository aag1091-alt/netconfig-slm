#!/usr/bin/env python3
"""Corpus v87 generator — DEPTH tranche 85 (RS, archive + exception + memory + process + scheduler + service profiles).

Plan: yang-learn/CORPUS_V87_PLAN.md. Corpus v1–v86 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v87/*.jsonl,
corpus/holdout_v87.jsonl, corpus/train_v87_additions.jsonl,
corpus/dev_v87_additions.jsonl, corpus/manifest_v87_addendum.json.

RS method is v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44/v46/v62/
v64/v66/v68/v70/v73/v75/v77/v79/v81/v83/v85's, unchanged: hand-authored
deployment profiles (P271–P276 train, P277/P278 holdout) embedded
in the prompt; each rule is a declarative predicate over
archive/exception/memory/process/scheduler/service leaves whose base facts come ONLY
from pyang (wide load, via
gen_corpus_v4.wide_facts). Source modules are resolved through
the transparent-to-full path index with a src_modules_any
fallback (the v45 _src_for pattern). Profile verdicts are
computed by the in-generator predicates and re-evaluated
independently by verify_v87_rs.py / verify_v87_holdout.py (fresh
code that parses the rule text and tested value(s) back out of
each prompt). Holdout-v87 (P277/P278) is generated BEFORE the
train part and its profile ids never appear in train/dev
(asserted). Every profile targets at least four DISTINCT leaves
(the v23 P32 collision lesson). Supply note (plan §1): the v84
GO set carries 35 range classes, so the 24 train rules use 25
distinct leaves with no reuse anywhere in train; disclosed in
the plan.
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
PARTS = CORPUS / "parts_v87"
HOLDOUT_FILE = CORPUS / "holdout_v87.jsonl"

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v87_" not in p.name and p.name != "holdout_v87.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v87":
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
    """Holdout profiles P277/P278 never appear in train/dev."""
    for r in records:
        blob = r["prompt"] + r["completion"]
        for pid in ("P277", "P278"):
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



# ------------------------------------------------- v86 paths
# The 25 train rule leaves (plan §1), transparent paths verbatim
# from CORPUS_V86_PLAN.md §1. v87 profiles target all 25 in train.
P_A = "/native/archive/log/config/logging/size"
P_B = "/native/archive/maximum"
P_C = "/native/archive/time-period"
P_D = "/native/exception/crashinfo/buffersize"
P_E = "/native/exception/crashinfo/maximum/files"
P_F = "/native/memory/chunk/siblings/threshold"
P_G = "/native/memory/free/low-watermark/IO"
P_H = "/native/memory/free/low-watermark/processor"
P_I = "/native/memory/reserve/critical/memory-range"
P_J = "/native/memory/statistics/history/table"
P_K = "/native/process/cpu/extended/history"
P_L = "/native/process/cpu/statistics/limit/entry-percentage/entry-range"
P_M = "/native/process/cpu/statistics/limit/entry-percentage/size"
P_N = "/native/scheduler/allocate/interrupt-time"
P_O = "/native/scheduler/allocate/process-time"
P_P = "/native/scheduler/interval"
P_Q = "/native/scheduler/runtime/netinput"
P_R = "/native/service/counters/max/age"
P_S = "/native/service/heartbeat/fatal-count"
P_T = "/native/service/heartbeat/interrupt-interval"
P_U = "/native/service/heartbeat/interrupt-max"
P_V = "/native/service/heartbeat/transmit-interval"
P_W = "/native/service/heartbeat/warning-timeout"
P_X = "/native/process/cpu/threshold/type/interrupt/rising/cpu-range/cpu-range"
P_Y = "/native/process/cpu/threshold/type/total/rising/cpu-range/interval/cpu-range/falling/cpu-range/interval"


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


A = "The archive logging size"
B = "The archive maximum"
C = "The archive time-period"
D = "The exception crashinfo buffersize"
E = "The exception crashinfo files"
F = "The memory chunk threshold"
G = "The memory low-watermark IO"
H = "The memory low-watermark processor"
I = "The memory reserve memory-range"
J = "The memory history table"
K = "The process cpu history"
L = "The process entry-range"
M = "The process entry size"
N = "The scheduler interrupt-time"
O = "The scheduler process-time"
Pp = "The scheduler interval"
Q = "The scheduler netinput"
R = "The service counters age"
S = "The service heartbeat fatal-count"
T = "The service heartbeat interrupt-interval"
V = "The service heartbeat transmit-interval"
W = "The service heartbeat warning-timeout"
X = "The process interrupt rising cpu-range"
Y = "The process total falling interval"
PA = "service heartbeat interrupt-max value"
PB = "service heartbeat warning-timeout value"
PC = "memory low-watermark IO value"
PD = "memory low-watermark processor value"


def _rs_profiles87():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P271", "archive+exception standard", [
        _rule("archive logging size must not exceed 500", P_A,
              _capq("P271", 1, A, [1,10,100,499,500,501,750,1000,500,250,500,501,5,501,400], 500)),
        _rule("archive maximum must be at least 5", P_B,
              _floorq("P271", 2, B, [1,2,4,5,6,10,14,5,5,4,5,12,3,6,8], 5)),
        _rule("exception crashinfo buffersize must be a multiple of 32", P_D,
              _multq("P271", 3, D, [32,64,96,128,256,33,50,100,160,224,32,192,65,256,128], 32)),
        _rule("exception crashinfo files must be exactly 16", P_E,
              _exactq("P271", 4, E, [16,1,16,16,15,16,17,32,16,8,16,24,16,16,2], 16)),
    ])
    prof("P272", "memory standard", [
        _rule("memory chunk threshold must not exceed 1000000", P_F,
              _capq("P272", 1, F, [2,100,1000,999999,1000000,1000001,5000000,4294967295,1000000,500000,1000000,1000001,10,1000001,750000], 1000000)),
        _rule("memory low-watermark IO must be at least 100000", P_G,
              _floorq("P272", 2, G, [1,100,1000,99999,100000,100001,1000000,3994575,100000,500000,100000,99999,100000,2000000,50000], 100000)),
        _rule("memory low-watermark processor must be a multiple of 1000", P_H,
              _multq("P272", 3, H, [1000,2000,5000,100000,3994000,1,999,1500,50000,123000,1000,7000,2500,3994575,9000], 1000)),
        _rule("memory history table must be exactly 24", P_J,
              _exactq("P272", 4, J, [24,12,24,24,23,24,25,72,24,18,24,48,24,24,13], 24)),
    ])
    prof("P273", "memory+process standard", [
        _rule("memory reserve memory-range must be at least 1000000", P_I,
              _floorq("P273", 1, I, [1,100,1000,999999,1000000,1000001,5000000,4294967295,1000000,500000,1000000,999999,1000000,2000000,50000], 1000000)),
        _rule("process cpu history must not exceed 360", P_K,
              _capq("P273", 2, K, [2,10,60,359,360,361,500,720,360,180,360,361,20,361,240], 360)),
        _rule("process entry-range must be a multiple of 10", P_L,
              _multq("P273", 3, L, [10,20,50,100,90,1,3,15,40,70,10,30,25,99,60], 10)),
        _rule("process entry size must be exactly 3600", P_M,
              _exactq("P273", 4, M, [3600,5,3600,3600,3599,3600,3601,86400,3600,1800,3600,7200,3600,3600,100], 3600)),
    ])
    prof("P274", "scheduler standard", [
        _rule("scheduler interrupt-time must not exceed 30000", P_N,
              _capq("P274", 1, N, [400,1000,5000,29999,30000,30001,45000,60000,30000,15000,30000,30001,500,30001,20000], 30000)),
        _rule("scheduler process-time must be at least 500", P_O,
              _floorq("P274", 2, O, [100,200,499,500,501,2000,4000,500,500,499,500,3000,150,501,1000], 500)),
        _rule("scheduler interval must be a multiple of 1000", P_P,
              _multq("P274", 3, Pp, [1000,2000,5000,100000,2147483000,100,999,1500,50000,123000,1000,7000,2500,2147483647,9000], 1000)),
        _rule("scheduler netinput must be exactly 10000", P_Q,
              _exactq("P274", 4, Q, [10000,100,10000,10000,9999,10000,10001,40000,10000,5000,10000,20000,10000,10000,200], 10000)),
    ])
    prof("P275", "service standard", [
        _rule("service counters age must not exceed 30", P_R,
              _capq("P275", 1, R, [0,1,10,29,30,31,45,60,30,15,30,31,2,31,20], 30)),
        _rule("service heartbeat fatal-count must be at least 10", P_S,
              _floorq("P275", 2, S, [1,2,9,10,11,30,60,10,10,9,10,45,3,11,20], 10)),
        _rule("service heartbeat interrupt-interval must be a multiple of 5", P_T,
              _multq("P275", 3, T, [0,5,10,15,60,1,2,7,20,25,0,30,3,55,40], 5)),
        _rule("service heartbeat transmit-interval must be exactly 15", P_V,
              _exactq("P275", 4, V, [15,1,15,15,14,15,16,30,15,7,15,20,15,15,2], 15)),
    ])
    prof("P276", "mixed relation standard", [
        _rule("the service heartbeat interrupt-max must be below the service heartbeat warning-timeout", [P_U, P_W],
              _pairq("P276", 1, PA, PB,
                     [(0,30),(5,5),(10,5),(3,20),(0,59),(60,5),(15,15),(7,28),(28,7),(2,6),(10,20),(20,10),(4,5),(0,15),(20,45)])),
        _rule("process interrupt rising cpu-range must be at least 50", P_X,
              _floorq("P276", 2, X, [1,10,49,50,51,90,100,50,50,49,50,75,5,51,60], 50)),
        _rule("process total falling interval must be a multiple of 100", P_Y,
              _multq("P276", 3, Y, [100,200,500,1000,86400,5,99,150,5000,12300,100,700,250,86399,900], 100)),
        _rule("archive time-period must be exactly 1440", P_C,
              _exactq("P276", 4, C, [1440,1,1440,1440,1439,1440,1441,525600,1440,720,1440,2880,1440,1440,60], 1440)),
    ])
    return P


def _rs_profiles_holdout():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P277", "holdout standard", [
        _rule("archive logging size must be at least 100", P_A,
              _floorq("P277", 1, A, [1,10,99,100,101,500,1000,100,100,99,100,750,5,101,200], 100)),
        _rule("scheduler interrupt-time must be at least 1000", P_N,
              _floorq("P277", 2, N, [400,500,999,1000,1001,5000,60000,1000,1000,999,1000,30000,450,1001,2000], 1000)),
        _rule("service counters age must be a multiple of 10", P_R,
              _multq("P277", 3, R, [0,10,20,30,60,1,5,15,40,50,0,25,7,60,10], 10)),
        _rule("service heartbeat fatal-count must be exactly 30", P_S,
              _exactq("P277", 4, S, [30,1,30,30,29,30,31,60,30,15,30,45,30,30,5], 30)),
    ])
    prof("P278", "holdout relation standard", [
        _rule("the memory low-watermark IO must be below the memory low-watermark processor", [P_G, P_H],
              _pairq("P278", 1, PC, PD,
                     [(1,2000),(5000,5000),(10000,5000),(3000,20000),(1,3994575),(3994575,1),(15000,15000),(7000,28000),(28000,7000),(2000,3000),(100000,200000),(200000,100000),(4000,4000),(1000,15000),(20000,45000)])),
        _rule("exception crashinfo buffersize must not exceed 128", P_D,
              _capq("P278", 2, D, [32,64,100,127,128,129,200,256,128,96,128,129,40,129,110], 128)),
        _rule("scheduler process-time must be a multiple of 500", P_O,
              _multq("P278", 3, O, [500,1000,1500,2000,4000,100,200,499,501,2500,500,3000,750,3999,3500], 500)),
        _rule("archive maximum must be exactly 7", P_B,
              _exactq("P278", 4, B, [7,1,7,7,6,7,8,14,7,3,7,10,7,7,2], 7)),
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
    if not batch_guard("rs_sys", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = _rs_records(_rs_profiles87(), "V87-RS", "rs87",
                          "template_instance_v87", facts, revs)
    records, n_dedup = dedupe(records, all_prompts(
        exclude=PARTS / "rs_sys.jsonl"))
    assert_train_clean(records, "rs_sys")
    assign_splits(records, quota=24)
    write_part("rs_sys", records)
    return report("rs_sys", {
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
    out = _rs_records(_rs_profiles_holdout(), "V87-HRS", "hrs87",
                      "template_instance_v87_holdout", facts, revs)
    for r in out:
        r["split"] = "held_out_v87"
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
PART_NAMES = ("rs_sys",)


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v87 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v87]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v87 parts")
    train_add = sorted((r for r in all_v87 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v87 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v87_additions.jsonl", train_add),
                        ("dev_v87_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/home/hatch/workspace/goals/small-ai-model-for-networking/hidden_files/v87cov/{out_name}")
        cov_out.parent.mkdir(parents=True, exist_ok=True)
        cmd = [sys.executable, str(HERE / "v3_coverage.py"),
               "--cache", str(V4.COV_CACHE),
               "--files"] + [str(f) for f in files] + \
              ["--out", str(cov_out)]
        subprocess.run(cmd, check=True, capture_output=True,
                       text=True)
        return json.loads(cov_out.read_text())

    base_files = [CORPUS / "train_v3_combined.jsonl"]
    for n in range(4, 87):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before87.json")
    after = coverage(base_files + [CORPUS / "train_v87_additions.jsonl",
                                   CORPUS / "dev_v87_additions.jsonl"],
                     "after87.json")
    addendum = {
        "corpus":  "v87 additions (tranche 85, DEPTH, RS, "
                   "archive + exception + memory + process + scheduler + service profiles P271-P276 only; "
                   "train/dev only; benchmark v1, corpora v1-v86 "
                   "and holdouts v3-v86 frozen, untouched; no new "
                   "combined file — the v3 combined train remains "
                   "the checkpoint)",
        "generator": "gen_corpus_v87.py",
        "plan": "yang-learn/CORPUS_V87_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V87_LOG.md",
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
        "held_out_v87": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v87.jsonl",
            "overlap":  "zero prompts shared with any v1-v87 "
                        "train/dev file, holdout-v3..v86 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v87_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68248,
            "before_v87_raw": before["covered_strict_count"],
            "before_v87_normalized":
                before["covered_strict_normalized"],
            "with_v87_additions_raw": after["covered_strict_count"],
            "with_v87_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note":  "not computed in this build (same as v4-v86): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "RS verdicts via in-generator declarative "
                      "predicates over pyang facts (v3-v5, v23, "
                      "v25, v27, v29, v31, v33, v44, v46, v62, v64, "
                      "v66, v68, v70, v73, v75, v77, v79, v81, v83, v85 method); every batch independently "
                      "verified by fresh checker code "
                      "(verify_v87_rs.py, verify_v87_holdout.py) "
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
            "Cisco-IOS-XE-track (v78), and the three direct radius-server leaves fail as plain members of their own container (v80), and the five snmp pimstdmib period leaves fail on the Cisco-IOS-XE-multicast:pimstdmib member (v84), and all 19 buffers candidates fail (v86). Extending the library requires "
            "re-validating all prior verdicts and was NOT done.",
            "VRF_DEF_MUST: static routes under ip/route/vrf "
            "require a full /native/vrf definition subtree to "
            "satisfy a cross-tree must; VRF route variants remain "
            "out of IV/SR/TE scope.",
            "NO_RENDERER: no deterministic CLI renderer exists "
            "for the new families, so PV was skipped for them."]}
    (CORPUS / "manifest_v87_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v87": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "rs_sys": gen_rs}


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
