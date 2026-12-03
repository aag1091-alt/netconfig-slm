#!/usr/bin/env python3
"""Corpus v23 generator — DEPTH tranche 21 (RS, router IS-IS).

Plan: yang-learn/CORPUS_V23_PLAN.md. Corpus v1–v22 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v23/*.jsonl,
corpus/holdout_v23.jsonl, corpus/train_v23_additions.jsonl,
corpus/dev_v23_additions.jsonl, corpus/manifest_v23_addendum.json.

RS method is v3–v5's, unchanged: hand-authored deployment
profiles (P31–P36 train, P37/P38 holdout) embedded in the prompt;
each rule is a declarative predicate over IS-IS leaves whose base
facts come ONLY from pyang (wide load, via
gen_corpus_v4.wide_facts). Profile verdicts are computed by the
in-generator predicates and re-evaluated independently by
verify_v23_rs.py / verify_v23_holdout.py (fresh code that parses
the rule text and tested value(s) back out of each prompt).
Holdout-v23 (P37/P38) is generated BEFORE the train part and its
profile ids never appear in train/dev (asserted).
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
PARTS = CORPUS / "parts_v23"
HOLDOUT_FILE = CORPUS / "holdout_v23.jsonl"

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v23_" not in p.name and p.name != "holdout_v23.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v23":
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
    """Holdout profiles P37/P38 never appear in train/dev."""
    for r in records:
        blob = r["prompt"] + r["completion"]
        for pid in ("P37", "P38"):
            if f"profile {pid}" in blob:
                raise SystemExit(
                    f"{where}: record {r['id']} uses holdout "
                    f"profile {pid}")


# ------------------------------------------------------------ IS-IS paths
P_MTU = "/native/router/isis/lsp-mtu"
P_REFRESH = "/native/router/isis/lsp-refresh-interval"
P_LIFETIME = "/native/router/isis/max-lsp-lifetime"
P_MAXAREA = "/native/router/isis/max-area-addresses"
P_FLOOD = "/native/router/isis/fast-flood/number"
P_PSNP = "/native/router/isis/psnp-interval/number"
P_LEVELS = "/native/router/isis/is-type/levels"


# ------------------------------------------------------------ question builders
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


def _enum_inq(pid, ri, vals, allowed_set):
    return [(f"The IS-IS is-type levels is set to {v} (scenario "
             f"{i + 1}). Is that allowed?", v in allowed_set,
             f"profile {pid} rule ({ri}) requires the IS-IS "
             f"is-type levels to be level-2-only or level-1-2; "
             f"{v} {'is one of them' if v in allowed_set else 'is not one of them'}")
            for i, v in enumerate(vals)]


def _enum_notq(pid, ri, vals, banned):
    return [(f"The IS-IS is-type levels is set to {v} (scenario "
             f"{i + 1}). Is that allowed?", v != banned,
             f"profile {pid} rule ({ri}) forbids an IS-IS is-type "
             f"levels of {banned}; {v} "
             f"{'is not ' + banned if v != banned else 'is ' + banned}")
            for i, v in enumerate(vals)]


def _enum_eqq(pid, ri, vals, target):
    return [(f"The IS-IS is-type levels is set to {v} (scenario "
             f"{i + 1}). Is that allowed?", v == target,
             f"profile {pid} rule ({ri}) requires an IS-IS "
             f"is-type levels of {target}; {v} "
             f"{'is ' + target if v == target else 'is not ' + target}")
            for i, v in enumerate(vals)]


def _pairq(pid, ri, noun_a, noun_b, pairs):
    return [(f"IS-IS is configured with {noun_a} {a} and {noun_b} "
             f"{b} (scenario {i + 1}). Is that allowed?", a < b,
             f"profile {pid} rule ({ri}) requires the {noun_a} to "
             f"be below the {noun_b}; {a} "
             f"{'is below' if a < b else 'is not below'} {b}")
            for i, (a, b) in enumerate(pairs)]


MTU = "The IS-IS lsp-mtu"
REF = "The IS-IS lsp-refresh-interval"
LIFE = "The IS-IS max-lsp-lifetime"
AREA = "The IS-IS max-area-addresses"
FLOOD = "The IS-IS fast-flood number"
PSNP = "The IS-IS psnp-interval number"
LVLS = ["level-1", "level-2-only", "level-1-2"]


def _rs_profiles23():
    P = []

    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})

    prof("P31", "IS-IS core design standard", [
        _rule("IS-IS lsp-mtu must not exceed 1492", P_MTU,
              _capq("P31", 1, MTU,
                    [128, 576, 1000, 1400, 1491, 1492, 1493, 1500,
                     2000, 4352, 1492, 1480, 1492, 1600, 900], 1492)),
        _rule("IS-IS lsp-refresh-interval must be at least 900",
              P_REFRESH,
              _floorq("P31", 2, REF,
                      [1, 60, 300, 899, 900, 901, 1200, 3600, 65535,
                       900, 1000, 899, 950, 900, 30], 900)),
        _rule("IS-IS max-area-addresses must not exceed 10",
              P_MAXAREA,
              _capq("P31", 3, AREA,
                    [3, 4, 5, 9, 10, 11, 20, 50, 100, 254, 10, 7,
                     10, 12, 6], 10)),
        _rule("IS-IS fast-flood number must not exceed 5", P_FLOOD,
              _capq("P31", 4, FLOOD,
                    [1, 2, 3, 4, 5, 6, 7, 10, 15, 5, 5, 8, 4, 5,
                     12], 5)),
    ])
    prof("P32", "IS-IS timer discipline", [
        _rule("IS-IS max-lsp-lifetime must be at least 1200",
              P_LIFETIME,
              _floorq("P32", 1, LIFE,
                      [1, 60, 600, 1199, 1200, 1201, 1800, 3600,
                       65535, 1200, 1300, 1199, 2000, 1200, 100],
                      1200)),
        _rule("IS-IS psnp-interval number must not exceed 100",
              P_PSNP,
              _capq("P32", 2, PSNP,
                    [1, 10, 42, 99, 100, 101, 200, 500, 1000, 10000,
                     100, 90, 100, 150, 50], 100)),
        _rule("IS-IS lsp-refresh-interval must not exceed 3600",
              P_REFRESH,
              _capq("P32", 3, REF,
                    [1, 900, 1800, 3599, 3600, 3601, 7200, 65535,
                     60, 3600, 3000, 3600, 4000, 1200, 3601], 3600)),
        _rule("IS-IS max-lsp-lifetime must be a multiple of 60",
              P_LIFETIME,
              _multq("P32", 4, LIFE,
                     [60, 120, 600, 1200, 1800, 3600, 61, 100, 1199,
                      1201, 90, 3600, 3660, 1250, 65520], 60)),
    ])
    prof("P33", "IS-IS level policy", [
        _rule("IS-IS is-type levels must be one of level-2-only, "
              "level-1-2", P_LEVELS,
              _enum_inq("P33", 1,
                        ["level-1", "level-2-only", "level-1-2",
                         "level-1", "level-2-only", "level-1-2",
                         "level-1", "level-1-2", "level-2-only",
                         "level-1", "level-2-only", "level-1-2",
                         "level-1", "level-2-only", "level-1-2"],
                        {"level-2-only", "level-1-2"})),
        _rule("IS-IS lsp-mtu must be at least 1400", P_MTU,
              _floorq("P33", 2, MTU,
                      [128, 1000, 1399, 1400, 1401, 1492, 1500,
                       4352, 1400, 1350, 1400, 2000, 1399, 1450,
                       1400], 1400)),
        _rule("IS-IS max-area-addresses must be at least 5",
              P_MAXAREA,
              _floorq("P33", 3, AREA,
                      [3, 4, 5, 6, 10, 100, 254, 5, 3, 5, 7, 4, 5,
                       50, 9], 5)),
        _rule("IS-IS psnp-interval number must be at least 10",
              P_PSNP,
              _floorq("P33", 4, PSNP,
                      [1, 5, 9, 10, 11, 42, 100, 10000, 10, 2, 10,
                       50, 9, 10, 500], 10)),
    ])
    prof("P34", "IS-IS conservative edge", [
        _rule("IS-IS lsp-mtu must not exceed 1400", P_MTU,
              _capq("P34", 1, MTU,
                    [128, 576, 1000, 1399, 1400, 1401, 1492, 1500,
                     4352, 1400, 1300, 1400, 1450, 1200, 1401],
                    1400)),
        _rule("IS-IS fast-flood number must be at least 3",
              P_FLOOD,
              _floorq("P34", 2, FLOOD,
                      [1, 2, 3, 4, 5, 10, 15, 3, 1, 3, 7, 2, 3, 12,
                       6], 3)),
        _rule("IS-IS lsp-refresh-interval must be a multiple of "
              "300", P_REFRESH,
              _multq("P34", 3, REF,
                     [300, 600, 900, 1200, 3600, 65535, 301, 1000,
                      899, 1500, 300, 450, 3000, 1200, 60], 300)),
        _rule("IS-IS max-lsp-lifetime must not exceed 7200",
              P_LIFETIME,
              _capq("P34", 4, LIFE,
                    [1, 1200, 3600, 7199, 7200, 7201, 10000, 65535,
                     7200, 6000, 7200, 8000, 1000, 7201, 5400],
                    7200)),
    ])
    prof("P35", "IS-IS relation standard", [
        _rule("the IS-IS lsp-refresh-interval must be below the "
              "IS-IS max-lsp-lifetime", [P_REFRESH, P_LIFETIME],
              _pairq("P35", 1, "lsp-refresh-interval",
                     "max-lsp-lifetime",
                     [(900, 1200), (1200, 1200), (1200, 900),
                      (60, 65535), (3600, 3600), (300, 301),
                      (300, 300), (65535, 65535), (100, 200),
                      (200, 100), (900, 901), (901, 900),
                      (1200, 1800), (1800, 1200), (1, 65535)])),
        _rule("IS-IS max-area-addresses must not exceed 100",
              P_MAXAREA,
              _capq("P35", 2, AREA,
                    [3, 10, 50, 99, 100, 101, 150, 200, 254, 100,
                     75, 100, 120, 25, 100], 100)),
        _rule("IS-IS is-type levels must not be level-1", P_LEVELS,
              _enum_notq("P35", 3,
                         ["level-1", "level-2-only", "level-1-2",
                          "level-2-only", "level-1", "level-1-2",
                          "level-1", "level-2-only", "level-1-2",
                          "level-1", "level-2-only", "level-1-2",
                          "level-2-only", "level-1", "level-1-2"],
                         "level-1")),
        _rule("IS-IS lsp-mtu must be exactly 1492", P_MTU,
              _exactq("P35", 4, MTU,
                      [1492, 1491, 1493, 1500, 128, 1492, 1400,
                       1492, 2000, 1492, 1490, 1492, 4352, 1492,
                       1494], 1492)),
    ])
    prof("P36", "IS-IS strict core", [
        _rule("IS-IS lsp-refresh-interval must not exceed 900",
              P_REFRESH,
              _capq("P36", 1, REF,
                    [1, 60, 300, 899, 900, 901, 1200, 3600, 65535,
                     900, 600, 900, 1000, 30, 901], 900)),
        _rule("IS-IS max-lsp-lifetime must be at least 3600",
              P_LIFETIME,
              _floorq("P36", 2, LIFE,
                      [1, 1200, 3599, 3600, 3601, 7200, 65535, 3600,
                       3000, 3600, 4000, 3599, 3600, 10000, 2000],
                      3600)),
        _rule("IS-IS fast-flood number must be a multiple of 5",
              P_FLOOD,
              _multq("P36", 3, FLOOD,
                     [5, 10, 15, 1, 2, 3, 4, 5, 6, 7, 10, 11, 15,
                      12, 5], 5)),
        _rule("IS-IS lsp-mtu must be at least 1500", P_MTU,
              _floorq("P36", 4, MTU,
                      [128, 1000, 1492, 1499, 1500, 1501, 2000,
                       4352, 1500, 1400, 1500, 1600, 1499, 1500,
                       1800], 1500)),
    ])
    return P


def _rs_profiles_holdout():
    P = []

    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})

    prof("P37", "IS-IS reserved-range standard", [
        _rule("IS-IS lsp-mtu must be at least 2000", P_MTU,
              _floorq("P37", 1, MTU,
                      [128, 1492, 1999, 2000, 2001, 2500, 4352, 2000,
                       1500, 2000, 3000, 1999, 2000, 1800, 4000],
                      2000)),
        _rule("IS-IS lsp-refresh-interval must be a multiple of "
              "1000", P_REFRESH,
              _multq("P37", 2, REF,
                     [1000, 2000, 5000, 10000, 60000, 1, 999, 1001,
                      1500, 1000, 3000, 2500, 1000, 65535, 20000],
                     1000)),
        _rule("IS-IS max-area-addresses must not exceed 50",
              P_MAXAREA,
              _capq("P37", 3, AREA,
                    [3, 10, 25, 49, 50, 51, 100, 254, 50, 40, 50,
                     60, 5, 50, 75], 50)),
        _rule("IS-IS is-type levels must be level-1", P_LEVELS,
              _enum_eqq("P37", 4,
                        ["level-1", "level-2-only", "level-1-2",
                         "level-1", "level-1", "level-2-only",
                         "level-1-2", "level-1", "level-2-only",
                         "level-1", "level-1-2", "level-1",
                         "level-2-only", "level-1", "level-1-2"],
                        "level-1")),
    ])
    prof("P38", "IS-IS holdout timer standard", [
        _rule("IS-IS max-lsp-lifetime must be exactly 1200",
              P_LIFETIME,
              _exactq("P38", 1, LIFE,
                      [1200, 1199, 1201, 600, 1200, 1800, 1200, 1,
                       1200, 3600, 1200, 1100, 1200, 65535, 1200],
                      1200)),
        _rule("the IS-IS psnp-interval number must be below the "
              "IS-IS lsp-refresh-interval", [P_PSNP, P_REFRESH],
              _pairq("P38", 2, "psnp-interval number",
                     "lsp-refresh-interval",
                     [(42, 900), (100, 100), (100, 42), (1, 65535),
                      (500, 500), (10, 11), (11, 10), (10000, 10000),
                      (5, 1000), (1000, 5), (99, 100), (100, 99),
                      (42, 43), (43, 42), (1, 2)])),
        _rule("IS-IS fast-flood number must not exceed 7", P_FLOOD,
              _capq("P38", 3, FLOOD,
                    [1, 3, 5, 6, 7, 8, 10, 15, 7, 2, 7, 9, 4, 7,
                     12], 7)),
        _rule("IS-IS lsp-mtu must not exceed 2000", P_MTU,
              _capq("P38", 4, MTU,
                    [128, 1000, 1492, 1999, 2000, 2001, 2500, 4352,
                     2000, 1500, 2000, 2100, 900, 2000, 2001],
                    2000)),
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
                    "source": {"modules": V4.src_modules(
                        r["paths"], facts, revs),
                        "profile": (f"{pid} (authored, embedded in "
                                    f"prompt)")},
                    "validation": {"tool": "none",
                                   "note": "profile rule, not base "
                                           "schema"}})
    return records


# ------------------------------------------------------------ batches
def gen_rs(force: bool = False) -> dict:
    if not batch_guard("rs_isis", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = _rs_records(_rs_profiles23(), "V23-RS", "rs23",
                          "template_instance_v23", facts, revs)
    records, n_dedup = dedupe(records, all_prompts(
        exclude=PARTS / "rs_isis.jsonl"))
    assert_train_clean(records, "rs_isis")
    assign_splits(records, quota=24)
    write_part("rs_isis", records)
    return report("rs_isis", {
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
    out = _rs_records(_rs_profiles_holdout(), "V23-HRS", "hrs23",
                      "template_instance_v23_holdout", facts, revs)
    for r in out:
        r["split"] = "held_out_v23"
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
PART_NAMES = ("rs_isis",)


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v23 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v23]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v23 parts")
    train_add = sorted((r for r in all_v23 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v23 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v23_additions.jsonl", train_add),
                        ("dev_v23_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/tmp/v23cov/{out_name}")
        cov_out.parent.mkdir(parents=True, exist_ok=True)
        cmd = [sys.executable, str(HERE / "v3_coverage.py"),
               "--cache", str(V4.COV_CACHE),
               "--files"] + [str(f) for f in files] + \
              ["--out", str(cov_out)]
        subprocess.run(cmd, check=True, capture_output=True,
                       text=True)
        return json.loads(cov_out.read_text())

    base_files = [CORPUS / "train_v3_combined.jsonl"]
    for n in range(4, 23):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before23.json")
    after = coverage(base_files + [CORPUS / "train_v23_additions.jsonl",
                                   CORPUS / "dev_v23_additions.jsonl"],
                     "after23.json")
    addendum = {
        "corpus": "v23 additions (tranche 21, DEPTH, RS, router "
                  "IS-IS profiles P31-P36 only; train/dev only; "
                  "benchmark v1, corpora v1-v22 and holdouts "
                  "v3-v22 frozen, untouched; no new combined file "
                  "— the v3 combined train remains the checkpoint)",
        "generator": "gen_corpus_v23.py",
        "plan": "yang-learn/CORPUS_V23_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V23_LOG.md",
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
        "held_out_v23": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v23.jsonl",
            "overlap": "zero prompts shared with any v1-v23 "
                       "train/dev file, holdout-v3..v22 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v23_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68248,
            "before_v23_raw": before["covered_strict_count"],
            "before_v23_normalized":
                before["covered_strict_normalized"],
            "with_v23_additions_raw": after["covered_strict_count"],
            "with_v23_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note": "not computed in this build (same as v4-v22): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "RS verdicts via in-generator declarative "
                      "predicates over pyang facts (v3-v5 method); "
                      "every batch independently verified by fresh "
                      "checker code (verify_v23_rs.py, "
                      "verify_v23_holdout.py) that re-evaluates "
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
    (CORPUS / "manifest_v23_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v23": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "rs_isis": gen_rs}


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
