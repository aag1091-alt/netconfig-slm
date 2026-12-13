#!/usr/bin/env python3
"""Corpus v261 generator — DEPTH tranche 258 (RS, Multilink ip profiles).

Plan: yang-learn/CORPUS_V261_PLAN.md. Corpus v1–v260 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v261/*.jsonl,
corpus/holdout_v261.jsonl, corpus/train_v261_additions.jsonl,
corpus/dev_v261_additions.jsonl, corpus/manifest_v261_addendum.json.

RS method is v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44/v46/v48/v50/v54/
v56/v58/v60/v62/v64/v66/v68/v70/v73/v75/v77/v79/v81/v83/v85/v87/v89/
v91/v94/v96/v99/v101/v103/v105/v107/v109/v111/v113/v115/v117/v119/
v121/v123/v125/v127/v129/v131/v133/v135/v137/v139/v141/v143/v145/v147/
v149/v151/v153/v155/v157/v159/v161/v163/v165/v167/v169/v171/v173/v175/v177/v179-v259's, unchanged:
hand-authored deployment profiles (P951–P956 train, P957/P958
holdout) embedded in the prompt; each rule is a declarative
predicate over Multilink ip leaves whose base facts come ONLY
from pyang (wide load, via gen_corpus_v4.wide_facts / the v260 classes() table). Source modules
are resolved through the transparent-to-full path index with a
src_modules_any fallback (the v45 _src_for pattern). Profile
verdicts are computed by the in-generator predicates and
re-evaluated independently by verify_v261_rs.py /
verify_v261_holdout.py (fresh code that parses the rule text and
tested value(s) back out of each prompt). Holdout-v261 (P949/P950)
is generated BEFORE the train part and its profile ids never
appear in train/dev (asserted). Every profile targets at least
four DISTINCT leaves (the v23 P32 collision lesson). Supply note
(plan §1): the v260 in-scope GO set carries 18 range classes;
this tranche RS-targets all 18 (the 3 deferred ipv6-subtree
GO classes keep their deferred status and the 9 NO-GO classes
stay excluded); with 24 rule slots over 18 leaves, 6 leaves are
reused ACROSS profiles — each time with a DIFFERENT
predicate+threshold, never within one profile; disclosed in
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
PARTS = CORPUS / "parts_v261"
HOLDOUT_FILE = CORPUS / "holdout_v261.jsonl"

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v261_" not in p.name and p.name != "holdout_v261.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v261":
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
    """Holdout profiles P957/P958 never appear in train/dev."""
    for r in records:
        blob = r["prompt"] + r["completion"]
        for pid in ("P957", "P958"):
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


# ------------------------------------------------- v260 paths
# The 18 RS-targeted range leaves (plan §1) — the whole v260
# in-scope supply, transparent paths verbatim from the v260
# classes() table (re-derived 2026-12-13: exactly 18 classes, 18
# range / 0 enumeration, matching the v260 §1 in-scope counts).
DI = "/native/interface/Multilink/ip/igmp"
P_A = DI + "/helper-address/udl/CEM-ACR"
P_B = DI + "/helper-address/udl/Loopback"
P_C = DI + "/helper-address/udl/MFR"
P_D = DI + "/last-member-query-count"
P_E = DI + "/last-member-query-interval"
P_F = DI + "/limit-container/limit"
P_G = DI + "/mroute-proxy/CEM-ACR"
P_H = DI + "/mroute-proxy/Loopback"
P_I = DI + "/mroute-proxy/MFR"
P_J = DI + "/proxy-report-interval"
P_K = DI + "/querier-timeout"
P_L = DI + "/query-interval"
P_M = DI + "/query-max-response-time"
P_N = DI + "/robustness-variable"
P_O = DI + "/tcn/query/count"
P_P = DI + "/tcn/query/interval"
P_Q = DI + "/v3-query-max-response-time"
P_R = DI + "/version"

A = "The Multilink ip IGMP helper-address udl CEM-ACR"
B = "The Multilink ip IGMP helper-address udl Loopback"
C = "The Multilink ip IGMP helper-address udl MFR"
D = "The Multilink ip IGMP last-member-query-count"
E = "The Multilink ip IGMP last-member-query-interval"
F = "The Multilink ip IGMP limit"
G = "The Multilink ip IGMP mroute-proxy CEM-ACR"
H = "The Multilink ip IGMP mroute-proxy Loopback"
I = "The Multilink ip IGMP mroute-proxy MFR"
J = "The Multilink ip IGMP proxy-report-interval"
K = "The Multilink ip IGMP querier-timeout"
L = "The Multilink ip IGMP query-interval"
M = "The Multilink ip IGMP query-max-response-time"
N = "The Multilink ip IGMP robustness-variable"
O = "The Multilink ip IGMP tcn query count"
P = "The Multilink ip IGMP tcn query interval"
Q = "The Multilink ip IGMP version-three query-max-response-time"
R = "The Multilink ip IGMP version"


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


def _rs_profiles261():
    PROFS = []
    def prof(pid, title, rules):
        PROFS.append({"pid": pid, "title": title, "rules": rules})
    prof("P951", "Multilink ip helper standard", [
        _rule("Multilink ip IGMP helper-address udl CEM-ACR must not exceed 200", P_A,
              _capq("P951", 1, A, [0,10,100,199,200,201,250,255,200,150,200,201,5,201,175], 200)),
        _rule("Multilink ip IGMP helper-address udl Loopback must be at least 100", P_B,
              _floorq("P951", 2, B, [0,1,99,100,101,1000,2147483647,100,100,99,100,5000,2,101,500], 100)),
        _rule("Multilink ip IGMP helper-address udl MFR must be a multiple of 5", P_C,
              _multq("P951", 3, C, [0,5,100,1000,10000,1,99,123,1000,5005,5,200,77,2147483645,900], 5)),
        _rule("Multilink ip IGMP last-member-query-count must be exactly 4", P_D,
              _exactq("P951", 4, D, [4,1,4,4,3,4,5,7,4,2,4,6,4,4,1], 4)),
    ])
    prof("P952", "Multilink ip query standard", [
        _rule("Multilink ip IGMP last-member-query-interval must not exceed 20000", P_E,
              _capq("P952", 1, E, [100,1000,10000,19999,20000,20001,25000,25500,20000,15000,20000,20001,101,20001,17500], 20000)),
        _rule("Multilink ip IGMP limit must be at least 1000", P_F,
              _floorq("P952", 2, F, [1,100,999,1000,1001,5000,64000,1000,1000,999,1000,10000,2,1001,2000], 1000)),
        _rule("Multilink ip IGMP mroute-proxy CEM-ACR must be a multiple of 5", P_G,
              _multq("P952", 3, G, [0,5,100,200,250,1,99,123,200,205,5,150,77,254,90], 5)),
        _rule("Multilink ip IGMP mroute-proxy Loopback must be exactly 1000", P_H,
              _exactq("P952", 4, H, [1000,0,1000,1000,999,1000,1001,2147483647,1000,500,1000,2000,1000,1000,1], 1000)),
    ])
    prof("P953", "Multilink ip proxy standard", [
        _rule("Multilink ip IGMP mroute-proxy MFR must not exceed 500000", P_I,
              _capq("P953", 1, I, [0,100,1000,499999,500000,500001,1000000,2147483647,500000,250000,500000,500001,1,500001,400000], 500000)),
        _rule("Multilink ip IGMP proxy-report-interval must be at least 100", P_J,
              _floorq("P953", 2, J, [1,10,99,100,101,1000,18000,100,100,99,100,5000,2,101,500], 100)),
        _rule("Multilink ip IGMP querier-timeout must be a multiple of 10", P_K,
              _multq("P953", 3, K, [60,100,200,250,300,61,99,123,200,205,70,150,77,290,90], 10)),
        _rule("Multilink ip IGMP query-interval must be exactly 9000", P_L,
              _exactq("P953", 4, L, [9000,1,9000,9000,8999,9000,9001,18000,9000,4500,9000,12000,9000,9000,2], 9000)),
    ])
    prof("P954", "Multilink ip response standard", [
        _rule("Multilink ip IGMP query-max-response-time must not exceed 20", P_M,
              _capq("P954", 1, M, [1,5,10,19,20,21,24,25,20,15,20,21,2,21,17], 20)),
        _rule("Multilink ip IGMP robustness-variable must be at least 3", P_N,
              _floorq("P954", 2, N, [1,2,3,4,5,6,7,3,3,2,3,7,1,4,5], 3)),
        _rule("Multilink ip IGMP tcn query count must be a multiple of 2", P_O,
              _multq("P954", 3, O, [2,4,6,8,10,1,3,5,6,9,2,8,7,10,4], 2)),
        _rule("Multilink ip IGMP tcn query interval must be exactly 128", P_P,
              _exactq("P954", 4, P, [128,1,128,128,127,128,129,255,128,64,128,200,128,128,2], 128)),
    ])
    prof("P955", "Multilink ip version standard", [
        _rule("Multilink ip IGMP version-three query-max-response-time must not exceed 2000", P_Q,
              _capq("P955", 1, Q, [1,100,1000,1999,2000,2001,3000,3175,2000,1500,2000,2001,2,2001,1750], 2000)),
        _rule("Multilink ip IGMP version must be at least 2", P_R,
              _floorq("P955", 2, R, [1,2,3,2,1,3,2,2,1,2,3,1,2,3,1], 2)),
        _rule("Multilink ip IGMP helper-address udl CEM-ACR must be a multiple of 10", P_A,
              _multq("P955", 3, A, [0,10,100,200,250,1,99,123,200,205,10,150,77,255,90], 10)),
        _rule("Multilink ip IGMP last-member-query-interval must be at least 1000", P_E,
              _floorq("P955", 4, E, [100,500,999,1000,1001,5000,25500,1000,1000,999,1000,10000,101,1001,2000], 1000)),
    ])
    prof("P956", "Multilink ip limit standard", [
        _rule("Multilink ip IGMP limit must not exceed 32000", P_F,
              _capq("P956", 1, F, [1,100,1000,31999,32000,32001,50000,64000,32000,16000,32000,32001,2,32001,24000], 32000)),
        _rule("Multilink ip IGMP proxy-report-interval must be a multiple of 100", P_J,
              _multq("P956", 2, J, [100,200,1000,10000,17000,1,999,1500,3000,12300,100,700,2500,17999,9000], 100)),
        _rule("Multilink ip IGMP querier-timeout must be exactly 180", P_K,
              _exactq("P956", 3, K, [180,60,180,180,179,180,181,300,180,90,180,240,180,180,61], 180)),
        _rule("Multilink ip IGMP query-interval must be at least 500", P_L,
              _floorq("P956", 4, L, [1,100,499,500,501,1000,18000,500,500,499,500,5000,2,501,1000], 500)),
    ])
    return PROFS


def _rs_profiles_holdout261():
    PROFS = []
    def prof(pid, title, rules):
        PROFS.append({"pid": pid, "title": title, "rules": rules})
    prof("P957", "Multilink ip holdout standard", [
        _rule("Multilink ip IGMP last-member-query-count must not exceed 5", P_D,
              _capq("P957", 1, D, [1,2,3,4,5,6,7,5,5,4,5,6,1,6,3], 5)),
        _rule("Multilink ip IGMP query-max-response-time must be at least 10", P_M,
              _floorq("P957", 2, M, [1,5,9,10,11,20,25,10,10,9,10,15,2,11,12], 10)),
        _rule("Multilink ip IGMP robustness-variable must be exactly 5", P_N,
              _exactq("P957", 3, N, [5,1,5,5,4,5,6,7,5,2,5,3,5,5,1], 5)),
        _rule("Multilink ip IGMP tcn query count must not exceed 8", P_O,
              _capq("P957", 4, O, [1,2,5,7,8,9,10,8,8,7,8,9,1,9,6], 8)),
    ])
    prof("P958", "Multilink ip holdout version standard", [
        _rule("Multilink ip IGMP version must be exactly 3", P_R,
              _exactq("P958", 1, R, [3,1,3,3,2,3,1,2,3,3,1,3,2,3,1], 3)),
        _rule("Multilink ip IGMP version-three query-max-response-time must be at least 500", P_Q,
              _floorq("P958", 2, Q, [1,100,499,500,501,1000,3175,500,500,499,500,2000,2,501,750], 500)),
        _rule("Multilink ip IGMP tcn query interval must be a multiple of 5", P_P,
              _multq("P958", 3, P, [5,10,100,200,250,1,99,123,200,205,5,150,77,254,90], 5)),
        _rule("Multilink ip IGMP mroute-proxy CEM-ACR must be at least 50", P_G,
              _floorq("P958", 4, G, [0,10,49,50,51,100,255,50,50,49,50,200,1,51,75], 50)),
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
    if not batch_guard("rs_multilinkip", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = _rs_records(_rs_profiles261(), "V261-RS", "rs261",
                          "template_instance_v261", facts, revs)
    records, n_dedup = dedupe(records, all_prompts(
        exclude=PARTS / "rs_multilinkip.jsonl"))
    assert_train_clean(records, "rs_multilinkip")
    assign_splits(records, quota=24)
    write_part("rs_multilinkip", records)
    return report("rs_multilinkip", {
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
    out = _rs_records(_rs_profiles_holdout261(), "V261-HRS", "hrs261",
                      "template_instance_v261_holdout", facts, revs)
    for r in out:
        r["split"] = "held_out_v261"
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
PART_NAMES = ("rs_multilinkip",)


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v261 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v261]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v261 parts")
    train_add = sorted((r for r in all_v261 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v261 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v261_additions.jsonl", train_add),
                        ("dev_v261_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/home/hatch/workspace/goals/small-ai-model-for-networking/hidden_files/v261cov/{out_name}")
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
    # v235 added no files (probe-stopped tranche); v236-v260 follow
    for n in range(93, 235):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    for n in range(236, 261):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before261.json")
    after = coverage(base_files + [CORPUS / "train_v261_additions.jsonl",
                                   CORPUS / "dev_v261_additions.jsonl"],
                     "after261.json")
    addendum = {
        "corpus":  "v261 additions (tranche 258, DEPTH, RS, "
                   "Multilink ip profiles P951-P956 only; "
                   "train/dev only; benchmark v1, corpora v1-v260 "
                   "and holdouts v3-v260 frozen, untouched; no new "
                   "combined file — the v3 combined train remains "
                   "the checkpoint)",
        "generator": "gen_corpus_v261.py",
        "plan": "yang-learn/CORPUS_V261_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V261_LOG.md",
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
        "held_out_v261": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v261.jsonl",
            "overlap":  "zero prompts shared with any v1-v261 "
                        "train/dev file, holdout-v3..v260 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v261_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68250,
            "before_v261_raw": before["covered_strict_count"],
            "before_v261_normalized":
                before["covered_strict_normalized"],
            "with_v261_additions_raw": after["covered_strict_count"],
            "with_v261_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note":  "not computed in this build (same as v4-v260): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "RS verdicts via in-generator declarative "
                      "predicates over pyang facts (v3-v5, v23, "
                      "v25, v27, v29, v31, v33, v44, v46, v62, v64, "
                      "v66, v68, v70, v73, v75, v77, v79, v81, v83, v85, v87, v89, v91, v94, v96, v99, v101, v103, v105, v107, v109, v111, v113, v115, v117, v119, v121, v123, v125, v127, v129, v131, v133, v135, v137, v139, v141, v143, v145, v147, v149, v151, v153, v155, v157, v159, v161, v163, v165, v167, v169, v171, v173, v175, v177, v179-v259 method); every batch independently "
                      "verified by fresh checker code "
                      "(verify_v261_rs.py, verify_v261_holdout.py) "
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
            "(v97; repeated in v108/v118/v128/v138/v148/v158/v168), and the 9 NO-GO "
            "Multilink classes of the v258 probe were "
            "excluded at plan time and the 18 ip-subtree GO classes are in scope (the 3 ipv6-subtree GO classes stay deferred to their own later tranche, the v93 pattern). Extending the library requires "
            "re-validating all prior verdicts and was NOT done.",
            "VRF_DEF_MUST: static routes under ip/route/vrf "
            "require a full /native/vrf definition subtree to "
            "satisfy a cross-tree must; VRF route variants remain "
            "out of IV/SR/TE scope.",
            "PCS_PARENT_MUST: Port-channel-subinterface ground "
            "stays blocked under the chain-only method (v235).",
            "NO_RENDERER: no deterministic CLI renderer exists "
            "for the new families, so PV was skipped for them."]}
    (CORPUS / "manifest_v261_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v261": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "rs_multilinkip": gen_rs}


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
