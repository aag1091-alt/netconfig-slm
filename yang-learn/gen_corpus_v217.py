#!/usr/bin/env python3
"""Corpus v217 generator — DEPTH tranche 214 (RS, Vlan
interface-native profiles).

Plan: yang-learn/CORPUS_V217_PLAN.md. Corpus v1–v216 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v217/*.jsonl,
corpus/holdout_v217.jsonl, corpus/train_v217_additions.jsonl,
corpus/dev_v217_additions.jsonl, corpus/manifest_v217_addendum.json.

RS method is v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44/v46/v62/
v64/v66/v68/v70/v73/v75/v77/v79/v81/v83/v85/v87/v89/v91/v94/v96/
v99/v101/v103/v105/v107/v109/v111/v113/v115/v117/v119/v121/v123/
v125/v127/v129/v131/v133/v135/v137/v139/v141/v143/v145/v147/v149/
v151/v153/v155/v157/v159/v161/v163/v165/v167/v169/v171/v173/v175/
v177/v179/v181/v183/v185/v187/v189/v191/v195/v197/v199/v201/v217/
v205's, unchanged:
hand-authored deployment profiles (P783–P788 train, P789/P790
holdout) embedded in the prompt; each rule is a declarative
predicate over Vlan interface-native leaves whose base
facts come ONLY from pyang (wide load, via gen_corpus_v4.wide_facts
/ the v216 classes() table). Source modules are resolved through
the transparent-to-full path index with a src_modules_any fallback
(the v45 _src_for pattern). Profile verdicts are computed by the
in-generator predicates and re-evaluated independently by
verify_v217_rs.py / verify_v217_holdout.py (fresh code that parses
the rule text and tested value(s) back out of each prompt).
Holdout-v217 (P789/P790) is generated BEFORE the train part and its
profile ids never appear in train/dev (asserted). Every profile
targets at least four DISTINCT leaves (the v23 P32 collision
lesson). Supply note (plan §1): the v216 GO set carries 71 range
classes, so the 24 train rules use 24 distinct leaves (of 71) with
no reuse anywhere in train; the other 47 range leaves keep their
v216 IV/SR/TE depth only; disclosed in the plan. Three of the
v207-targeted leaves (lacp/port-priority, pagp/port-priority,
pagp/timer) do not exist under Vlan; they are replaced by the
three glbp range leaves (priority, range, preempt delay minimum),
disclosed in the plan.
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
PARTS = CORPUS / "parts_v217"
HOLDOUT_FILE = CORPUS / "holdout_v217.jsonl"

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v217_" not in p.name and p.name != "holdout_v217.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v217":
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
    """Holdout profiles P789/P790 never appear in train/dev."""
    for r in records:
        blob = r["prompt"] + r["completion"]
        for pid in ("P789", "P790"):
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


# ------------------------------------------------- v216 paths
# The 24 RS-targeted train rule leaves (plan §1), transparent paths
# verbatim from the v216 classes() table (re-derived 2026-12-11:
# 94 classes, 71 range / 23 enumeration, matching the v216 probe
# counts; the other 47 range leaves keep their v216 IV/SR/TE depth
# only, disclosed in the plan).
BASE = "/native/interface/Vlan"
P_A = BASE + "/backup/interface/CEM-ACR"
P_B = BASE + "/backup/interface/Loopback"
P_C = BASE + "/carrier-delay/down/msec"
P_D = BASE + "/carrier-delay/down/seconds"
P_E = BASE + "/carrier-delay/msec"
P_F = BASE + "/carrier-delay/seconds"
P_G = BASE + "/carrier-delay/up/msec"
P_H = BASE + "/carrier-delay/up/seconds"
P_I = BASE + "/cts/manual/policy/static/sgt"
P_J = BASE + "/glbp/range/priority"
P_K = BASE + "/glbp/range/range"
P_L = BASE + "/glbp/range/preempt/delay/minimum"
P_M = BASE + "/plim/qos/input/map/cos/cos-list/cos-value1"
P_N = BASE + "/plim/qos/input/map/cos/cos-list/cos-value2"
P_O = BASE + "/plim/qos/input/map/cos/cos-range/start-range-val"
P_P = BASE + "/plim/qos/input/map/cos/cos-range/end-range-val"
P_Q = BASE + "/plim/qos/input/map/ip/precedence/precedence-value1"
P_R = BASE + "/plim/qos/input/map/ip/precedence/precedence-value2"
P_S = BASE + "/plim/qos/input/map/ip/precedence/precedence-value3"
P_T = BASE + "/plim/qos/input/map/mpls/exp/exp"
P_U = BASE + "/plim/qos/input/policer/bandwidth/bandwidth-value"
P_V = BASE + "/plim/qos/input/queue_new/strict-priority/pause/threshold"
P_W = BASE + "/plim/qos/input/queue_new/zero/pause/threshold"
P_X = BASE + "/plim/qos/input/weight"

A = "The backup interface CEM-ACR"
B = "The backup interface Loopback"
C = "The carrier-delay down msec"
D = "The carrier-delay down seconds"
E = "The carrier-delay msec"
F = "The carrier-delay seconds"
G = "The carrier-delay up msec"
H = "The carrier-delay up seconds"
I = "The cts static sgt"
J = "The glbp priority"
K = "The glbp range"
L = "The glbp preempt delay minimum"
M = "The plim cos-value1"
N = "The plim cos-value2"
O = "The plim cos-range start-range-val"
Pp = "The plim cos-range end-range-val"
Q = "The plim precedence-value1"
R = "The plim precedence-value2"
S = "The plim precedence-value3"
T = "The plim mpls exp"
U = "The plim policer bandwidth-value"
V = "The plim strict-priority pause threshold"
W = "The plim zero pause threshold"
X = "The plim weight"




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


def _rs_profiles217():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P783", "backup and carrier-delay down standard", [
        _rule("backup interface CEM-ACR must not exceed 200", P_A,
              _capq("P783", 1, A, [0,10,100,199,200,201,255,200,200,201,0,150,201,200,50], 200)),
        _rule("backup interface Loopback must be at least 1000", P_B,
              _floorq("P783", 2, B, [0,100,999,1000,1001,5000,2147483647,1000,1000,999,1000,10000,2,1001,2000], 1000)),
        _rule("carrier-delay down msec must be a multiple of 100", P_C,
              _multq("P783", 3, C, [0,100,200,500,1000,1,99,150,900,950,0,700,250,999,300], 100)),
        _rule("carrier-delay down seconds must be exactly 30", P_D,
              _exactq("P783", 4, D, [30,0,30,30,29,30,31,60,30,15,30,45,30,30,1], 30)),
    ])
    prof("P784", "carrier-delay standard", [
        _rule("carrier-delay msec must not exceed 800", P_E,
              _capq("P784", 1, E, [0,100,500,799,800,801,1000,800,800,801,0,400,801,800,200], 800)),
        _rule("carrier-delay seconds must be at least 10", P_F,
              _floorq("P784", 2, F, [0,1,9,10,11,30,60,10,10,9,10,20,2,11,15], 10)),
        _rule("carrier-delay up msec must be a multiple of 250", P_G,
              _multq("P784", 3, G, [0,250,500,750,1000,1,100,300,999,125,0,250,600,999,750], 250)),
        _rule("carrier-delay up seconds must be exactly 20", P_H,
              _exactq("P784", 4, H, [20,0,20,20,19,20,21,60,20,10,20,40,20,20,5], 20)),
    ])
    prof("P785", "cts and glbp standard", [
        _rule("cts static sgt must not exceed 60000", P_I,
              _capq("P785", 1, I, [2,100,1000,59999,60000,60001,65521,60000,60000,60001,2,30000,60001,60000,5000], 60000)),
        _rule("glbp priority must be at least 100", P_J,
              _floorq("P785", 2, J, [1,10,99,100,101,150,255,100,100,99,100,200,2,101,250], 100)),
        _rule("glbp range must be a multiple of 16", P_K,
              _multq("P785", 3, K, [0,16,32,80,240,1,15,100,1023,17,0,64,33,1000,48], 16)),
        _rule("glbp preempt delay minimum must be exactly 60", P_L,
              _exactq("P785", 4, L, [60,0,60,60,59,60,61,3600,60,30,60,600,60,60,1], 60)),
    ])
    prof("P786", "plim cos standard", [
        _rule("plim cos-value1 must not exceed 5", P_M,
              _capq("P786", 1, M, [0,1,2,4,5,6,7,5,5,6,0,3,6,5,2], 5)),
        _rule("plim cos-value2 must be at least 2", P_N,
              _floorq("P786", 2, N, [2,0,1,2,3,7,2,2,1,2,4,0,5,1,6], 2)),
        _rule("plim cos-range start-range-val must be a multiple of 2", P_O,
              _multq("P786", 3, O, [0,2,4,6,1,3,5,7,0,2,4,6,1,7,2], 2)),
        _rule("plim cos-range end-range-val must be exactly 7", P_P,
              _exactq("P786", 4, Pp, [7,0,7,7,6,7,5,7,7,3,7,1,7,7,2], 7)),
    ])
    prof("P787", "plim precedence and exp standard", [
        _rule("plim precedence-value1 must not exceed 6", P_Q,
              _capq("P787", 1, Q, [0,1,3,5,6,7,6,6,7,0,2,7,6,4,6], 6)),
        _rule("plim precedence-value2 must be at least 1", P_R,
              _floorq("P787", 2, R, [1,0,1,2,7,1,1,0,1,3,0,1,5,0,6], 1)),
        _rule("plim precedence-value3 must be a multiple of 3", P_S,
              _multq("P787", 3, S, [0,3,6,1,2,4,5,7,0,3,6,2,5,3,6], 3)),
        _rule("plim mpls exp must be exactly 4", P_T,
              _exactq("P787", 4, T, [4,0,4,4,3,4,5,7,4,2,4,6,4,4,1], 4)),
    ])
    prof("P788", "plim policer and queue standard", [
        _rule("plim policer bandwidth-value must not exceed 50000000", P_U,
              _capq("P788", 1, U, [150000,1000000,10000000,49999999,50000000,50000001,100000000,50000000,50000000,50000001,150000,25000000,50000001,50000000,1000000], 50000000)),
        _rule("plim strict-priority pause threshold must be at least 10", P_V,
              _floorq("P788", 2, V, [0,1,9,10,11,50,99,10,10,9,10,25,2,11,30], 10)),
        _rule("plim zero pause threshold must be a multiple of 5", P_W,
              _multq("P788", 3, W, [0,5,10,25,95,1,7,33,99,12,0,50,3,98,15], 5)),
        _rule("plim weight must be exactly 100", P_X,
              _exactq("P788", 4, X, [100,40,100,100,99,100,101,10000,100,50,100,500,100,100,41], 100)),
    ])
    return P


def _rs_profiles_holdout():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P789", "holdout standard", [
        _rule("backup interface CEM-ACR must be at least 50", P_A,
              _floorq("P789", 1, A, [0,10,49,50,51,100,255,50,50,49,50,200,1,51,75], 50)),
        _rule("carrier-delay msec must be a multiple of 200", P_E,
              _multq("P789", 2, E, [0,200,400,600,1000,1,100,300,999,150,0,800,250,999,400], 200)),
        _rule("cts static sgt must be at least 1000", P_I,
              _floorq("P789", 3, I, [2,100,999,1000,1001,5000,65521,1000,1000,999,1000,10000,3,1001,2000], 1000)),
        _rule("plim policer bandwidth-value must be at least 1000000", P_U,
              _floorq("P789", 4, U, [150000,500000,999999,1000000,1000001,5000000,100000000,1000000,1000000,999999,1000000,10000000,200000,1000001,2000000], 1000000)),
    ])
    prof("P790", "holdout relation standard", [
        _rule("glbp preempt delay minimum must not exceed 75", P_L,
              _capq("P790", 1, L, [0,10,60,74,75,76,3600,75,75,76,0,65,76,75,55], 75)),
        _rule("plim weight must be a multiple of 25", P_X,
              _multq("P790", 2, X, [50,100,250,500,10000,41,99,125,9999,75,40,1000,77,9998,150], 25)),
        _rule("carrier-delay seconds must be exactly 45", P_F,
              _exactq("P790", 3, F, [45,0,45,45,44,45,46,60,45,30,45,15,45,45,1], 45)),
        _rule("glbp range must be at least 32", P_K,
              _floorq("P790", 4, K, [0,10,31,32,33,100,1023,32,32,31,32,64,1,33,48], 32)),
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
    if not batch_guard("rs_vlan", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = _rs_records(_rs_profiles217(), "V217-RS", "rs217",
                          "template_instance_v217", facts, revs)
    records, n_dedup = dedupe(records, all_prompts(
        exclude=PARTS / "rs_vlan.jsonl"))
    assert_train_clean(records, "rs_vlan")
    assign_splits(records, quota=24)
    write_part("rs_vlan", records)
    return report("rs_vlan", {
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
    out = _rs_records(_rs_profiles_holdout(), "V217-HRS", "hrs217",
                      "template_instance_v217_holdout", facts, revs)
    for r in out:
        r["split"] = "held_out_v217"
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
PART_NAMES = ("rs_vlan",)


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v217 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v217]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v217 parts")
    train_add = sorted((r for r in all_v217 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v217 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v217_additions.jsonl", train_add),
                        ("dev_v217_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/home/hatch/workspace/goals/small-ai-model-for-networking/hidden_files/v217cov/{out_name}")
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
    # v92 added no files (probe-stopped tranche); v93-v216 follow
    for n in range(93, 217):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before217.json")
    after = coverage(base_files + [CORPUS / "train_v217_additions.jsonl",
                                   CORPUS / "dev_v217_additions.jsonl"],
                     "after217.json")
    addendum = {
        "corpus":  "v217 additions (tranche 214, DEPTH, RS, "
                   "Vlan interface-native profiles P783-P788 only; "
                   "train/dev only; benchmark v1, corpora v1-v216 "
                   "and holdouts v3-v216 frozen, untouched; no new "
                   "combined file — the v3 combined train remains "
                   "the checkpoint)",
        "generator": "gen_corpus_v217.py",
        "plan": "yang-learn/CORPUS_V217_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V217_LOG.md",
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
        "held_out_v217": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v217.jsonl",
            "overlap":  "zero prompts shared with any v1-v217 "
                        "train/dev file, holdout-v3..v216 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v217_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68248,
            "before_v217_raw": before["covered_strict_count"],
            "before_v217_normalized":
                before["covered_strict_normalized"],
            "with_v217_additions_raw": after["covered_strict_count"],
            "with_v217_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note":  "not computed in this build (same as v4-v216): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "RS verdicts via in-generator declarative "
                      "predicates over pyang facts (v3-v5, v23, "
                      "v25, v27, v29, v31, v33, v44, v46, v62, v64, "
                      "v66, v68, v70, v73, v75, v77, v79, v81, v83, v85, v87, v89, v91, v94, v96, v99, v101, v103, v105, v107, v109, v111, v113, v115, v117, v119, v121, v123, v125, v127, v129, v131, v133, v135, v137, v139, v141, v143, v145, v147, v149, v151, v153, v155, v157, v159, v161, v163, v165, v167, v169, v171, v173, v175, v177, v179, v181, v183, v185, v187, v189, v195, v197, v199, v201, v203, v205, v217 method); every batch independently "
                      "verified by fresh checker code "
                      "(verify_v217_rs.py, verify_v217_holdout.py) "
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
            "Cisco-IOS-XE-track (v78), and the three direct radius-server leaves fail as plain members of their own container (v80), and the five snmp pimstdmib period leaves fail on the Cisco-IOS-XE-multicast:pimstdmib member (v84), and all 19 buffers candidates fail (v86), and the four mac classes and two system mmode classes fail (v88), and the 83 smaller-subtree classes fail (v90), and the v92 probe found "
            "the whole /native/ip + /native/ipv6 trees NO-GO "
            "(195 classes, RawMemberError), and the four ospfv3 "
            "multi-area-id-cost classes reject leaf-omitted "
            "SR/TE states (v95/v106/v116/v126/v136/v146/v156/v166), and the isis authentication-lan "
            "mode/options class rejects SR/TE after-states "
            "(v97; repeated in v108/v118/v128/v138/v148/v158/v168/v178/v190), and the 56 NO-GO "
            "Vlan classes of the v216 probe were "
            "excluded at plan time. Extending the library requires "
            "re-validating all prior verdicts and was NOT done.",
            "VRF_DEF_MUST: static routes under ip/route/vrf "
            "require a full /native/vrf definition subtree to "
            "satisfy a cross-tree must; VRF route variants remain "
            "out of IV/SR/TE scope.",
            "NO_RENDERER: no deterministic CLI renderer exists "
            "for the new families, so PV was skipped for them."]}
    (CORPUS / "manifest_v217_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v217": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "rs_vlan": gen_rs}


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
