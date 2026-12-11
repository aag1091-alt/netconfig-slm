#!/usr/bin/env python3
"""Corpus v227 generator — DEPTH tranche 224 (RS, Loopback interface-native profiles).

Plan: yang-learn/CORPUS_V227_PLAN.md. Corpus v1–v226 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v227/*.jsonl,
corpus/holdout_v227.jsonl, corpus/train_v227_additions.jsonl,
corpus/dev_v227_additions.jsonl, corpus/manifest_v227_addendum.json.

RS method is v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44/v46/v62/
v64/v66/v68/v70/v73/v75/v77/v79/v81/v83/v85/v87/v89/v91/v94/v96/v99/v101/v103/v105/v107/v109/v111/v113/v115/v117/v119/v121/v123/v125/v127/v129/v131/v133/v135/v137/v139/v141/v143/v145/v147/v149/v151/v153/v155/v157/v159/v161/v163/v165/v167/v169/v171/v173/v175/v177/v179/v181/v183/v185/v187/v189/v191/v195/v197/v199/v201/v203/v205/v207/v209/v211/v213/v215/v217/v219/v221/v223/v227's, unchanged:
hand-authored deployment profiles (P823–P828 train, P829/P830
holdout) embedded in the prompt; each rule is a declarative
predicate over Loopback interface-native leaves whose base facts come ONLY
from pyang (wide load, via gen_corpus_v4.wide_facts / the v226 classes() table). Source modules
are resolved through the transparent-to-full path index with a
src_modules_any fallback (the v45 _src_for pattern). Profile
verdicts are computed by the in-generator predicates and
re-evaluated independently by verify_v227_rs.py /
verify_v227_holdout.py (fresh code that parses the rule text and
tested value(s) back out of each prompt). Holdout-v227 (P829/P830)
is generated BEFORE the train part and its profile ids never
appear in train/dev (asserted). Every profile targets at least
four DISTINCT leaves (the v23 P32 collision lesson). Supply note
(plan section 1): the v226 GO set carries only 12 range classes, so the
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
PARTS = CORPUS / "parts_v227"
HOLDOUT_FILE = CORPUS / "holdout_v227.jsonl"

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v227_" not in p.name and p.name != "holdout_v227.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v227":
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
    """Holdout profiles P829/P830 never appear in train/dev."""
    for r in records:
        blob = r["prompt"] + r["completion"]
        for pid in ("P829", "P830"):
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


# ------------------------------------------------- v226 paths
# The 10 RS-targeted range leaves (plan section 1), transparent
# paths verbatim from the v226 classes() table (re-derived
# 2026-12-11: 15 classes, 12 range / 3 enumeration, matching the
# v226 section 1 probe counts). NOT targeted: the key-target
# Tunnel name leaf and the ungrounded lisp requests leaf.
LB = "/native/interface/Loopback"
P_A = LB + "/backup/interface/CEM-ACR"
P_B = LB + "/backup/interface/Loopback"
P_C = LB + "/backup/interface/MFR"
P_E = LB + "/lisp/mobility/liveness/ttl"
P_F = LB + "/lisp/silent-host/pre-auth/vlan"
P_G = LB + "/mpls/ldp/igp/sync/delay"
P_H = LB + "/mpls/traffic-eng/administrative-weight"
P_J = LB + "/uplink-extension/interface/CEM-ACR"
P_K = LB + "/uplink-extension/interface/Loopback"
P_L = LB + "/uplink-extension/interface/MFR"

A = "The backup interface CEM-ACR"
B = "The backup interface Loopback"
C = "The backup interface MFR"
E = "The lisp mobility liveness ttl"
F = "The lisp silent-host pre-auth vlan"
G = "The mpls ldp igp sync delay"
H = "The mpls traffic-eng administrative-weight"
J = "The uplink-extension interface CEM-ACR"
K = "The uplink-extension interface Loopback"
L = "The uplink-extension interface MFR"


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


def _rs_profiles227():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P823", "backup standard", [
        _rule("backup interface CEM-ACR must not exceed 200", P_A,
              _capq("P823", 1, A, [0,10,100,199,200,201,255,200,200,201,0,150,201,200,50], 200)),
        _rule("backup interface Loopback must be at least 1000", P_B,
              _floorq("P823", 2, B, [0,100,999,1000,1001,5000,2147483647,1000,1000,999,1000,10000,2,1001,2000], 1000)),
        _rule("lisp mobility liveness ttl must be a multiple of 10", P_E,
              _multq("P823", 3, E, [10,20,50,100,200,250,2,15,33,255,10,200,7,240,90], 10)),
        _rule("lisp silent-host pre-auth vlan must be exactly 1000", P_F,
              _exactq("P823", 4, F, [1000,1,1000,1000,999,1000,1001,4094,1000,500,1000,2000,1000,1000,2], 1000)),
    ])
    prof("P824", "mpls standard", [
        _rule("mpls ldp igp sync delay must not exceed 30", P_G,
              _capq("P824", 1, G, [5,10,20,29,30,31,60,30,30,31,5,15,31,30,25], 30)),
        _rule("mpls traffic-eng administrative-weight must be at least 1000000", P_H,
              _floorq("P824", 2, H, [0,100,999999,1000000,1000001,5000000,4294967295,1000000,1000000,999999,1000000,10000000,1,1000001,2000000], 1000000)),
        _rule("uplink-extension interface CEM-ACR must be a multiple of 5", P_J,
              _multq("P824", 3, J, [0,5,10,25,100,255,1,7,33,99,0,50,3,254,200], 5)),
        _rule("uplink-extension interface Loopback must be exactly 500", P_K,
              _exactq("P824", 4, K, [500,0,500,500,499,500,501,2147483647,500,250,500,1000,500,500,1], 500)),
    ])
    prof("P825", "uplink-extension standard", [
        _rule("uplink-extension interface MFR must not exceed 1000000", P_L,
              _capq("P825", 1, L, [0,100,1000,999999,1000000,1000001,5000000,2147483647,1000000,500000,1000000,1000001,1,1000001,750000], 1000000)),
        _rule("uplink-extension interface CEM-ACR must be at least 50", P_J,
              _floorq("P825", 2, J, [0,10,49,50,51,100,255,50,50,49,50,200,1,51,75], 50)),
        _rule("lisp silent-host pre-auth vlan must be a multiple of 100", P_F,
              _multq("P825", 3, F, [100,200,500,1000,4000,1,99,150,4094,250,100,3000,33,1000,700], 100)),
        _rule("mpls ldp igp sync delay must be exactly 20", P_G,
              _exactq("P825", 4, G, [20,5,20,20,19,20,21,60,20,10,20,40,20,20,6], 20)),
    ])
    prof("P826", "lisp and backup relation standard", [
        _rule("lisp mobility liveness ttl must be below mpls ldp igp sync delay", [P_E, P_G],
              _pairq("P826", 1, E, G, [(10,40),(30,50),(20,20),(50,30),(2,5),(15,30),(55,60),(45,44),(25,26),(40,60),(12,12),(8,9),(33,32),(18,25),(59,60)])),
        _rule("backup interface Loopback must be a multiple of 1000", P_B,
              _multq("P826", 2, B, [0,1000,2000,5000,10000,1,999,1500,30000,12300,1000,7000,2500,100000,9000], 1000)),
        _rule("mpls traffic-eng administrative-weight must be exactly 100000", P_H,
              _exactq("P826", 3, H, [100000,0,100000,100000,99999,100000,100001,4294967295,100000,50000,100000,200000,100000,100000,1], 100000)),
        _rule("backup interface MFR must not exceed 500000", P_C,
              _capq("P826", 4, C, [0,100,1000,499999,500000,500001,1000000,2147483647,500000,250000,500000,500001,1,500001,400000], 500000)),
    ])
    prof("P827", "loopback backup and uplink standard", [
        _rule("uplink-extension interface Loopback must be at least 10000", P_K,
              _floorq("P827", 1, K, [0,100,9999,10000,10001,50000,2147483647,10000,10000,9999,10000,100000,2,10001,20000], 10000)),
        _rule("backup interface CEM-ACR must be a multiple of 25", P_A,
              _multq("P827", 2, A, [0,25,50,100,250,1,24,26,99,125,0,75,33,254,200], 25)),
        _rule("lisp mobility liveness ttl must not exceed 200", P_E,
              _capq("P827", 3, E, [2,10,100,199,200,201,255,200,200,201,3,150,201,200,50], 200)),
        _rule("uplink-extension interface MFR must be exactly 12345", P_L,
              _exactq("P827", 4, L, [12345,0,12345,12345,12344,12345,12346,2147483647,12345,10000,12345,20000,12345,12345,1], 12345)),
    ])
    prof("P828", "vlan and delay standard", [
        _rule("lisp silent-host pre-auth vlan must be at least 100", P_F,
              _floorq("P828", 1, F, [1,10,99,100,101,1000,4094,100,100,99,100,2000,2,101,500], 100)),
        _rule("mpls ldp igp sync delay must be a multiple of 5", P_G,
              _multq("P828", 2, G, [5,10,15,20,25,30,60,6,7,33,5,15,59,55,40], 5)),
        _rule("backup interface MFR must be at least 2000", P_C,
              _floorq("P828", 3, C, [0,100,1999,2000,2001,5000,2147483647,2000,2000,1999,2000,10000,2,2001,3000], 2000)),
        _rule("mpls traffic-eng administrative-weight must be a multiple of 1000000", P_H,
              _multq("P828", 4, H, [0,1000000,2000000,5000000,10000000,1,999999,1500000,3000000,123456789,0,7000000,2500000,4294967295,9000000], 1000000)),
    ])
    return P


def _rs_profiles_holdout():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P829", "holdout standard", [
        _rule("backup interface CEM-ACR must be at least 50", P_A,
              _floorq("P829", 1, A, [0,5,49,50,51,120,255,50,50,49,50,180,2,51,90], 50)),
        _rule("lisp mobility liveness ttl must be exactly 128", P_E,
              _exactq("P829", 2, E, [128,2,128,128,127,128,129,255,128,64,128,200,128,128,3], 128)),
        _rule("mpls ldp igp sync delay must be at least 15", P_G,
              _floorq("P829", 3, G, [5,10,14,15,16,30,60,15,15,14,15,45,6,16,25], 15)),
        _rule("mpls traffic-eng administrative-weight must not exceed 2000000000", P_H,
              _capq("P829", 4, H, [0,100,1000000,1999999999,2000000000,2000000001,3000000000,4294967295,2000000000,1000000000,2000000000,2000000001,1,2000000001,1500000000], 2000000000)),
    ])
    prof("P830", "holdout relation standard", [
        _rule("lisp silent-host pre-auth vlan must be below mpls traffic-eng administrative-weight", [P_F, P_H],
              _pairq("P830", 1, F, H, [(100,1000),(500,2000),(1000,1000),(2000,500),(1,2),(100,200),(3000,4000000),(450,44),(150,300),(900,1200),(250,250),(80,90),(4000,5000),(330,320),(120,600)])),
        _rule("backup interface Loopback must be exactly 777", P_B,
              _exactq("P830", 2, B, [777,0,777,777,776,777,778,2147483647,777,500,777,1000,777,777,1], 777)),
        _rule("uplink-extension interface Loopback must be a multiple of 10000", P_K,
              _multq("P830", 3, K, [0,10000,20000,50000,100000,1,9999,15000,30000,12345,0,70000,25000,2147483647,90000], 10000)),
        _rule("uplink-extension interface CEM-ACR must not exceed 180", P_J,
              _capq("P830", 4, J, [0,10,100,179,180,181,255,180,180,181,0,150,181,180,50], 180)),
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
    if not batch_guard("rs_loopback", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = _rs_records(_rs_profiles227(), "V227-RS", "rs227",
                          "template_instance_v227", facts, revs)
    records, n_dedup = dedupe(records, all_prompts(
        exclude=PARTS / "rs_loopback.jsonl"))
    assert_train_clean(records, "rs_loopback")
    assign_splits(records, quota=24)
    write_part("rs_loopback", records)
    return report("rs_loopback", {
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
    out = _rs_records(_rs_profiles_holdout(), "V227-HRS", "hrs227",
                      "template_instance_v227_holdout", facts, revs)
    for r in out:
        r["split"] = "held_out_v227"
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
PART_NAMES = ("rs_loopback",)


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v227 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v227]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v227 parts")
    train_add = sorted((r for r in all_v227 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v227 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v227_additions.jsonl", train_add),
                        ("dev_v227_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/home/hatch/workspace/goals/small-ai-model-for-networking/hidden_files/v227cov/{out_name}")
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
    # v92 added no files (probe-stopped tranche); v93-v226 follow
    for n in range(93, 227):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before227.json")
    after = coverage(base_files + [CORPUS / "train_v227_additions.jsonl",
                                   CORPUS / "dev_v227_additions.jsonl"],
                     "after227.json")
    addendum = {
        "corpus":  "v227 additions (tranche 224, DEPTH, RS, "
                   "Loopback interface-native profiles P823-P828 only; "
                   "train/dev only; benchmark v1, corpora v1-v226 "
                   "and holdouts v3-v226 frozen, untouched; no new "
                   "combined file — the v3 combined train remains "
                   "the checkpoint)",
        "generator": "gen_corpus_v227.py",
        "plan": "yang-learn/CORPUS_V227_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V227_LOG.md",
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
        "held_out_v227": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v227.jsonl",
            "overlap":  "zero prompts shared with any v1-v227 "
                        "train/dev file, holdout-v3..v226 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v227_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68248,
            "before_v227_raw": before["covered_strict_count"],
            "before_v227_normalized":
                before["covered_strict_normalized"],
            "with_v227_additions_raw": after["covered_strict_count"],
            "with_v227_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note":  "not computed in this build (same as v4-v226): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "RS verdicts via in-generator declarative "
                      "predicates over pyang facts (v3-v5, v23, "
                      "v25, v27, v29, v31, v33, v44, v46, v62, v64, "
                      "v66, v68, v70, v73, v75, v77, v79, v81, v83, v85, v87, v89, v91, v94, v96, v99, v101, v103, v105, v107, v109, v111, v113, v115, v117, v119, v121, v123, v125, v127, v129, v131, v133, v135, v137, v139, v141, v143, v145, v147, v149, v151, v153, v155, v157, v159, v161, v163, v165, v167, v169, v171, v173, v175, v177, v179, v181, v183, v185, v187, v189, v195, v197, v199, v201, v203, v205, v207, v209, v211, v213, v215, v217, v219, v221, v223, v225 method); every batch independently "
                      "verified by fresh checker code "
                      "(verify_v227_rs.py, verify_v227_holdout.py) "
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
            "SR/TE states (v95), and the isis authentication-lan "
            "mode/options class rejects SR/TE after-states "
            "(v97), and the 33 NO-GO "
            "Loopback classes of the v226 probe were "
            "excluded at plan time. Extending the library requires "
            "re-validating all prior verdicts and was NOT done.",
            "VRF_DEF_MUST: static routes under ip/route/vrf "
            "require a full /native/vrf definition subtree to "
            "satisfy a cross-tree must; VRF route variants remain "
            "out of IV/SR/TE scope.",
            "NO_RENDERER: no deterministic CLI renderer exists "
            "for the new families, so PV was skipped for them."]}
    (CORPUS / "manifest_v227_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v227": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "rs_loopback": gen_rs}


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
