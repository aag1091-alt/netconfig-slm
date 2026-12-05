#!/usr/bin/env python3
"""Corpus v83 generator — DEPTH tranche 81 (RS, clock profiles).

Plan: yang-learn/CORPUS_V83_PLAN.md. Corpus v1–v82 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v83/*.jsonl,
corpus/holdout_v83.jsonl, corpus/train_v83_additions.jsonl,
corpus/dev_v83_additions.jsonl, corpus/manifest_v83_addendum.json.

RS method is v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44/v46/v62/
v64/v66/v68/v70/v73/v75/v77/v79/v81's, unchanged: hand-authored
deployment profiles (P255–P260 train, P261/P262 holdout) embedded
in the prompt; each rule is a declarative predicate over clock
leaves whose base facts come ONLY from pyang (wide load, via
gen_corpus_v4.wide_facts). Source modules are resolved through
the transparent-to-full path index with a src_modules_any
fallback (the v45 _src_for pattern). Profile verdicts are
computed by the in-generator predicates and re-evaluated
independently by verify_v83_rs.py / verify_v83_holdout.py (fresh
code that parses the rule text and tested value(s) back out of
each prompt). Holdout-v83 (P261/P262) is generated BEFORE the
train part and its profile ids never appear in train/dev
(asserted). Every profile targets at least four DISTINCT leaves
(the v23 P32 collision lesson). Supply note (plan S1): the v82
GO set carries only 8 range classes for 24 train rule slots, so
the train profiles reuse leaves ACROSS profiles, each reuse with
a different predicate, threshold and question values (the
v70/v75 pattern, extended); disclosed in the plan. Timezone
hours RS values are drawn from 0..23, inside the -23..23 base
range (plan scope note).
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
PARTS = CORPUS / "parts_v83"
HOLDOUT_FILE = CORPUS / "holdout_v83.jsonl"

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v83_" not in p.name and p.name != "holdout_v83.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v83":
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
    """Holdout profiles P261/P262 never appear in train/dev."""
    for r in records:
        blob = r["prompt"] + r["completion"]
        for pid in ("P261", "P262"):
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



# ------------------------------------------------- clock paths
# The 8 v82 §1 range classes (plan §1), transparent paths verbatim
# from CORPUS_V82_PLAN.md §1. v83 profiles target all 8 in train.
P_A = "/native/clock/summer-time/date-end-day"
P_B = "/native/clock/summer-time/date-end-year"
P_C = "/native/clock/summer-time/offset"
P_D = "/native/clock/summer-time/start-day"
P_E = "/native/clock/summer-time/start-year"
P_F = "/native/clock/summer-time/recurring-offset"
P_G = "/native/clock/timezone/hours"
P_H = "/native/clock/timezone/minutes"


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


A = "The clock summer-time date-end-day"
B = "The clock summer-time date-end-year"
C = "The clock summer-time date offset"
D = "The clock summer-time start-day"
E = "The clock summer-time start-year"
F = "The clock summer-time recurring-offset"
G = "The clock timezone hours"
H = "The clock timezone minutes"
PA = "clock summer-time start-day value"
PB = "clock summer-time date-end-day value"
PC = "clock timezone hours value"
PD = "clock timezone minutes value"


def _rs_profiles83():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P255", "clock summer-time date standard", [
        _rule("clock summer-time date-end-day must not exceed 28", P_A,
              _capq("P255", 1, A, [1,5,10,27,28,29,30,31,28,15,28,29,20,2,25], 28)),
        _rule("clock summer-time date-end-year must be at least 2000", P_B,
              _floorq("P255", 2, B, [1993,1999,2000,2001,2010,2020,2035,2000,2000,1999,2000,2025,1995,2000,2015], 2000)),
        _rule("clock summer-time date offset must be a multiple of 60", P_C,
              _multq("P255", 3, C, [60,120,300,600,1440,1,59,61,900,1200,60,240,90,1440,660], 60)),
        _rule("clock summer-time start-day must be exactly 15", P_D,
              _exactq("P255", 4, D, [15,1,15,15,14,15,16,31,15,7,15,21,15,15,2], 15)),
    ])
    prof("P256", "clock summer-time start standard", [
        _rule("clock summer-time start-day must not exceed 20", P_D,
              _capq("P256", 1, D, [1,5,10,19,20,21,28,31,20,12,20,25,3,21,18], 20)),
        _rule("clock summer-time start-year must be at least 2010", P_E,
              _floorq("P256", 2, E, [1993,2000,2009,2010,2011,2020,2035,2010,2010,2009,2010,2030,1998,2010,2022], 2010)),
        _rule("clock summer-time recurring-offset must be a multiple of 30", P_F,
              _multq("P256", 3, F, [30,60,90,300,1440,1,29,31,450,720,30,150,45,1440,210], 30)),
        _rule("clock timezone hours must be exactly 5", P_G,
              _exactq("P256", 4, G, [5,0,5,5,4,5,6,23,5,2,5,12,5,5,1], 5)),
    ])
    prof("P257", "clock timezone standard", [
        _rule("clock timezone hours must not exceed 12", P_G,
              _capq("P257", 1, G, [0,1,5,11,12,13,20,23,12,8,12,18,3,13,10], 12)),
        _rule("clock timezone minutes must be at least 30", P_H,
              _floorq("P257", 2, H, [0,10,29,30,31,45,59,30,30,29,30,50,5,31,15], 30)),
        _rule("clock summer-time date-end-day must be a multiple of 7", P_A,
              _multq("P257", 3, A, [7,14,21,28,1,3,10,31,7,21,15,7,28,5,14], 7)),
        _rule("clock summer-time date offset must be exactly 60", P_C,
              _exactq("P257", 4, C, [60,1,60,60,59,60,61,1440,60,30,60,120,60,60,2], 60)),
    ])
    prof("P258", "clock summer-time year standard", [
        _rule("clock summer-time date-end-year must not exceed 2030", P_B,
              _capq("P258", 1, B, [1993,2000,2020,2029,2030,2031,2035,2030,2010,2030,2032,2025,1995,2031,2015], 2030)),
        _rule("clock summer-time start-year must be a multiple of 5", P_E,
              _multq("P258", 2, E, [1995,2000,2005,2010,2035,1993,1999,2001,2020,2025,1995,2015,2007,2035,2030], 5)),
        _rule("clock timezone minutes must not exceed 45", P_H,
              _capq("P258", 3, H, [0,15,30,44,45,46,55,59,45,20,45,50,1,46,35], 45)),
        _rule("clock summer-time recurring-offset must be at least 120", P_F,
              _floorq("P258", 4, F, [1,60,119,120,121,300,1440,120,120,119,120,600,30,121,240], 120)),
    ])
    prof("P259", "clock offset standard", [
        _rule("clock summer-time date offset must be at least 30", P_C,
              _floorq("P259", 1, C, [1,10,29,30,31,60,1440,30,30,29,30,90,5,31,45], 30)),
        _rule("clock summer-time recurring-offset must be exactly 120", P_F,
              _exactq("P259", 2, F, [120,1,120,120,119,120,121,1440,120,60,120,240,120,120,2], 120)),
        _rule("clock timezone hours must be a multiple of 3", P_G,
              _multq("P259", 3, G, [0,3,6,9,21,1,2,5,12,18,0,15,7,23,9], 3)),
        _rule("clock summer-time start-day must be at least 10", P_D,
              _floorq("P259", 4, D, [1,5,9,10,11,20,31,10,10,9,10,25,2,11,15], 10)),
    ])
    prof("P260", "clock relation standard", [
        _rule("the clock summer-time start-day must be below the clock summer-time date-end-day", [P_D, P_A],
              _pairq("P260", 1, PA, PB,
                     [(1,2),(5,5),(10,5),(3,20),(1,31),(31,1),(15,15),(7,28),(28,7),(2,3),(30,31),(31,30),(4,4),(1,15),(20,10)])),
        _rule("clock summer-time date-end-year must be a multiple of 10", P_B,
              _multq("P260", 2, B, [2000,2010,2020,2030,2000,1993,1999,2001,2015,2020,2005,2010,2027,2035,2030], 10)),
        _rule("clock timezone minutes must be a multiple of 15", P_H,
              _multq("P260", 3, H, [0,15,30,45,1,10,59,20,15,30,7,45,16,0,30], 15)),
        _rule("clock summer-time start-year must not exceed 2025", P_E,
              _capq("P260", 4, E, [1993,2000,2010,2024,2025,2026,2035,2025,2015,2025,2030,2020,1998,2026,2005], 2025)),
    ])
    return P


def _rs_profiles_holdout():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P261", "clock holdout standard", [
        _rule("clock summer-time date-end-day must be at least 5", P_A,
              _floorq("P261", 1, A, [1,3,4,5,6,15,31,5,5,4,5,20,2,6,10], 5)),
        _rule("clock summer-time date offset must not exceed 720", P_C,
              _capq("P261", 2, C, [1,100,300,719,720,721,1000,1440,720,360,720,900,60,721,480], 720)),
        _rule("clock timezone hours must be at least 8", P_G,
              _floorq("P261", 3, G, [0,3,7,8,9,15,23,8,8,7,8,20,1,9,12], 8)),
        _rule("clock summer-time recurring-offset must be a multiple of 60", P_F,
              _multq("P261", 4, F, [60,180,360,720,1440,2,50,70,840,1080,60,300,100,1440,420], 60)),
    ])
    prof("P262", "clock holdout relation standard", [
        _rule("the clock timezone hours must be below the clock timezone minutes", [P_G, P_H],
              _pairq("P262", 1, PC, PD,
                     [(0,30),(5,5),(10,5),(3,20),(0,59),(23,0),(15,15),(7,28),(20,10),(2,3),(12,59),(23,23),(4,4),(0,15),(18,45)])),
        _rule("clock summer-time start-day must be a multiple of 5", P_D,
              _multq("P262", 2, D, [5,10,15,20,30,1,3,7,25,5,20,13,30,5,10], 5)),
        _rule("clock summer-time date-end-year must be exactly 2020", P_B,
              _exactq("P262", 3, B, [2020,1993,2020,2020,2019,2020,2021,2035,2020,2000,2020,2010,2020,2020,1995], 2020)),
        _rule("clock summer-time start-year must be at least 2020", P_E,
              _floorq("P262", 4, E, [1993,2000,2019,2020,2021,2030,2035,2020,2020,2019,2020,2025,1998,2021,2015], 2020)),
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
    if not batch_guard("rs_clk", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = _rs_records(_rs_profiles83(), "V83-RS", "rs83",
                          "template_instance_v83", facts, revs)
    records, n_dedup = dedupe(records, all_prompts(
        exclude=PARTS / "rs_clk.jsonl"))
    assert_train_clean(records, "rs_clk")
    assign_splits(records, quota=24)
    write_part("rs_clk", records)
    return report("rs_clk", {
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
    out = _rs_records(_rs_profiles_holdout(), "V83-HRS", "hrs83",
                      "template_instance_v83_holdout", facts, revs)
    for r in out:
        r["split"] = "held_out_v83"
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
PART_NAMES = ("rs_clk",)


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v83 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v83]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v83 parts")
    train_add = sorted((r for r in all_v83 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v83 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v83_additions.jsonl", train_add),
                        ("dev_v83_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/tmp/v83cov/{out_name}")
        cov_out.parent.mkdir(parents=True, exist_ok=True)
        cmd = [sys.executable, str(HERE / "v3_coverage.py"),
               "--cache", str(V4.COV_CACHE),
               "--files"] + [str(f) for f in files] + \
              ["--out", str(cov_out)]
        subprocess.run(cmd, check=True, capture_output=True,
                       text=True)
        return json.loads(cov_out.read_text())

    base_files = [CORPUS / "train_v3_combined.jsonl"]
    for n in range(4, 83):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before83.json")
    after = coverage(base_files + [CORPUS / "train_v83_additions.jsonl",
                                   CORPUS / "dev_v83_additions.jsonl"],
                     "after83.json")
    addendum = {
        "corpus":  "v83 additions (tranche 81, DEPTH, RS, "
                   "clock profiles P255-P260 only; "
                   "train/dev only; benchmark v1, corpora v1-v82 "
                   "and holdouts v3-v82 frozen, untouched; no new "
                   "combined file — the v3 combined train remains "
                   "the checkpoint)",
        "generator": "gen_corpus_v83.py",
        "plan": "yang-learn/CORPUS_V83_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V83_LOG.md",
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
        "held_out_v83": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v83.jsonl",
            "overlap":  "zero prompts shared with any v1-v83 "
                        "train/dev file, holdout-v3..v82 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v83_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68248,
            "before_v83_raw": before["covered_strict_count"],
            "before_v83_normalized":
                before["covered_strict_normalized"],
            "with_v83_additions_raw": after["covered_strict_count"],
            "with_v83_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note":  "not computed in this build (same as v4-v82): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "RS verdicts via in-generator declarative "
                      "predicates over pyang facts (v3-v5, v23, "
                      "v25, v27, v29, v31, v33, v44, v46, v62, v64, "
                      "v66, v68, v70, v73, v75, v77, v79, v81 method); every batch independently "
                      "verified by fresh checker code "
                      "(verify_v83_rs.py, verify_v83_holdout.py) "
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
            "Cisco-IOS-XE-track (v78), and the three direct radius-server leaves fail as plain members of their own container (v80). Extending the library requires "
            "re-validating all prior verdicts and was NOT done.",
            "VRF_DEF_MUST: static routes under ip/route/vrf "
            "require a full /native/vrf definition subtree to "
            "satisfy a cross-tree must; VRF route variants remain "
            "out of IV/SR/TE scope.",
            "NO_RENDERER: no deterministic CLI renderer exists "
            "for the new families, so PV was skipped for them."]}
    (CORPUS / "manifest_v83_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v83": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "rs_clk": gen_rs}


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
