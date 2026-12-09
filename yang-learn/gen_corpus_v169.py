#!/usr/bin/env python3
"""Corpus v169 generator — DEPTH tranche 166 (RS, isis-under-AppGigabitEthernet profiles).

Plan: yang-learn/CORPUS_V169_PLAN.md. Corpus v1–v168 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v169/*.jsonl,
corpus/holdout_v169.jsonl, corpus/train_v169_additions.jsonl,
corpus/dev_v169_additions.jsonl, corpus/manifest_v169_addendum.json.

RS method is v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44/v46/v62/
v64/v66/v68/v70/v73/v75/v77/v79/v81/v83/v85/v87/v89/v91/v94/v96/
v99/v101/v103/v105/v107/v109/v111/v113/v115/v117/v119/v121/v123/v125/v127/v129/v131/v133/v135/v137/v139/v141/v143/v145/v147/v149/v151/v153/v155/v157/v159/v161/v163/v165/v167's, unchanged:
hand-authored deployment profiles (P591–P596 train, P597/P598
holdout) embedded in the prompt; each rule is a declarative
predicate over isis-under-AppGigabitEthernet leaves whose base facts come ONLY
from pyang (wide load, via gen_corpus_v4.wide_facts / the v168 classes() table). Source modules
are resolved through the transparent-to-full path index with a
src_modules_any fallback (the v45 _src_for pattern). Profile
verdicts are computed by the in-generator predicates and
re-evaluated independently by verify_v169_rs.py /
verify_v169_holdout.py (fresh code that parses the rule text and
tested value(s) back out of each prompt). Holdout-v169 (P597/P598)
is generated BEFORE the train part and its profile ids never
appear in train/dev (asserted). Every profile targets at least
four DISTINCT leaves (the v23 P32 collision lesson). Supply note
(plan §1): the v168 GO set carries 24 range classes, so the 24
train rules use 24 distinct leaves with no reuse anywhere in
train; disclosed in the plan.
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
PARTS = CORPUS / "parts_v169"
HOLDOUT_FILE = CORPUS / "holdout_v169.jsonl"

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v169_" not in p.name and p.name != "holdout_v169.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v169":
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
    """Holdout profiles P597/P598 never appear in train/dev."""
    for r in records:
        blob = r["prompt"] + r["completion"]
        for pid in ("P597", "P598"):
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


# ------------------------------------------------- v168 paths
# The 24 train rule leaves (plan §1), transparent paths verbatim
# from the v168 classes() table (re-derived 2026-12-08: 42 classes,
# 24 range / 18 enumeration, matching the v164 probe counts).
TB = "/native/interface/AppGigabitEthernet/isis/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping"
TT = "/native/interface/AppGigabitEthernet/isis/fast-reroute/ti-lfa/protection/fast-reroute-tilfa-list"
ITB = "/native/interface/AppGigabitEthernet/isis/ipv6/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping"
ITT = "/native/interface/AppGigabitEthernet/isis/ipv6/fast-reroute/ti-lfa/protection/fast-reroute-tilfa-list"
P_A = "/native/interface/AppGigabitEthernet/isis/delay/normalize/interval"
P_B = "/native/interface/AppGigabitEthernet/isis/delay/normalize/offset"
P_C = TT + "/maximum-metric"
P_D = TT + "/ti-lfa-maximum-metric"
P_E = TB + "/downstream"
P_F = TB + "/linecard-disjoint"
P_G = TB + "/lowest-backup-path-metric"
P_H = TB + "/node-protecting"
P_I = TB + "/primary-path"
P_J = TB + "/secondary-path"
P_K = TB + "/srlg-disjoint"
P_L = ITT + "/maximum-metric"
P_M = ITT + "/ti-lfa-maximum-metric"
P_N = ITB + "/downstream"
P_O = ITB + "/linecard-disjoint"
P_P = ITB + "/lowest-backup-path-metric"
P_Q = ITB + "/node-protecting"
P_R = ITB + "/primary-path"
P_S = ITB + "/secondary-path"
P_T = ITB + "/srlg-disjoint"
P_U = "/native/interface/AppGigabitEthernet/isis/ipv6/tag"
P_V = "/native/interface/AppGigabitEthernet/isis/isis-lan/hello-multiplier-lan/hello-multiplier/value"
P_W = "/native/interface/AppGigabitEthernet/isis/priority/priority-list/value"
P_X = "/native/interface/AppGigabitEthernet/isis/remote-psnp-delay/number"

A = "The isis delay-normalize interval"
B = "The isis delay-normalize offset"
C = "The isis ti-lfa maximum-metric"
D = "The isis ti-lfa maximum-metric limit"
E = "The isis tie-break downstream priority"
F = "The isis tie-break linecard-disjoint priority"
G = "The isis tie-break lowest-backup-path-metric priority"
H = "The isis tie-break node-protecting priority"
I = "The isis tie-break primary-path priority"
J = "The isis tie-break secondary-path priority"
K = "The isis tie-break srlg-disjoint priority"
L = "The ipv6 isis ti-lfa maximum-metric"
M = "The ipv6 isis ti-lfa maximum-metric limit"
N = "The ipv6 isis tie-break downstream priority"
O = "The ipv6 isis tie-break linecard-disjoint priority"
Pp = "The ipv6 isis tie-break lowest-backup-path-metric priority"
Q = "The ipv6 isis tie-break node-protecting priority"
R = "The ipv6 isis tie-break primary-path priority"
S = "The ipv6 isis tie-break secondary-path priority"
T = "The ipv6 isis tie-break srlg-disjoint priority"
U = "The ipv6 isis tag"
V = "The isis hello-multiplier"
W = "The isis priority value"
X = "The isis remote-psnp-delay"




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


def _rs_profiles169():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P591", "isis delay and hello standard", [
        _rule("isis delay-normalize interval must not exceed 10000000", P_A,
              _capq("P591", 1, A, [1,100,1000,9999999,10000000,10000001,12000000,16777215,10000000,5000000,10000000,10000001,10,10000001,7500000], 10000000)),
        _rule("isis delay-normalize offset must be at least 1000", P_B,
              _floorq("P591", 2, B, [1,100,999,1000,1001,5000,16777215,1000,1000,999,1000,10000,2,1001,2000], 1000)),
        _rule("isis hello-multiplier must be a multiple of 5", P_V,
              _multq("P591", 3, V, [5,10,25,100,1000,3,4,7,500,995,5,20,6,999,30], 5)),
        _rule("isis remote-psnp-delay must be exactly 2000", P_X,
              _exactq("P591", 4, X, [2000,1,2000,2000,1999,2000,2001,10000,2000,1000,2000,5000,2000,2000,2], 2000)),
    ])
    prof("P592", "isis ti-lfa metric standard", [
        _rule("isis ti-lfa maximum-metric must not exceed 2000000000", P_C,
              _capq("P592", 1, C, [1,1000,1000000,1999999999,2000000000,2000000001,3000000000,4294967295,2000000000,1000000000,2000000000,2000000001,10,2000000001,1500000000], 2000000000)),
        _rule("isis ti-lfa maximum-metric limit must be at least 1000000", P_D,
              _floorq("P592", 2, D, [1,1000,999999,1000000,1000001,5000000,4294967295,1000000,1000000,999999,1000000,10000000,2,1000001,2000000], 1000000)),
        _rule("ipv6 isis ti-lfa maximum-metric must be a multiple of 1000000", P_L,
              _multq("P592", 3, L, [1000000,2000000,5000000,1000000000,4000000000,1,999999,1500000,3000000000,123000000,1000000,7000000,2500000,4294000000,9000000], 1000000)),
        _rule("ipv6 isis ti-lfa maximum-metric limit must be exactly 1000000000", P_M,
              _exactq("P592", 4, M, [1000000000,1,1000000000,1000000000,999999999,1000000000,1000000001,4294967295,1000000000,500000000,1000000000,2000000000,1000000000,1000000000,2], 1000000000)),
    ])
    prof("P593", "isis tie-break grouping standard", [
        _rule("isis tie-break downstream priority must not exceed 200", P_E,
              _capq("P593", 1, E, [1,10,100,199,200,201,250,255,200,150,200,201,5,201,175], 200)),
        _rule("isis tie-break linecard-disjoint priority must be at least 10", P_F,
              _floorq("P593", 2, F, [1,2,9,10,11,50,255,10,10,9,10,100,3,11,25], 10)),
        _rule("isis tie-break lowest-backup-path-metric priority must be a multiple of 5", P_G,
              _multq("P593", 3, G, [5,10,25,50,250,1,4,7,100,230,5,20,3,254,90], 5)),
        _rule("isis tie-break node-protecting priority must be exactly 100", P_H,
              _exactq("P593", 4, H, [100,1,100,100,99,100,101,255,100,50,100,200,100,100,2], 100)),
    ])
    prof("P594", "isis tie-break path standard", [
        _rule("isis tie-break primary-path priority must not exceed 250", P_I,
              _capq("P594", 1, I, [1,10,100,249,250,251,255,250,250,251,5,200,251,225,240], 250)),
        _rule("isis tie-break secondary-path priority must be at least 5", P_J,
              _floorq("P594", 2, J, [1,2,4,5,6,10,255,5,5,4,5,30,1,6,15], 5)),
        _rule("isis tie-break srlg-disjoint priority must be a multiple of 10", P_K,
              _multq("P594", 3, K, [10,20,50,100,250,1,9,15,200,230,10,70,25,255,90], 10)),
        _rule("isis priority value must be exactly 64", P_W,
              _exactq("P594", 4, W, [64,0,64,64,63,64,65,127,64,32,64,100,64,64,1], 64)),
    ])
    prof("P595", "isis ipv6 tie-break grouping standard", [
        _rule("ipv6 isis tie-break downstream priority must not exceed 200", P_N,
              _capq("P595", 1, N, [1,20,120,199,200,201,240,255,200,160,200,201,7,201,180], 200)),
        _rule("ipv6 isis tie-break linecard-disjoint priority must be at least 10", P_O,
              _floorq("P595", 2, O, [1,3,9,10,11,60,255,10,10,9,10,110,2,11,30], 10)),
        _rule("ipv6 isis tie-break lowest-backup-path-metric priority must be a multiple of 5", P_P,
              _multq("P595", 3, Pp, [5,15,25,55,250,2,4,8,100,235,5,20,3,253,95], 5)),
        _rule("ipv6 isis tie-break node-protecting priority must be exactly 100", P_Q,
              _exactq("P595", 4, Q, [100,2,100,100,99,100,101,255,100,60,100,210,100,100,3], 100)),
    ])
    prof("P596", "isis ipv6 tie-break path and tag standard", [
        _rule("ipv6 isis tie-break primary-path priority must not exceed 250", P_R,
              _capq("P596", 1, R, [2,10,110,249,250,251,255,250,250,251,6,210,251,230,245], 250)),
        _rule("ipv6 isis tie-break secondary-path priority must be at least 5", P_S,
              _floorq("P596", 2, S, [2,3,4,5,6,12,255,5,5,4,5,40,1,6,18], 5)),
        _rule("ipv6 isis tie-break srlg-disjoint priority must be a multiple of 10", P_T,
              _multq("P596", 3, T, [10,30,50,110,250,2,9,16,200,240,10,80,25,255,90], 10)),
        _rule("ipv6 isis tag must be exactly 1000000000", P_U,
              _exactq("P596", 4, U, [1000000000,2,1000000000,1000000000,999999999,1000000000,1000000001,4294967295,1000000000,600000000,1000000000,3000000000,1000000000,1000000000,3], 1000000000)),
    ])
    return P


def _rs_profiles_holdout():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P597", "holdout standard", [
        _rule("isis delay-normalize interval must be at least 5000", P_A,
              _floorq("P597", 1, A, [1,100,4999,5000,5001,10000,16777215,5000,5000,4999,5000,100000,2,5001,7500], 5000)),
        _rule("isis priority value must not exceed 100", P_W,
              _capq("P597", 2, W, [0,10,50,99,100,101,120,127,100,75,100,101,1,101,80], 100)),
        _rule("ipv6 isis tag must be a multiple of 100000", P_U,
              _multq("P597", 3, U, [100000,200000,1000000,500000000,4000000000,1,99999,150000,3000000000,123400000,100000,700000,250000,4294900000,900000], 100000)),
        _rule("isis tie-break downstream priority must be exactly 50", P_E,
              _exactq("P597", 4, E, [50,1,50,50,49,50,51,255,50,25,50,100,50,50,2], 50)),
    ])
    prof("P598", "holdout relation standard", [
        _rule("isis delay-normalize offset must not exceed 8000000", P_B,
              _capq("P598", 1, B, [1,100,1000,7999999,8000000,8000001,12000000,16777215,8000000,4000000,8000000,8000001,10,8000001,6000000], 8000000)),
        _rule("isis hello-multiplier must be at least 10", P_V,
              _floorq("P598", 2, V, [3,5,9,10,11,50,1000,10,10,9,10,100,4,11,25], 10)),
        _rule("isis ti-lfa maximum-metric must be exactly 500000000", P_C,
              _exactq("P598", 3, C, [500000000,1,500000000,500000000,499999999,500000000,500000001,4294967295,500000000,250000000,500000000,1000000000,500000000,500000000,2], 500000000)),
        _rule("ipv6 isis tie-break srlg-disjoint priority must not exceed 240", P_T,
              _capq("P598", 4, T, [1,10,100,239,240,241,250,255,240,180,240,241,5,241,200], 240)),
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
    if not batch_guard("rs_ageisis", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = _rs_records(_rs_profiles169(), "V169-RS", "rs169",
                          "template_instance_v169", facts, revs)
    records, n_dedup = dedupe(records, all_prompts(
        exclude=PARTS / "rs_ageisis.jsonl"))
    assert_train_clean(records, "rs_ageisis")
    assign_splits(records, quota=24)
    write_part("rs_ageisis", records)
    return report("rs_ageisis", {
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
    out = _rs_records(_rs_profiles_holdout(), "V169-HRS", "hrs169",
                      "template_instance_v169_holdout", facts, revs)
    for r in out:
        r["split"] = "held_out_v169"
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
PART_NAMES = ("rs_ageisis",)


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v169 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v169]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v169 parts")
    train_add = sorted((r for r in all_v169 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v169 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v169_additions.jsonl", train_add),
                        ("dev_v169_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/home/hatch/workspace/goals/small-ai-model-for-networking/hidden_files/v169cov/{out_name}")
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
    # v92 added no files (probe-stopped tranche); v93-v168 follow
    for n in (93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115, 116, 117, 118, 119, 120, 121, 122, 123, 124, 125, 126, 127, 128, 129, 130, 131, 132, 133, 134, 135, 136, 137, 138, 139, 140, 141, 142, 143, 144, 145, 146, 147, 148, 149, 150, 151, 152, 153, 154, 155, 156, 157, 158, 159, 160, 161, 162, 163, 164, 165, 166, 167, 168):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before169.json")
    after = coverage(base_files + [CORPUS / "train_v169_additions.jsonl",
                                   CORPUS / "dev_v169_additions.jsonl"],
                     "after169.json")
    addendum = {
        "corpus":  "v169 additions (tranche 166, DEPTH, RS, "
                   "isis-under-AppGigabitEthernet profiles P591-P596 only; "
                   "train/dev only; benchmark v1, corpora v1-v168 "
                   "and holdouts v3-v168 frozen, untouched; no new "
                   "combined file — the v3 combined train remains "
                   "the checkpoint)",
        "generator": "gen_corpus_v169.py",
        "plan": "yang-learn/CORPUS_V169_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V169_LOG.md",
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
        "held_out_v169": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v169.jsonl",
            "overlap":  "zero prompts shared with any v1-v169 "
                        "train/dev file, holdout-v3..v168 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v169_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68248,
            "before_v169_raw": before["covered_strict_count"],
            "before_v169_normalized":
                before["covered_strict_normalized"],
            "with_v169_additions_raw": after["covered_strict_count"],
            "with_v169_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note":  "not computed in this build (same as v4-v168): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "RS verdicts via in-generator declarative "
                      "predicates over pyang facts (v3-v5, v23, "
                      "v25, v27, v29, v31, v33, v44, v46, v62, v64, "
                      "v66, v68, v70, v73, v75, v77, v79, v81, v83, v85, v87, v89, v91, v94, v96, v99, v101, v103, v105, v107, v109, v111, v113, v115, v117, v119, v121, v123, v125, v127, v129, v131, v133, v135, v137, v139, v141, v143, v145, v147, v149, v151, v153, v155, v157, v159, v161, v163, v165, v167 method); every batch independently "
                      "verified by fresh checker code "
                      "(verify_v169_rs.py, verify_v169_holdout.py) "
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
            "(v97; repeated in v108/v118/v128/v138/v168), and the 63 NO-GO "
            "AppGigabitEthernet classes of the v164 probe were "
            "excluded at plan time. Extending the library requires "
            "re-validating all prior verdicts and was NOT done.",
            "VRF_DEF_MUST: static routes under ip/route/vrf "
            "require a full /native/vrf definition subtree to "
            "satisfy a cross-tree must; VRF route variants remain "
            "out of IV/SR/TE scope.",
            "NO_RENDERER: no deterministic CLI renderer exists "
            "for the new families, so PV was skipped for them."]}
    (CORPUS / "manifest_v169_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v169": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "rs_ageisis": gen_rs}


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
