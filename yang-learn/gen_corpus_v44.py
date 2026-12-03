#!/usr/bin/env python3
"""Corpus v44 generator — DEPTH tranche 42 (RS, IS-IS rest-of-tree
profiles).

Plan: yang-learn/CORPUS_V44_PLAN.md. Corpus v1–v43 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v44/*.jsonl,
corpus/holdout_v44.jsonl, corpus/train_v44_additions.jsonl,
corpus/dev_v44_additions.jsonl, corpus/manifest_v44_addendum.json.

RS method is v23/v25/v27/v29/v31/v33/v36/v38/v40/v42's, unchanged:
hand-authored deployment profiles (P111–P116 train, P117/P118
holdout) embedded in the prompt; each rule is a declarative
predicate over IS-IS rest-of-tree leaves whose base facts come
ONLY from pyang (wide load, via gen_corpus_v4.wide_facts). Two of
the v43 §1 paths are TRANSPARENT paths (choice/case segments
elided); source modules are resolved through the
transparent→full path index (the v43 _src_for pattern). Profile
verdicts are computed by the in-generator predicates and
re-evaluated independently by verify_v44_rs.py /
verify_v44_holdout.py (fresh code that parses the rule text and
tested value(s) back out of each prompt). Holdout-v44
(P117/P118) is generated BEFORE the train part and its profile
ids never appear in train/dev (asserted). Every profile targets
at least four DISTINCT leaves (the v23 P32 collision lesson).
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
PARTS = CORPUS / "parts_v44"
HOLDOUT_FILE = CORPUS / "holdout_v44.jsonl"

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v44_" not in p.name and p.name != "holdout_v44.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v44":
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
    """Holdout profiles P117/P118 never appear in train/dev."""
    for r in records:
        blob = r["prompt"] + r["completion"]
        for pid in ("P117", "P118"):
            if f"profile {pid}" in blob:
                raise SystemExit(
                    f"{where}: record {r['id']} uses holdout "
                    f"profile {pid}")


# ------------------------------------------------- source resolution
_TRANSP_INDEX: dict = {}


def _src_for(paths, facts, revs):
    """Resolve transparent paths to full schema paths (v43
    pattern), then take their source modules."""
    if not _TRANSP_INDEX:
        for full, f in facts.items():
            _TRANSP_INDEX.setdefault(f["transp"], full)
    fulls = []
    for p in paths:
        full = _TRANSP_INDEX.get(p)
        if full is None:
            return {"modules": V4.src_modules_any([p], revs)}
        fulls.append(full)
    return {"modules": V4.src_modules(fulls, facts, revs)}


# ------------------------------------------------------------ IS-IS paths
# The 22 v43 §1 range classes, transparent paths verbatim from
# gen_corpus_v43.py's RANGE_SPECS (plan §1).
P_PRIO = "/native/router/isis/priority"
P_MAXP = "/native/router/isis/maximum-paths"
P_ADJ = "/native/router/isis/adjacency/stagger/init-number"
P_PRCI = "/native/router/isis/prc-interval/interval"
P_PRCW = "/native/router/isis/prc-interval/initial-wait"
P_PRCM = "/native/router/isis/prc-interval/minimum-wait"
P_LTX = "/native/router/isis/lsp-fast-flooding/max-lsp-tx"
P_DLY = "/native/router/isis/lsp-fast-flooding/remote-psnp-delay"
P_DIP = "/native/router/isis/distance/ip-distance/number"
P_DCL = "/native/router/isis/distance/clns-distance/number"
P_UQD = "/native/router/isis/update-queue-depth"
P_SKE = "/native/router/isis/skeptical/interval"
P_ULO = ("/native/router/isis/uloop-ribupdate/microloop/avoidance"
         "/rib-update-delay")
P_MSI = "/native/router/isis/mpls/traffic-eng/scanner/interval"
P_MSF = ("/native/router/isis/mpls/traffic-eng/scanner/max-flash"
         "/max-flash-value")
P_RMN = "/native/router/isis/redistribute/maximum-prefix/number"
P_RTH = ("/native/router/isis/redistribute/maximum-prefix"
         "/threshold-value")
P_RCM = "/native/router/isis/redistribute/connected/metric"
P_TBD = ("/native/router/isis/fast-reroute/tie-break/level-1"
         "/downstream")
P_TMM = ("/native/router/isis/fast-reroute/ti-lfa/level-1"
         "/maximum-metric")
P_SSA = "/native/router/isis/set-sa-bit/intervals/maximum"
P_DTH = ("/native/router/isis/distribute/link-state"
         "/link-state-only-levels/throttle")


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
    return [(f"IS-IS is configured with {noun_a} {a} and {noun_b} "
             f"{b} (scenario {i + 1}). Is that allowed?", a < b,
             f"profile {pid} rule ({ri}) requires the {noun_a} to "
             f"be below the {noun_b}; {a} "
             f"{'is below' if a < b else 'is not below'} {b}")
            for i, (a, b) in enumerate(pairs)]


PRIO = "The IS-IS priority"
MAXP = "The IS-IS maximum-paths"
ADJ = "The IS-IS adjacency stagger init-number"
PRCI = "The IS-IS prc-interval interval"
PRCW = "The IS-IS prc-interval initial-wait"
PRCM = "The IS-IS prc-interval minimum-wait"
LTX = "The IS-IS lsp-fast-flooding max-lsp-tx"
DLY = "The IS-IS lsp-fast-flooding remote-psnp-delay"
DIP = "The IS-IS distance ip-distance number"
DCL = "The IS-IS distance clns-distance number"
UQD = "The IS-IS update-queue-depth"
SKE = "The IS-IS skeptical interval"
ULO = "The IS-IS uloop-ribupdate microloop avoidance rib-update-delay"
MSI = "The IS-IS mpls traffic-eng scanner interval"
MSF = "The IS-IS mpls traffic-eng scanner max-flash max-flash-value"
RMN = "The IS-IS redistribute maximum-prefix number"
RTH = "The IS-IS redistribute maximum-prefix threshold-value"
RCM = "The IS-IS redistribute connected metric"
TBD = "The IS-IS fast-reroute tie-break level-1 downstream"
TMM = "The IS-IS fast-reroute ti-lfa level-1 maximum-metric"
SSA = "The IS-IS set-sa-bit intervals maximum"
DTH = "The IS-IS distribute link-state link-state-only-levels throttle"


def _rs_profiles44():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P111", "isis rest core standard", [
        _rule("IS-IS priority must not exceed 100", P_PRIO,
              _capq("P111", 1, PRIO, [0,1,10,50,99,100,101,110,127,100,50,100,120,5,101], 100)),
        _rule("IS-IS maximum-paths must be at least 4", P_MAXP,
              _floorq("P111", 2, MAXP, [1,2,3,4,5,8,16,32,4,4,3,4,20,2,5], 4)),
        _rule("IS-IS adjacency stagger init-number must not exceed 32", P_ADJ,
              _capq("P111", 3, ADJ, [2,5,10,20,31,32,33,40,64,32,16,32,50,3,33], 32)),
        _rule("IS-IS prc-interval interval must be at least 10", P_PRCI,
              _floorq("P111", 4, PRCI, [1,2,5,9,10,11,30,60,120,10,10,9,10,90,3], 10)),
    ])
    prof("P112", "isis rest timers standard", [
        _rule("IS-IS prc-interval initial-wait must not exceed 60000", P_PRCW,
              _capq("P112", 1, PRCW, [1,100,1000,5000,59999,60000,60001,90000,120000,60000,30000,60000,100000,500,60001], 60000)),
        _rule("IS-IS prc-interval minimum-wait must be at least 500", P_PRCM,
              _floorq("P112", 2, PRCM, [1,10,100,499,500,501,1000,5000,120000,500,500,499,500,10000,250], 500)),
        _rule("IS-IS lsp-fast-flooding max-lsp-tx must not exceed 1000", P_LTX,
              _capq("P112", 3, LTX, [33,50,100,500,999,1000,1001,2000,5000,1000,250,1000,3000,40,1001], 1000)),
        _rule("IS-IS lsp-fast-flooding remote-psnp-delay must be at least 100", P_DLY,
              _floorq("P112", 4, DLY, [1,10,50,99,100,101,500,1000,10000,100,100,99,100,5000,25], 100)),
    ])
    prof("P113", "isis rest distance standard", [
        _rule("IS-IS distance ip-distance number must not exceed 200", P_DIP,
              _capq("P113", 1, DIP, [1,10,50,100,199,200,201,220,255,200,150,200,240,5,201], 200)),
        _rule("IS-IS distance clns-distance number must be at least 50", P_DCL,
              _floorq("P113", 2, DCL, [1,5,10,49,50,51,100,200,255,50,50,49,50,150,25], 50)),
        _rule("IS-IS update-queue-depth must not exceed 100000", P_UQD,
              _capq("P113", 3, UQD, [1,100,1000,5000,99999,100000,100001,1000000,2147483647,100000,50000,100000,500000,10,100001], 100000)),
        _rule("IS-IS skeptical interval must be at least 60", P_SKE,
              _floorq("P113", 4, SKE, [0,1,10,59,60,61,100,720,1440,60,60,59,60,1000,30], 60)),
    ])
    prof("P114", "isis rest scanner standard", [
        _rule("IS-IS uloop-ribupdate microloop avoidance rib-update-delay must not exceed 100000", P_ULO,
              _capq("P114", 1, ULO, [1,100,1000,10000,99999,100000,100001,300000,600000,100000,50000,100000,200000,500,100001], 100000)),
        _rule("IS-IS mpls traffic-eng scanner interval must be at least 5", P_MSI,
              _floorq("P114", 2, MSI, [1,2,3,4,5,6,10,30,60,5,5,4,5,45,2], 5)),
        _rule("IS-IS mpls traffic-eng scanner max-flash max-flash-value must not exceed 100", P_MSF,
              _capq("P114", 3, MSF, [0,1,10,50,99,100,101,150,200,100,25,100,175,5,101], 100)),
        _rule("IS-IS redistribute maximum-prefix number must be at least 1000", P_RMN,
              _floorq("P114", 4, RMN, [1,10,100,999,1000,1001,5000,100000,4294967295,1000,1000,999,1000,50000,500], 1000)),
    ])
    prof("P115", "isis rest reroute standard", [
        _rule("IS-IS redistribute maximum-prefix threshold-value must not exceed 75", P_RTH,
              _capq("P115", 1, RTH, [1,5,10,25,74,75,76,80,90,100,75,75,74,75,85], 75)),
        _rule("IS-IS redistribute connected metric must be at least 100", P_RCM,
              _floorq("P115", 2, RCM, [0,1,10,99,100,101,500,1000,4261412864,100,100,99,100,5000,50], 100)),
        _rule("IS-IS fast-reroute tie-break level-1 downstream must not exceed 100", P_TBD,
              _capq("P115", 3, TBD, [1,5,10,50,99,100,101,150,255,100,20,100,200,2,101], 100)),
        _rule("IS-IS fast-reroute ti-lfa level-1 maximum-metric must be at least 1000", P_TMM,
              _floorq("P115", 4, TMM, [1,10,100,999,1000,1001,10000,100000,4294967295,1000,1000,999,1000,54321,500], 1000)),
    ])
    prof("P116", "isis rest relation standard", [
        _rule("the IS-IS prc-interval interval must be below the IS-IS prc-interval initial-wait", [P_PRCI, P_PRCW],
              _pairq("P116", 1, "IS-IS prc-interval interval", "IS-IS prc-interval initial-wait",
                     [(1,120000),(60,60),(30,10),(1,2),(10,10),(10,11),(11,10),(120,120),(5,5000),(100,5),(30,6000),(90,30),(1,60000),(120,1),(45,46)])),
        _rule("IS-IS set-sa-bit intervals maximum must be a multiple of 100", P_SSA,
              _multq("P116", 2, SSA, [100,200,500,1000,3600,1,10,50,150,250,100,300,99,700,3599], 100)),
        _rule("IS-IS distribute link-state link-state-only-levels throttle must not exceed 15", P_DTH,
              _capq("P116", 3, DTH, [5,6,7,10,14,15,16,17,18,20,15,15,14,15,19], 15)),
        _rule("IS-IS maximum-paths must be exactly 16", P_MAXP,
              _exactq("P116", 4, MAXP, [16,1,16,16,15,16,17,32,16,2,16,8,16,16,24], 16)),
    ])
    return P


def _rs_profiles_holdout():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P117", "isis rest reserved standard", [
        _rule("IS-IS priority must be at least 20", P_PRIO,
              _floorq("P117", 1, PRIO, [0,1,5,19,20,21,50,100,127,20,20,19,20,75,10], 20)),
        _rule("IS-IS lsp-fast-flooding max-lsp-tx must be at least 500", P_LTX,
              _floorq("P117", 2, LTX, [33,50,100,499,500,501,1000,2500,5000,500,500,499,500,2000,250], 500)),
        _rule("IS-IS redistribute maximum-prefix threshold-value must be at least 30", P_RTH,
              _floorq("P117", 3, RTH, [1,5,10,29,30,31,50,75,100,30,30,29,30,60,15], 30)),
        _rule("IS-IS skeptical interval must not exceed 720", P_SKE,
              _capq("P117", 4, SKE, [0,10,100,500,719,720,721,1000,1440,720,360,720,900,1,721], 720)),
    ])
    prof("P118", "isis rest holdout relation standard", [
        _rule("the IS-IS lsp-fast-flooding max-lsp-tx must be below the IS-IS redistribute maximum-prefix number", [P_LTX, P_RMN],
              _pairq("P118", 1, "IS-IS lsp-fast-flooding max-lsp-tx", "IS-IS redistribute maximum-prefix number",
                     [(33,4294967295),(1000,1000),(500,100),(33,34),(100,100),(100,101),(101,100),(5000,5000),(50,50000),(5000,50),(250,100000),(4000,1000),(33,123456),(5000,33),(999,1000)])),
        _rule("IS-IS maximum-paths must not exceed 24", P_MAXP,
              _capq("P118", 2, MAXP, [1,2,4,8,23,24,25,28,30,32,24,24,23,24,27], 24)),
        _rule("IS-IS uloop-ribupdate microloop avoidance rib-update-delay must not exceed 50000", P_ULO,
              _capq("P118", 3, ULO, [1,100,1000,10000,49999,50000,50001,100000,600000,50000,25000,50000,75000,500,50001], 50000)),
        _rule("IS-IS distribute link-state link-state-only-levels throttle must be at least 8", P_DTH,
              _floorq("P118", 4, DTH, [5,6,7,8,9,10,15,20,8,8,7,8,12,6,18], 8)),
    ])
    return P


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
    if not batch_guard("rs_isis_rest", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = _rs_records(_rs_profiles44(), "V44-RS", "rs44",
                          "template_instance_v44", facts, revs)
    records, n_dedup = dedupe(records, all_prompts(
        exclude=PARTS / "rs_isis_rest.jsonl"))
    assert_train_clean(records, "rs_isis_rest")
    assign_splits(records, quota=24)
    write_part("rs_isis_rest", records)
    return report("rs_isis_rest", {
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
    out = _rs_records(_rs_profiles_holdout(), "V44-HRS", "hrs44",
                      "template_instance_v44_holdout", facts, revs)
    for r in out:
        r["split"] = "held_out_v44"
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
PART_NAMES = ("rs_isis_rest",)


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v44 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v44]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v44 parts")
    train_add = sorted((r for r in all_v44 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v44 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v44_additions.jsonl", train_add),
                        ("dev_v44_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/tmp/v44cov/{out_name}")
        cov_out.parent.mkdir(parents=True, exist_ok=True)
        cmd = [sys.executable, str(HERE / "v3_coverage.py"),
               "--cache", str(V4.COV_CACHE),
               "--files"] + [str(f) for f in files] + \
              ["--out", str(cov_out)]
        subprocess.run(cmd, check=True, capture_output=True,
                       text=True)
        return json.loads(cov_out.read_text())

    base_files = [CORPUS / "train_v3_combined.jsonl"]
    for n in range(4, 44):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before44.json")
    after = coverage(base_files + [CORPUS / "train_v44_additions.jsonl",
                                   CORPUS / "dev_v44_additions.jsonl"],
                     "after44.json")
    addendum = {
        "corpus":  "v44 additions (tranche 42, DEPTH, RS, IS-IS "
                   "rest-of-tree profiles P111-P116 only; train/dev "
                   "only; benchmark v1, corpora v1-v43 and holdouts "
                   "v3-v43 frozen, untouched; no new combined file "
                  "— the v3 combined train remains the checkpoint)",
        "generator": "gen_corpus_v44.py",
        "plan": "yang-learn/CORPUS_V44_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V44_LOG.md",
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
        "held_out_v44": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v44.jsonl",
            "overlap":  "zero prompts shared with any v1-v44 "
                        "train/dev file, holdout-v3..v43 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v44_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68248,
            "before_v44_raw": before["covered_strict_count"],
            "before_v44_normalized":
                before["covered_strict_normalized"],
            "with_v44_additions_raw": after["covered_strict_count"],
            "with_v44_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note":  "not computed in this build (same as v4-v43): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "RS verdicts via in-generator declarative "
                      "predicates over pyang facts (v3-v5, v23, "
                      "v25, v27, v29, v31, v33, v42 method); every "
                      "batch independently verified by fresh "
                      "checker code (verify_v44_rs.py, "
                      "verify_v44_holdout.py) that re-evaluates "
                      "each verdict by parsing the rule text and "
                      "tested value(s) out of the prompt; all "
                      "additions prompt-deduped against every "
                      "earlier split, part and holdout",
        "blockers": [
            "B1: Cisco-IOS-XE-bgp (and Cisco-IOS-XE-rip) are "
            "absent from the scoped yangson library, so no "
            "BGP/RIP instance could be arbitrated; BGP/RIP remain "
            "PM-only. Extending the library requires "
            "re-validating all prior verdicts and was NOT done.",
            "VRF_DEF_MUST: static routes under ip/route/vrf "
            "require a full /native/vrf definition subtree to "
            "satisfy a cross-tree must; VRF route variants remain "
            "out of IV/SR/TE scope.",
            "NO_RENDERER: no deterministic CLI renderer exists "
            "for the new families, so PV was skipped for them."]}
    (CORPUS / "manifest_v44_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v44": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "rs_isis_rest": gen_rs}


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
