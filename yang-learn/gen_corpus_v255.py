#!/usr/bin/env python3
"""Corpus v255 generator — DEPTH tranche 252 (RS, LISP
isis profiles).

Plan: yang-learn/CORPUS_V255_PLAN.md. Corpus v1–v254 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v255/*.jsonl,
corpus/holdout_v255.jsonl, corpus/train_v255_additions.jsonl,
corpus/dev_v255_additions.jsonl, corpus/manifest_v255_addendum.json.

RS method is v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44/v46/v48/v50/v54/
v56/v58/v60/v62/v64/v66/v68/v70/v73/v75/v77/v79/v81/v83/v85/v87/v89/
v91/v94/v96/v99/v101/v103/v105/v107/v109/v111/v113/v115/v117/v119/
v121/v123/v125/v127/v129/v131/v133/v135/v137/v139/v141/v143/v145/v147/
v149/v151/v153/v155/v157/v159/v161/v163/v165/v167/v169/v171/v173/v175/
v177/v179-v253's, unchanged:
hand-authored deployment profiles (P927–P932 train, P933/P934
holdout) embedded in the prompt; each rule is a declarative
predicate over LISP isis leaves whose base facts
come ONLY from pyang (wide load, via gen_corpus_v4.wide_facts /
the v254 classes() table). Source modules are resolved through
the transparent-to-full path index with a src_modules_any
fallback (the v45 _src_for pattern). Profile verdicts are
computed by the in-generator predicates and re-evaluated
independently by verify_v255_rs.py / verify_v255_holdout.py
(fresh code that parses the rule text and tested value(s) back
out of each prompt). Holdout-v255 (P933/P934) is generated
BEFORE the train part and its profile ids never appear in
train/dev (asserted). Every profile targets at least four
DISTINCT leaves (the v23 P32 collision lesson). Supply note
(plan section 1): the v254 in-scope GO set carries 24 range
classes; this tranche RS-targets all 24 leaf-disjointly (the
v247/v251 pattern); the 18 enumeration classes are NOT RS
targets, the 22 NO-GO classes of the v252 probe stay excluded,
and the 3 deferred ipv6-subtree GO classes keep their deferred
status; disclosed in the plan.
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
PARTS = CORPUS / "parts_v255"
HOLDOUT_FILE = CORPUS / "holdout_v255.jsonl"

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v255_" not in p.name and p.name != "holdout_v255.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v255":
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
    """Holdout profiles P933/P934 never appear in train/dev."""
    for r in records:
        blob = r["prompt"] + r["completion"]
        for pid in ("P933", "P934"):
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


# ------------------------------------------------- v254 paths
# The 24 RS-targeted range leaves (plan section 1) — the whole
# v254 in-scope range supply, transparent paths verbatim from
# the v254 classes() table (re-derived 2026-12-13: exactly 42
# classes, 24 range / 18 enumeration, matching the v254 section 1
# counts). Prompt nouns are digit-free (the ipv6 subtree is
# spelled "IP version six") so verifier number extraction sees
# only the tested value(s).
DI = "/native/interface/LISP/isis"
P_A = DI + "/delay/normalize/interval"
P_B = DI + "/delay/normalize/offset"
P_C = DI + "/fast-reroute/ti-lfa/protection/fast-reroute-tilfa-list/maximum-metric"
P_D = DI + "/fast-reroute/ti-lfa/protection/fast-reroute-tilfa-list/ti-lfa-maximum-metric"
P_E = DI + "/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/downstream"
P_F = DI + "/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/linecard-disjoint"
P_G = DI + "/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/lowest-backup-path-metric"
P_H = DI + "/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/node-protecting"
P_I = DI + "/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/primary-path"
P_J = DI + "/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/secondary-path"
P_K = DI + "/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/srlg-disjoint"
P_L = DI + "/hello-multiplier-lan/hello-multiplier/value"
P_M = DI + "/ipv6/fast-reroute/ti-lfa/protection/fast-reroute-tilfa-list/maximum-metric"
P_N = DI + "/ipv6/fast-reroute/ti-lfa/protection/fast-reroute-tilfa-list/ti-lfa-maximum-metric"
P_O = DI + "/ipv6/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/downstream"
P_P = DI + "/ipv6/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/linecard-disjoint"
P_Q = DI + "/ipv6/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/lowest-backup-path-metric"
P_R = DI + "/ipv6/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/node-protecting"
P_S = DI + "/ipv6/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/primary-path"
P_T = DI + "/ipv6/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/secondary-path"
P_U = DI + "/ipv6/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/srlg-disjoint"
P_V = DI + "/ipv6/tag"
P_W = DI + "/priority/priority-list/value"
P_X = DI + "/remote-psnp-delay/number"

A = "The IS-IS delay normalize interval"
B = "The IS-IS delay normalize offset"
C = "The IS-IS fast-reroute TI-LFA protection maximum-metric"
D = "The IS-IS fast-reroute TI-LFA maximum-metric"
E = "The IS-IS fast-reroute tie-break downstream"
F = "The IS-IS fast-reroute tie-break linecard-disjoint"
G = "The IS-IS fast-reroute tie-break lowest-backup-path-metric"
H = "The IS-IS fast-reroute tie-break node-protecting"
I = "The IS-IS fast-reroute tie-break primary-path"
J = "The IS-IS fast-reroute tie-break secondary-path"
K = "The IS-IS fast-reroute tie-break srlg-disjoint"
L = "The IS-IS hello-multiplier value"
M = "The IS-IS IP version six fast-reroute TI-LFA protection maximum-metric"
N = "The IS-IS IP version six fast-reroute TI-LFA maximum-metric"
O = "The IS-IS IP version six fast-reroute tie-break downstream"
P = "The IS-IS IP version six fast-reroute tie-break linecard-disjoint"
Q = "The IS-IS IP version six fast-reroute tie-break lowest-backup-path-metric"
R = "The IS-IS IP version six fast-reroute tie-break node-protecting"
S = "The IS-IS IP version six fast-reroute tie-break primary-path"
T = "The IS-IS IP version six fast-reroute tie-break secondary-path"
U = "The IS-IS IP version six fast-reroute tie-break srlg-disjoint"
V = "The IS-IS IP version six tag"
W = "The IS-IS priority value"
X = "The IS-IS remote PSNP delay number"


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


def _rs_profiles255():
    PROFS = []
    def prof(pid, title, rules):
        PROFS.append({"pid": pid, "title": title, "rules": rules})
    prof("P927", "LISP isis delay standard", [
        _rule("IS-IS delay normalize interval must not exceed 1000000", P_A,
              _capq("P927", 1, A, [1,10,100,999999,1000000,1000001,5000000,16777215,1000000,500000,1000000,1000001,2,1000001,750000], 1000000)),
        _rule("IS-IS delay normalize offset must be at least 100", P_B,
              _floorq("P927", 2, B, [1,2,99,100,101,1000,16777215,100,100,99,100,5000,3,101,500], 100)),
        _rule("IS-IS fast-reroute TI-LFA protection maximum-metric must be a multiple of 5", P_C,
              _multq("P927", 3, C, [5,10,100,1000,10000,1,99,123,1000,5005,5,200,77,4294967295,900], 5)),
        _rule("IS-IS fast-reroute TI-LFA maximum-metric must be exactly 1000", P_D,
              _exactq("P927", 4, D, [1000,1,1000,1000,999,1000,1001,4294967295,1000,500,1000,2000,1000,1000,2], 1000)),
    ])
    prof("P928", "LISP isis tie-break standard", [
        _rule("IS-IS fast-reroute tie-break downstream must not exceed 200", P_E,
              _capq("P928", 1, E, [1,10,100,199,200,201,250,255,200,150,200,201,2,201,175], 200)),
        _rule("IS-IS fast-reroute tie-break linecard-disjoint must be at least 100", P_F,
              _floorq("P928", 2, F, [1,2,99,100,101,200,255,100,100,99,100,150,3,101,120], 100)),
        _rule("IS-IS fast-reroute tie-break lowest-backup-path-metric must be a multiple of 5", P_G,
              _multq("P928", 3, G, [5,10,100,150,200,1,99,123,100,255,5,200,77,250,90], 5)),
        _rule("IS-IS fast-reroute tie-break node-protecting must be exactly 100", P_H,
              _exactq("P928", 4, H, [100,1,100,100,99,100,101,255,100,50,100,200,100,100,2], 100)),
    ])
    prof("P929", "LISP isis tie-break path standard", [
        _rule("IS-IS fast-reroute tie-break primary-path must not exceed 200", P_I,
              _capq("P929", 1, I, [1,10,100,199,200,201,250,255,200,150,200,201,2,201,175], 200)),
        _rule("IS-IS fast-reroute tie-break secondary-path must be at least 50", P_J,
              _floorq("P929", 2, J, [1,10,49,50,51,100,255,50,50,49,50,200,2,51,75], 50)),
        _rule("IS-IS fast-reroute tie-break srlg-disjoint must be a multiple of 10", P_K,
              _multq("P929", 3, K, [10,20,100,200,250,3,99,123,200,105,10,150,77,250,90], 10)),
        _rule("IS-IS hello-multiplier value must be exactly 500", P_L,
              _exactq("P929", 4, L, [500,3,500,500,499,500,501,1000,500,250,500,750,500,500,4], 500)),
    ])
    prof("P930", "LISP isis six ti-lfa standard", [
        _rule("IS-IS IP version six fast-reroute TI-LFA protection maximum-metric must not exceed 2000000", P_M,
              _capq("P930", 1, M, [1,100,1000,1999999,2000000,2000001,5000000,4294967295,2000000,1000000,2000000,2000001,2,2000001,1500000], 2000000)),
        _rule("IS-IS IP version six fast-reroute TI-LFA maximum-metric must be at least 1000", P_N,
              _floorq("P930", 2, N, [1,100,999,1000,1001,5000,4294967295,1000,1000,999,1000,10000,2,1001,2000], 1000)),
        _rule("IS-IS IP version six fast-reroute tie-break downstream must be a multiple of 5", P_O,
              _multq("P930", 3, O, [5,10,100,150,200,1,99,123,100,255,5,200,77,250,90], 5)),
        _rule("IS-IS IP version six fast-reroute tie-break linecard-disjoint must be exactly 100", P_P,
              _exactq("P930", 4, P, [100,1,100,100,99,100,101,255,100,50,100,200,100,100,2], 100)),
    ])
    prof("P931", "LISP isis six tie-break standard", [
        _rule("IS-IS IP version six fast-reroute tie-break lowest-backup-path-metric must not exceed 200", P_Q,
              _capq("P931", 1, Q, [1,10,100,199,200,201,250,255,200,150,200,201,2,201,175], 200)),
        _rule("IS-IS IP version six fast-reroute tie-break node-protecting must be at least 100", P_R,
              _floorq("P931", 2, R, [1,2,99,100,101,200,255,100,100,99,100,150,3,101,120], 100)),
        _rule("IS-IS IP version six fast-reroute tie-break primary-path must be a multiple of 10", P_S,
              _multq("P931", 3, S, [10,20,100,200,250,3,99,123,200,105,10,150,77,250,90], 10)),
        _rule("IS-IS IP version six fast-reroute tie-break secondary-path must be exactly 50", P_T,
              _exactq("P931", 4, T, [50,1,50,50,49,50,51,255,50,25,50,100,50,50,2], 50)),
    ])
    prof("P932", "LISP isis misc standard", [
        _rule("IS-IS IP version six fast-reroute tie-break srlg-disjoint must not exceed 150", P_U,
              _capq("P932", 1, U, [1,10,100,149,150,151,200,255,150,75,150,151,2,151,125], 150)),
        _rule("IS-IS IP version six tag must be at least 100000", P_V,
              _floorq("P932", 2, V, [1,100,99999,100000,100001,500000,4294967295,100000,100000,99999,100000,1000000,2,100001,500000], 100000)),
        _rule("IS-IS priority value must be a multiple of 5", P_W,
              _multq("P932", 3, W, [0,5,100,50,120,1,99,123,100,105,5,20,77,125,90], 5)),
        _rule("IS-IS remote PSNP delay number must be exactly 1000", P_X,
              _exactq("P932", 4, X, [1000,1,1000,1000,999,1000,1001,10000,1000,500,1000,2000,1000,1000,2], 1000)),
    ])
    return PROFS


def _rs_profiles_holdout255():
    PROFS = []
    def prof(pid, title, rules):
        PROFS.append({"pid": pid, "title": title, "rules": rules})
    prof("P933", "LISP isis holdout standard", [
        _rule("IS-IS delay normalize interval must be a multiple of 1000", P_A,
              _multq("P933", 1, A, [1000,2000,5000,32000,100000,1,999,1500,30000,12300,1000,7000,2500,63999,9000], 1000)),
        _rule("IS-IS fast-reroute tie-break downstream must be at least 50", P_E,
              _floorq("P933", 2, E, [1,10,49,50,51,100,255,50,50,49,50,200,2,51,75], 50)),
        _rule("IS-IS hello-multiplier value must not exceed 800", P_L,
              _capq("P933", 3, L, [3,100,500,799,800,801,900,1000,800,400,800,801,4,801,600], 800)),
        _rule("IS-IS priority value must be exactly 64", P_W,
              _exactq("P933", 4, W, [64,0,64,64,63,64,65,127,64,32,64,100,64,64,1], 64)),
    ])
    prof("P934", "LISP isis holdout strict standard", [
        _rule("IS-IS fast-reroute TI-LFA protection maximum-metric must be at least 500000", P_C,
              _floorq("P934", 1, C, [1,100,499999,500000,500001,1000000,4294967295,500000,500000,499999,500000,2000000,2,500001,1000000], 500000)),
        _rule("IS-IS IP version six tag must be a multiple of 100", P_V,
              _multq("P934", 2, V, [100,200,1000,10000,25500,1,999,1500,30000,12300,100,700,2500,65499,9000], 100)),
        _rule("IS-IS remote PSNP delay number must not exceed 5000", P_X,
              _capq("P934", 3, X, [1,100,1000,4999,5000,5001,9000,10000,5000,2500,5000,5001,2,5001,4000], 5000)),
        _rule("IS-IS fast-reroute tie-break primary-path must be exactly 200", P_I,
              _exactq("P934", 4, I, [200,1,200,200,199,200,201,255,200,100,200,250,200,200,2], 200)),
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
    if not batch_guard("rs_lispisis", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = _rs_records(_rs_profiles255(), "V255-RS", "rs255",
                          "template_instance_v255", facts, revs)
    records, n_dedup = dedupe(records, all_prompts(
        exclude=PARTS / "rs_lispisis.jsonl"))
    assert_train_clean(records, "rs_lispisis")
    assign_splits(records, quota=24)
    write_part("rs_lispisis", records)
    return report("rs_lispisis", {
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
    out = _rs_records(_rs_profiles_holdout255(), "V255-HRS", "hrs255",
                      "template_instance_v255_holdout", facts, revs)
    for r in out:
        r["split"] = "held_out_v255"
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
PART_NAMES = ("rs_lispisis",)


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v255 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v255]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v255 parts")
    train_add = sorted((r for r in all_v255 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v255 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v255_additions.jsonl", train_add),
                        ("dev_v255_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/home/hatch/workspace/goals/small-ai-model-for-networking/hidden_files/v255cov/{out_name}")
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
    # v235 added no files (probe-stopped tranche); v236-v254 follow
    for n in range(93, 235):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    for n in range(236, 255):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before255.json")
    after = coverage(base_files + [CORPUS / "train_v255_additions.jsonl",
                                   CORPUS / "dev_v255_additions.jsonl"],
                     "after255.json")
    addendum = {
        "corpus":  "v255 additions (tranche 252, DEPTH, RS, "
                   "LISP isis profiles P927-P932 only; "
                   "train/dev only; benchmark v1, corpora v1-v254 "
                   "and holdouts v3-v254 frozen, untouched; no new "
                   "combined file — the v3 combined train remains "
                   "the checkpoint)",
        "generator": "gen_corpus_v255.py",
        "plan": "yang-learn/CORPUS_V255_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V255_LOG.md",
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
        "held_out_v255": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v255.jsonl",
            "overlap":  "zero prompts shared with any v1-v255 "
                        "train/dev file, holdout-v3..v254 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v255_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68250,
            "before_v255_raw": before["covered_strict_count"],
            "before_v255_normalized":
                before["covered_strict_normalized"],
            "with_v255_additions_raw": after["covered_strict_count"],
            "with_v255_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note":  "not computed in this build (same as v4-v254): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "RS verdicts via in-generator declarative "
                      "predicates over pyang facts (v3-v5, v23, "
                      "v25, v27, v29, v31, v33, v44, v46, v62, v64, "
                      "v66, v68, v70, v73, v75, v77, v79, v81, v83, v85, v87, v89, v91, v94, v96, v99, v101, v103, v105, v107, v109, v111, v113, v115, v117, v119, v121, v123, v125, v127, v129, v131, v133, v135, v137, v139, v141, v143, v145, v147, v149, v151, v153, v155, v157, v159, v161, v163, v165, v167, v169, v171, v173, v175, v177, v179-v253 method); every batch independently "
                      "verified by fresh checker code "
                      "(verify_v255_rs.py, verify_v255_holdout.py) "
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
            "(v97; repeated in v108/v118/v128/v138/v148/v158/v168), and the 22 NO-GO "
            "LISP classes of the v252 probe were "
            "excluded at plan time. Extending the library requires "
            "re-validating all prior verdicts and was NOT done.",
            "VRF_DEF_MUST: static routes under ip/route/vrf "
            "require a full /native/vrf definition subtree to "
            "satisfy a cross-tree must; VRF route variants remain "
            "out of IV/SR/TE scope.",
            "PCS_PARENT_MUST: Port-channel-subinterface ground "
            "stays blocked under the chain-only method (v235).",
            "NO_RENDERER: no deterministic CLI renderer exists "
            "for the new families, so PV was skipped for them."]}
    (CORPUS / "manifest_v255_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v255": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "rs_lispisis": gen_rs}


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
