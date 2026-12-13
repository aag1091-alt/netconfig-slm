#!/usr/bin/env python3
"""Corpus v253 generator — DEPTH tranche 250 (RS, LISP
interface-native profiles).

Plan: yang-learn/CORPUS_V253_PLAN.md. Corpus v1–v252 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v253/*.jsonl,
corpus/holdout_v253.jsonl, corpus/train_v253_additions.jsonl,
corpus/dev_v253_additions.jsonl, corpus/manifest_v253_addendum.json.

RS method is v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44/v46/v48/v50/v54/
v56/v58/v60/v62/v64/v66/v68/v70/v73/v75/v77/v79/v81/v83/v85/v87/v89/
v91/v94/v96/v99/v101/v103/v105/v107/v109/v111/v113/v115/v117/v119/
v121/v123/v125/v127/v129/v131/v133/v135/v137/v139/v141/v143/v145/v147/
v149/v151/v153/v155/v157/v159/v161/v163/v165/v167/v169/v171/v173/v175/
v177/v179-v251's, unchanged:
hand-authored deployment profiles (P919–P924 train, P925/P926
holdout) embedded in the prompt; each rule is a declarative
predicate over LISP interface-native leaves whose base facts
come ONLY from pyang (wide load, via gen_corpus_v4.wide_facts /
the v252 classes() table). Source modules are resolved through
the transparent-to-full path index with a src_modules_any
fallback (the v45 _src_for pattern). Profile verdicts are
computed by the in-generator predicates and re-evaluated
independently by verify_v253_rs.py / verify_v253_holdout.py
(fresh code that parses the rule text and tested value(s) back
out of each prompt). Holdout-v253 (P925/P926) is generated
BEFORE the train part and its profile ids never appear in
train/dev (asserted). Every profile targets at least four
DISTINCT leaves (the v23 P32 collision lesson). Supply note
(plan section 1): the v252 in-scope GO set carries 9 range
classes; this tranche RS-targets all 9 (the 45 deferred
isis/ipv6-subtree GO classes keep their deferred status and
the 22 NO-GO classes stay excluded); with 9 leaves in scope,
leaves are necessarily reused ACROSS profiles — the v179/v249
precedent — each time with a DIFFERENT predicate+threshold,
never within one profile; disclosed in the plan.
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
PARTS = CORPUS / "parts_v253"
HOLDOUT_FILE = CORPUS / "holdout_v253.jsonl"

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v253_" not in p.name and p.name != "holdout_v253.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v253":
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
    """Holdout profiles P925/P926 never appear in train/dev."""
    for r in records:
        blob = r["prompt"] + r["completion"]
        for pid in ("P925", "P926"):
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


# ------------------------------------------------- v252 paths
# The 9 RS-targeted range leaves (plan section 1) — the whole
# v252 in-scope range supply, transparent paths verbatim from
# the v252 classes() table (re-derived 2026-12-12: exactly 11
# classes, 9 range / 2 enumeration, matching the v252 section 1
# in-scope counts).
DI = "/native/interface/LISP"
P_A = DI + "/backup/interface/CEM-ACR"
P_B = DI + "/backup/interface/Loopback"
P_C = DI + "/backup/interface/MFR"
P_D = DI + "/cts/role-based/sgt-map/sgt"
P_E = DI + "/cts/role-based/sgt-map/vlanid/id"
P_F = DI + "/cts/role-based/sgt-map/vlanid/sgt"
P_G = DI + "/uplink-extension/interface/CEM-ACR"
P_H = DI + "/uplink-extension/interface/Loopback"
P_I = DI + "/uplink-extension/interface/MFR"

A = "The backup interface CEM-ACR"
B = "The backup interface Loopback"
C = "The backup interface MFR"
D = "The CTS role-based sgt-map sgt"
E = "The CTS role-based sgt-map vlanid id"
F = "The CTS role-based sgt-map vlanid sgt"
G = "The uplink-extension interface CEM-ACR"
H = "The uplink-extension interface Loopback"
I = "The uplink-extension interface MFR"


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


def _rs_profiles253():
    PROFS = []
    def prof(pid, title, rules):
        PROFS.append({"pid": pid, "title": title, "rules": rules})
    prof("P919", "LISP backup standard", [
        _rule("backup interface CEM-ACR must not exceed 200", P_A,
              _capq("P919", 1, A, [0,10,100,199,200,201,250,255,200,150,200,201,5,201,175], 200)),
        _rule("backup interface Loopback must be at least 100", P_B,
              _floorq("P919", 2, B, [0,1,99,100,101,1000,2147483647,100,100,99,100,5000,2,101,500], 100)),
        _rule("backup interface MFR must be a multiple of 5", P_C,
              _multq("P919", 3, C, [0,5,100,1000,10000,1,99,123,1000,5005,5,200,77,2147483645,900], 5)),
        _rule("uplink-extension interface CEM-ACR must be exactly 100", P_G,
              _exactq("P919", 4, G, [100,0,100,100,99,100,101,255,100,50,100,200,100,100,1], 100)),
    ])
    prof("P920", "LISP uplink standard", [
        _rule("uplink-extension interface CEM-ACR must not exceed 200", P_G,
              _capq("P920", 1, G, [0,10,100,199,200,201,250,255,200,150,200,201,5,201,175], 200)),
        _rule("uplink-extension interface Loopback must be at least 100", P_H,
              _floorq("P920", 2, H, [0,1,99,100,101,1000,2147483647,100,100,99,100,5000,2,101,500], 100)),
        _rule("uplink-extension interface MFR must be a multiple of 5", P_I,
              _multq("P920", 3, I, [0,5,100,1000,10000,1,99,123,1000,5005,5,200,77,2147483645,900], 5)),
        _rule("backup interface CEM-ACR must be exactly 50", P_A,
              _exactq("P920", 4, A, [50,0,50,50,49,50,51,255,50,25,50,100,50,50,1], 50)),
    ])
    prof("P921", "LISP cts standard", [
        _rule("CTS role-based sgt-map sgt must not exceed 60000", P_D,
              _capq("P921", 1, D, [2,10,100,1000,59999,60000,60001,65519,60000,30000,60000,60001,3,60001,45000], 60000)),
        _rule("CTS role-based sgt-map vlanid id must be at least 100", P_E,
              _floorq("P921", 2, E, [1,2,99,100,101,1000,4094,100,100,99,100,2000,3,101,500], 100)),
        _rule("CTS role-based sgt-map vlanid sgt must be a multiple of 5", P_F,
              _multq("P921", 3, F, [5,10,100,1000,10000,3,99,123,1000,5005,5,200,77,65520,900], 5)),
        _rule("uplink-extension interface Loopback must be exactly 1000", P_H,
              _exactq("P921", 4, H, [1000,0,1000,1000,999,1000,1001,2147483647,1000,500,1000,2000,1000,1000,1], 1000)),
    ])
    prof("P922", "LISP vlan standard", [
        _rule("CTS role-based sgt-map vlanid id must not exceed 4000", P_E,
              _capq("P922", 1, E, [1,100,1000,3999,4000,4001,4094,4000,2000,4000,4001,2,4001,3000,1500], 4000)),
        _rule("CTS role-based sgt-map vlanid sgt must be at least 1000", P_F,
              _floorq("P922", 2, F, [2,10,999,1000,1001,5000,65521,1000,1000,999,1000,10000,3,1001,2000], 1000)),
        _rule("CTS role-based sgt-map sgt must be a multiple of 10", P_D,
              _multq("P922", 3, D, [10,20,100,1000,10000,3,99,123,1000,5005,10,200,77,65510,900], 10)),
        _rule("uplink-extension interface MFR must be exactly 1000", P_I,
              _exactq("P922", 4, I, [1000,0,1000,1000,999,1000,1001,2147483647,1000,500,1000,2000,1000,1000,1], 1000)),
    ])
    prof("P923", "LISP relation standard", [
        _rule("backup interface CEM-ACR must be below uplink-extension interface CEM-ACR", [P_A, P_G],
              _pairq("P923", 1, A, G, [(10,100),(100,200),(50,50),(200,100),(0,1),(255,255),(30,250),(120,119),(5,10),(99,100),(200,200),(1,2),(150,151),(80,79),(0,255)])),
        _rule("backup interface Loopback must be a multiple of 100", P_B,
              _multq("P923", 2, B, [0,100,1000,10000,100000,1,99,150,1000,5005,100,200,77,2147483600,900], 100)),
        _rule("uplink-extension interface MFR must not exceed 2000000", P_I,
              _capq("P923", 3, I, [0,100,1000,1999999,2000000,2000001,5000000,2147483647,2000000,1000000,2000000,2000001,1,2000001,1500000], 2000000)),
        _rule("backup interface MFR must be exactly 250", P_C,
              _exactq("P923", 4, C, [250,0,250,250,249,250,251,2147483647,250,125,250,500,250,250,1], 250)),
    ])
    prof("P924", "LISP strict standard", [
        _rule("backup interface Loopback must be below uplink-extension interface Loopback", [P_B, P_H],
              _pairq("P924", 1, B, H, [(100,400),(300,1200),(50,100),(600,400),(200,200),(0,1),(1000,2000),(450,440),(150,300),(900,1200),(250,250),(80,90),(500,1000),(330,320),(120,600)])),
        _rule("backup interface MFR must be at least 500", P_C,
              _floorq("P924", 2, C, [0,100,499,500,501,1000,2147483647,500,500,499,500,5000,2,501,1000], 500)),
        _rule("CTS role-based sgt-map sgt must be exactly 5000", P_D,
              _exactq("P924", 3, D, [5000,2,5000,5000,4999,5000,5001,65519,5000,2500,5000,10000,5000,5000,3], 5000)),
        _rule("CTS role-based sgt-map vlanid id must be a multiple of 10", P_E,
              _multq("P924", 4, E, [10,20,100,200,1000,3,99,123,200,1005,10,150,77,4090,90], 10)),
    ])
    return PROFS


def _rs_profiles_holdout253():
    PROFS = []
    def prof(pid, title, rules):
        PROFS.append({"pid": pid, "title": title, "rules": rules})
    prof("P925", "LISP holdout standard", [
        _rule("backup interface Loopback must be a multiple of 1000", P_B,
              _multq("P925", 1, B, [0,1000,2000,5000,32000,1,999,1500,30000,12300,1000,7000,2500,63999,9000], 1000)),
        _rule("uplink-extension interface CEM-ACR must be at least 50", P_G,
              _floorq("P925", 2, G, [0,10,49,50,51,100,255,50,50,49,50,200,1,51,75], 50)),
        _rule("uplink-extension interface MFR must be a multiple of 100", P_I,
              _multq("P925", 3, I, [100,200,1000,10000,25500,1,999,1500,30000,12300,100,700,2500,65499,9000], 100)),
        _rule("backup interface CEM-ACR must be exactly 200", P_A,
              _exactq("P925", 4, A, [200,0,200,200,199,200,201,255,200,100,200,250,200,200,1], 200)),
    ])
    prof("P926", "LISP holdout relation standard", [
        _rule("backup interface MFR must be below uplink-extension interface MFR", [P_C, P_I],
              _pairq("P926", 1, C, I, [(1,5),(2,10),(5,5),(10,4),(3,20),(1,2),(20,200),(15,14),(5,30),(9,120),(25,25),(8,9),(10,100),(13,12),(2,60)])),
        _rule("uplink-extension interface Loopback must not exceed 100000", P_H,
              _capq("P926", 2, H, [0,100,1000,99999,100000,100001,200000,2147483647,100000,50000,100000,100001,1,100001,75000], 100000)),
        _rule("CTS role-based sgt-map vlanid sgt must be at least 5000", P_F,
              _floorq("P926", 3, F, [2,100,4999,5000,5001,10000,65521,5000,5000,4999,5000,20000,3,5001,10000], 5000)),
        _rule("CTS role-based sgt-map vlanid id must be exactly 2000", P_E,
              _exactq("P926", 4, E, [2000,1,2000,2000,1999,2000,2001,4094,2000,1000,2000,3000,2000,2000,2], 2000)),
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
    if not batch_guard("rs_lisp", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = _rs_records(_rs_profiles253(), "V253-RS", "rs253",
                          "template_instance_v253", facts, revs)
    records, n_dedup = dedupe(records, all_prompts(
        exclude=PARTS / "rs_lisp.jsonl"))
    assert_train_clean(records, "rs_lisp")
    assign_splits(records, quota=24)
    write_part("rs_lisp", records)
    return report("rs_lisp", {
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
    out = _rs_records(_rs_profiles_holdout253(), "V253-HRS", "hrs253",
                      "template_instance_v253_holdout", facts, revs)
    for r in out:
        r["split"] = "held_out_v253"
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
PART_NAMES = ("rs_lisp",)


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v253 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v253]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v253 parts")
    train_add = sorted((r for r in all_v253 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v253 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v253_additions.jsonl", train_add),
                        ("dev_v253_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/home/hatch/workspace/goals/small-ai-model-for-networking/hidden_files/v253cov/{out_name}")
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
    # v235 added no files (probe-stopped tranche); v236-v252 follow
    for n in range(93, 235):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    for n in range(236, 253):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before253.json")
    after = coverage(base_files + [CORPUS / "train_v253_additions.jsonl",
                                   CORPUS / "dev_v253_additions.jsonl"],
                     "after253.json")
    addendum = {
        "corpus":  "v253 additions (tranche 250, DEPTH, RS, "
                   "LISP interface-native profiles P919-P924 only; "
                   "train/dev only; benchmark v1, corpora v1-v252 "
                   "and holdouts v3-v252 frozen, untouched; no new "
                   "combined file — the v3 combined train remains "
                   "the checkpoint)",
        "generator": "gen_corpus_v253.py",
        "plan": "yang-learn/CORPUS_V253_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V253_LOG.md",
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
        "held_out_v253": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v253.jsonl",
            "overlap":  "zero prompts shared with any v1-v253 "
                        "train/dev file, holdout-v3..v252 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v253_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68250,
            "before_v253_raw": before["covered_strict_count"],
            "before_v253_normalized":
                before["covered_strict_normalized"],
            "with_v253_additions_raw": after["covered_strict_count"],
            "with_v253_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note":  "not computed in this build (same as v4-v252): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "RS verdicts via in-generator declarative "
                      "predicates over pyang facts (v3-v5, v23, "
                      "v25, v27, v29, v31, v33, v44, v46, v62, v64, "
                      "v66, v68, v70, v73, v75, v77, v79, v81, v83, v85, v87, v89, v91, v94, v96, v99, v101, v103, v105, v107, v109, v111, v113, v115, v117, v119, v121, v123, v125, v127, v129, v131, v133, v135, v137, v139, v141, v143, v145, v147, v149, v151, v153, v155, v157, v159, v161, v163, v165, v167, v169, v171, v173, v175, v177, v179-v251 method); every batch independently "
                      "verified by fresh checker code "
                      "(verify_v253_rs.py, verify_v253_holdout.py) "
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
    (CORPUS / "manifest_v253_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v253": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "rs_lisp": gen_rs}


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
