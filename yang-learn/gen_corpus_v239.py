#!/usr/bin/env python3
"""Corpus v239 generator — DEPTH tranche 236 (RS, VirtualPortGroup/ip profiles).

Plan: yang-learn/CORPUS_V239_PLAN.md. Corpus v1–v238 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v239/*.jsonl,
corpus/holdout_v239.jsonl, corpus/train_v239_additions.jsonl,
corpus/dev_v239_additions.jsonl, corpus/manifest_v239_addendum.json.

RS method is v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44/v46/v48/v50/v54/v56/v58/v60/v62/v64/v66/v68/v70/v73/v75/v77/v79/v81/v83/v85/v87/v89/v91/v94/v96/v99/v101/v103/v105/v107/v109/v111/v113/v115/v117/v119/v121/v123/v125/v127/v129/v131/v133/v135/v137/v139/v141/v143/v145/v147/v149/v151/v153/v155/v157/v159/v161/v163/v165/v167/v169/v171/v173/v175/v177/v179/v181/v183/v185/v187/v189/v191/v195/v197/v199/v201/v203/v205/v207/v209/v211/v213/v215/v217/v219/v221/v223/v225/v227/v229/v232/v234/v237's, unchanged:
hand-authored deployment profiles (P863–P868 train, P869/P870
holdout) embedded in the prompt; each rule is a declarative
predicate over VirtualPortGroup/ip leaves whose base facts come ONLY
from pyang (wide load, via gen_corpus_v4.wide_facts / the v238 classes() table). Source modules
are resolved through the transparent-to-full path index with a
src_modules_any fallback (the v45 _src_for pattern). Profile
verdicts are computed by the in-generator predicates and
re-evaluated independently by verify_v239_rs.py /
verify_v239_holdout.py (fresh code that parses the rule text and
tested value(s) back out of each prompt). Holdout-v239 (P869/P870)
is generated BEFORE the train part and its profile ids never
appear in train/dev (asserted). Every profile targets at least
four DISTINCT leaves (the v23 P32 collision lesson). Supply note
(plan §1): the v238 GO set carries only 18 range classes, so the
standard leaf-disjoint shape cannot be filled; per the v83
small-supply pattern leaves are reused ACROSS profiles (different
predicate/threshold/values each time), never within one profile;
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
PARTS = CORPUS / "parts_v239"
HOLDOUT_FILE = CORPUS / "holdout_v239.jsonl"

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v239_" not in p.name and p.name != "holdout_v239.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v239":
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
    """Holdout profiles P869/P870 never appear in train/dev."""
    for r in records:
        blob = r["prompt"] + r["completion"]
        for pid in ("P869", "P870"):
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


# ------------------------------------------------- v238 paths
# The 18 range leaves (plan §1), transparent paths
# verbatim from the v238 classes() table (re-derived 2026-12-12:
# 18 classes, 18 range / 0 enumeration, matching the v236 probe
# counts).
BASE = "/native/interface/VirtualPortGroup/ip/igmp"
P_A = BASE + "/helper-address/udl/CEM-ACR"
P_B = BASE + "/helper-address/udl/Loopback"
P_C = BASE + "/helper-address/udl/MFR"
P_D = BASE + "/last-member-query-count"
P_E = BASE + "/last-member-query-interval"
P_F = BASE + "/limit-container/limit"
P_G = BASE + "/mroute-proxy/CEM-ACR"
P_H = BASE + "/mroute-proxy/Loopback"
P_I = BASE + "/mroute-proxy/MFR"
P_J = BASE + "/proxy-report-interval"
P_K = BASE + "/querier-timeout"
P_L = BASE + "/query-interval"
P_M = BASE + "/query-max-response-time"
P_N = BASE + "/robustness-variable"
P_O = BASE + "/tcn/query/count"
P_P = BASE + "/tcn/query/interval"
P_Q = BASE + "/v3-query-max-response-time"
P_R = BASE + "/version"

A = "The ip igmp helper-address udl CEM-ACR"
B = "The ip igmp helper-address udl Loopback"
C = "The ip igmp helper-address udl MFR"
D = "The ip igmp last-member-query-count"
E = "The ip igmp last-member-query-interval"
F = "The ip igmp limit"
G = "The ip igmp mroute-proxy CEM-ACR"
H = "The ip igmp mroute-proxy Loopback"
I = "The ip igmp mroute-proxy MFR"
J = "The ip igmp proxy-report-interval"
K = "The ip igmp querier-timeout"
L = "The ip igmp query-interval"
M = "The ip igmp query-max-response-time"
N = "The ip igmp robustness-variable"
O = "The ip igmp tcn query count"
Pp = "The ip igmp tcn query interval"
Q = "The ip igmp v3-query-max-response-time"
R = "The ip igmp version"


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


def _rs_profiles239():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P863", "igmp helper and query standard", [
        _rule("ip igmp helper-address udl CEM-ACR must not exceed 200", P_A,
              _capq("P863", 1, A, [0,10,100,199,200,201,250,255,200,150,200,201,5,201,175], 200)),
        _rule("ip igmp last-member-query-count must be at least 2", P_D,
              _floorq("P863", 2, D, [1,2,3,7,1,2,4,5,2,6,1,2,7,3,2], 2)),
        _rule("ip igmp query-interval must be a multiple of 100", P_L,
              _multq("P863", 3, L, [100,1000,5000,10000,18000,1,99,123,1000,5000,100,200,77,17999,900], 100)),
        _rule("ip igmp querier-timeout must be exactly 120", P_K,
              _exactq("P863", 4, K, [120,60,120,120,119,120,121,300,120,90,120,180,120,120,61], 120)),
    ])
    prof("P864", "igmp limit and interval standard", [
        _rule("ip igmp limit must not exceed 32000", P_F,
              _capq("P864", 1, F, [1,100,1000,31999,32000,32001,50000,64000,32000,16000,32000,32001,10,32001,20000], 32000)),
        _rule("ip igmp last-member-query-interval must be at least 1000", P_E,
              _floorq("P864", 2, E, [100,200,999,1000,1001,5000,25500,1000,1000,999,1000,10000,101,1001,2000], 1000)),
        _rule("ip igmp proxy-report-interval must be a multiple of 100", P_J,
              _multq("P864", 3, J, [200,2000,6000,11000,18000,2,98,124,2000,6000,200,300,78,17998,800], 100)),
        _rule("ip igmp robustness-variable must be exactly 3", P_N,
              _exactq("P864", 4, N, [3,1,3,3,2,3,4,7,3,5,3,6,3,3,1], 3)),
    ])
    prof("P865", "igmp mroute-proxy standard", [
        _rule("ip igmp mroute-proxy CEM-ACR must not exceed 200", P_G,
              _capq("P865", 1, G, [0,20,110,199,200,201,250,255,200,160,200,201,6,201,185], 200)),
        _rule("ip igmp mroute-proxy Loopback must be at least 1000", P_H,
              _floorq("P865", 2, H, [0,100,999,1000,1001,5000,2147483647,1000,1000,999,1000,10000,2,1001,2000], 1000)),
        _rule("ip igmp query-max-response-time must be a multiple of 5", P_M,
              _multq("P865", 3, M, [5,10,15,20,25,1,7,12,20,5,5,24,3,25,10], 5)),
        _rule("ip igmp version must be exactly 2", P_R,
              _exactq("P865", 4, R, [2,1,2,2,3,2,1,2,2,3,2,1,2,2,3], 2)),
    ])
    prof("P866", "igmp helper-address standard", [
        _rule("ip igmp helper-address udl Loopback must not exceed 1000000", P_B,
              _capq("P866", 1, B, [0,100,1000,999999,1000000,1000001,5000000,2147483647,1000000,500000,1000000,1000001,1,1000001,750000], 1000000)),
        _rule("ip igmp helper-address udl MFR must be at least 5000", P_C,
              _floorq("P866", 2, C, [0,100,4999,5000,5001,10000,2147483647,5000,5000,4999,5000,100000,1,5001,20000], 5000)),
        _rule("ip igmp tcn query count must be a multiple of 2", P_O,
              _multq("P866", 3, O, [2,4,6,8,10,1,3,5,10,2,2,9,7,10,4], 2)),
        _rule("ip igmp tcn query interval must be exactly 100", P_P,
              _exactq("P866", 4, Pp, [100,1,100,100,99,100,101,255,100,50,100,200,100,100,2], 100)),
    ])
    prof("P867", "igmp mroute and query standard", [
        _rule("ip igmp mroute-proxy MFR must not exceed 1000000", P_I,
              _capq("P867", 1, I, [0,200,2000,999998,1000000,1000002,6000000,2147483647,1000000,400000,1000000,1000001,3,1000002,650000], 1000000)),
        _rule("ip igmp query-interval must be at least 1000", P_L,
              _floorq("P867", 2, L, [1,100,999,1000,1001,5000,18000,1000,1000,999,1000,10000,2,1001,2000], 1000)),
        _rule("ip igmp last-member-query-interval must be a multiple of 500", P_E,
              _multq("P867", 3, E, [500,1000,2000,5000,25500,100,999,1234,1000,5000,500,2000,777,25499,900], 500)),
        _rule("ip igmp last-member-query-count must be exactly 5", P_D,
              _exactq("P867", 4, D, [5,1,5,5,4,5,6,7,5,3,5,2,5,5,1], 5)),
    ])
    prof("P868", "igmp relation standard", [
        _rule("ip igmp query-max-response-time must be below ip igmp query-interval", [P_M, P_L],
              _pairq("P868", 1, M, L, [(10,1000),(5,60),(20,20),(25,18000),(1,2),(15,10),(24,25),(3,100),(12,12),(8,9),(25,24),(2,18000),(18,100),(7,6),(20,2000)])),
        _rule("ip igmp limit must be at least 1000", P_F,
              _floorq("P868", 2, F, [1,100,999,1000,1001,5000,64000,1000,1000,999,1000,10000,2,1001,2000], 1000)),
        _rule("ip igmp v3-query-max-response-time must be a multiple of 25", P_Q,
              _multq("P868", 3, Q, [25,100,1000,2000,3175,1,99,123,1000,1250,25,200,77,3174,900], 25)),
        _rule("ip igmp tcn query interval must be at least 50", P_P,
              _floorq("P868", 4, Pp, [1,10,49,50,51,100,255,50,50,49,50,200,2,51,100], 50)),
    ])
    return P


def _rs_profiles_holdout():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P869", "igmp holdout standard", [
        _rule("ip igmp helper-address udl CEM-ACR must be at least 50", P_A,
              _floorq("P869", 1, A, [0,10,49,50,51,100,255,50,50,49,50,200,1,51,100], 50)),
        _rule("ip igmp querier-timeout must be a multiple of 10", P_K,
              _multq("P869", 2, K, [60,100,120,200,300,61,99,123,100,150,60,200,77,299,90], 10)),
        _rule("ip igmp proxy-report-interval must be at least 500", P_J,
              _floorq("P869", 3, J, [1,100,499,500,501,1000,18000,500,500,499,500,5000,2,501,1000], 500)),
        _rule("ip igmp v3-query-max-response-time must be exactly 1000", P_Q,
              _exactq("P869", 4, Q, [1000,1,1000,1000,999,1000,1001,3175,1000,500,1000,2000,1000,1000,2], 1000)),
    ])
    prof("P870", "igmp holdout relation standard", [
        _rule("ip igmp tcn query count must be below ip igmp tcn query interval", [P_O, P_P],
              _pairq("P870", 1, O, Pp, [(1,5),(2,10),(5,5),(10,4),(3,20),(1,2),(9,200),(8,7),(5,30),(10,120),(9,9),(4,9),(6,100),(7,6),(2,60)])),
        _rule("ip igmp last-member-query-interval must not exceed 10000", P_E,
              _capq("P870", 2, E, [100,1000,2000,9999,10000,10001,20000,25500,10000,4500,10000,10001,600,10001,7500], 10000)),
        _rule("ip igmp mroute-proxy CEM-ACR must be at least 100", P_G,
              _floorq("P870", 3, G, [0,10,99,100,101,200,255,100,100,99,100,150,1,101,120], 100)),
        _rule("ip igmp version must be at least 2", P_R,
              _floorq("P870", 4, R, [1,2,3,2,1,2,3,2,2,1,2,3,2,2,1], 2)),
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
    if not batch_guard("rs_vpgip", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = _rs_records(_rs_profiles239(), "V239-RS", "rs239",
                          "template_instance_v239", facts, revs)
    records, n_dedup = dedupe(records, all_prompts(
        exclude=PARTS / "rs_vpgip.jsonl"))
    assert_train_clean(records, "rs_vpgip")
    assign_splits(records, quota=24)
    write_part("rs_vpgip", records)
    return report("rs_vpgip", {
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
    out = _rs_records(_rs_profiles_holdout(), "V239-HRS", "hrs239",
                      "template_instance_v239_holdout", facts, revs)
    for r in out:
        r["split"] = "held_out_v239"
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
PART_NAMES = ("rs_vpgip",)


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v239 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v239]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v239 parts")
    train_add = sorted((r for r in all_v239 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v239 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v239_additions.jsonl", train_add),
                        ("dev_v239_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/home/hatch/workspace/goals/small-ai-model-for-networking/hidden_files/v239cov/{out_name}")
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
    # v235 added no files (probe-stopped tranche); v236-v238 follow
    for n in range(93, 235):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    base_files += [CORPUS / "train_v236_additions.jsonl",
                   CORPUS / "dev_v236_additions.jsonl",
                   CORPUS / "train_v237_additions.jsonl",
                   CORPUS / "dev_v237_additions.jsonl",
                   CORPUS / "train_v238_additions.jsonl",
                   CORPUS / "dev_v238_additions.jsonl"]
    before = coverage(base_files, "before239.json")
    after = coverage(base_files + [CORPUS / "train_v239_additions.jsonl",
                                   CORPUS / "dev_v239_additions.jsonl"],
                     "after239.json")
    addendum = {
        "corpus":  "v239 additions (tranche 236, DEPTH, RS, "
                   "VirtualPortGroup/ip profiles P863-P868 only; "
                   "train/dev only; benchmark v1, corpora v1-v238 "
                   "and holdouts v3-v238 frozen, untouched; no new "
                   "combined file — the v3 combined train remains "
                   "the checkpoint)",
        "generator": "gen_corpus_v239.py",
        "plan": "yang-learn/CORPUS_V239_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V239_LOG.md",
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
        "held_out_v239": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v239.jsonl",
            "overlap":  "zero prompts shared with any v1-v239 "
                        "train/dev file, holdout-v3..v238 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v239_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68248,
            "before_v239_raw": before["covered_strict_count"],
            "before_v239_normalized":
                before["covered_strict_normalized"],
            "with_v239_additions_raw": after["covered_strict_count"],
            "with_v239_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note":  "not computed in this build (same as v4-v238): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "RS verdicts via in-generator declarative "
                      "predicates over pyang facts (v3-v5, v23, v25, v27, v29, v31, v33, v44, v46, v62, v64, v66, v68, v70, v73, v75, v77, v79, v81, v83, v85, v87, v89, v91, v94, v96, v99, v101, v103, v105, v107, v109, v111, v113, v115, v117, v119, v121, v123, v125, v127, v129, v131, v133, v135, v137, v139, v141, v143, v145, v147, v149, v151, v153, v155, v157, v159, v161, v163, v165, v167, v169, v171, v173, v175, v177, v179, v181, v183, v185, v187, v189, v195, v197, v199, v201, v203, v205, v207, v209, v211, v213, v215, v217, v219, v221, v223, v225, v227, v229, v232, v234, v237, v239 method); every batch independently "
                      "verified by fresh checker code "
                      "(verify_v239_rs.py, verify_v239_holdout.py) "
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
            "(v97; repeated in v108/v118/v128/v138/v148/v158/v168/v178/v190), and the 13 NO-GO "
            "VirtualPortGroup classes of the v236 probe were "
            "excluded at plan time (the two ip ones via NO_GO in v238); the 3 ipv6 protocol-subtree GO classes of the v236 probe stay deferred. Extending the library requires "
            "re-validating all prior verdicts and was NOT done.",
            "VRF_DEF_MUST: static routes under ip/route/vrf "
            "require a full /native/vrf definition subtree to "
            "satisfy a cross-tree must; VRF route variants remain "
            "out of IV/SR/TE scope.",
            "NO_RENDERER: no deterministic CLI renderer exists "
            "for the new families, so PV was skipped for them."]}
    (CORPUS / "manifest_v239_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v239": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "rs_vpgip": gen_rs}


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
