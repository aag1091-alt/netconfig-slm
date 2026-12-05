#!/usr/bin/env python3
"""Corpus v70 generator — DEPTH tranche 68 (RS, cts profiles).

Plan: yang-learn/CORPUS_V70_PLAN.md. Corpus v1–v69 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v70/*.jsonl,
corpus/holdout_v70.jsonl, corpus/train_v70_additions.jsonl,
corpus/dev_v70_additions.jsonl, corpus/manifest_v70_addendum.json.

RS method is v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44/v46/v62/
v64/v66/v68's, unchanged: hand-authored deployment profiles
(P207–P212 train, P213/P214 holdout) embedded in the prompt; each
rule is a declarative predicate over cts leaves whose
base facts come ONLY from pyang (wide load, via
gen_corpus_v4.wide_facts). Source modules are resolved through
the transparent→full path index with a src_modules_any fallback
(the v45 _src_for pattern). Profile verdicts are computed by the
in-generator predicates and re-evaluated independently by
verify_v70_rs.py / verify_v70_holdout.py (fresh code that parses
the rule text and tested value(s) back out of each prompt).
Holdout-v70 (P213/P214) is generated BEFORE the train part and
its profile ids never appear in train/dev (asserted). Every
profile targets at least four DISTINCT leaves (the v23 P32
collision lesson). Supply note (plan §1): only 20 range classes exist in the
v69 GO set, so leaves are reused ACROSS profiles (different
predicates/thresholds/values), never within one profile — the
v44 pattern. Every profile targets at least four DISTINCT leaves.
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
PARTS = CORPUS / "parts_v70"
HOLDOUT_FILE = CORPUS / "holdout_v70.jsonl"

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v70_" not in p.name and p.name != "holdout_v70.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v70":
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
    """Holdout profiles P213/P214 never appear in train/dev."""
    for r in records:
        blob = r["prompt"] + r["completion"]
        for pid in ("P213", "P214"):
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


# ------------------------------------------------- cts paths
# The 20 v69 §1 range classes (plan §1), full paths verbatim from
# CORPUS_V69_PLAN.md §1.
P_A = "/native/cts/critical-authentication/default/peer-sgt/range/range"
P_B = "/native/cts/policy-server/name/port"
P_C = "/native/cts/policy-server/name/retransmit"
P_D = "/native/cts/policy-server/name/timeout"
P_E = "/native/cts/role-based/enforcement/logging-interval"
P_F = "/native/cts/role-based/permissions/from/range/range"
P_G = "/native/cts/role-based/permissions/from/range/to/range/range"
P_H = "/native/cts/role-based/sgt-map-list/sgt"
P_I = "/native/cts/role-based/sgt-map-vlan-list/sgt-map/sgt"
P_J = "/native/cts/server/deadtime"
P_K = "/native/cts/server/load-balance/method/least-outstanding/batch-size"
P_L = "/native/cts/server/test/all/deadtime"
P_M = "/native/cts/server/test/all/idle-time"
P_N = "/native/cts/server/test/server/deadtime"
P_O = "/native/cts/server/test/server/idle-time"
P_P = "/native/cts/sxp/listener/delete-hold-down"
P_Q = "/native/cts/sxp/listener/hold-time/min-time"
P_R = "/native/cts/sxp/reconciliation/period"
P_S = "/native/cts/sxp/retry/period"
P_T = "/native/cts/sxp/speaker/hold-time"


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
    return [(f"Cts is configured with {noun_a} {a} and "
             f"{noun_b} {b} (scenario {i + 1}). Is that allowed?",
             a < b,
             f"profile {pid} rule ({ri}) requires the {noun_a} to "
             f"be below the {noun_b}; {a} "
             f"{'is below' if a < b else 'is not below'} {b}")
            for i, (a, b) in enumerate(pairs)]


A = "The cts critical-authentication peer-sgt range value"
B = "The cts policy-server port"
C = "The cts policy-server retransmit count"
D = "The cts policy-server timeout"
E = "The cts role-based enforcement logging-interval"
F = "The cts role-based permissions from range value"
G = "The cts role-based permissions from-to range value"
H = "The cts role-based sgt-map-list sgt"
I = "The cts role-based sgt-map-vlan sgt"
J = "The cts server deadtime"
K = "The cts server load-balance batch-size"
L = "The cts server test all deadtime"
M = "The cts server test all idle-time"
N = "The cts server test server deadtime"
O = "The cts server test server idle-time"
Pp = "The cts sxp listener delete-hold-down"
Q = "The cts sxp listener hold-time min-time"
R = "cts sxp reconciliation period"
S = "cts sxp retry period"
T = "The cts sxp speaker hold-time"
HM = "cts server test all idle-time"
HO = "cts server test server idle-time"


def _rs_profiles70():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P207", "cts policy-server standard", [
        _rule("cts policy-server port must not exceed 20000", P_B,
              _capq("P207", 1, B, [1025,2000,5000,19999,20000,20001,30000,65535,20000,10000,20000,40000,1026,20001,12345], 20000)),
        _rule("cts policy-server timeout must be at least 10", P_D,
              _floorq("P207", 2, D, [1,5,9,10,11,30,60,10,10,9,10,45,2,20,59], 10)),
        _rule("cts policy-server retransmit count must be a multiple of 2", P_C,
              _multq("P207", 3, C, [0,2,4,0,1,3,5,2,0,4,2,3,0,5,2], 2)),
        _rule("cts role-based enforcement logging-interval must be exactly 3600", P_E,
              _exactq("P207", 4, E, [3600,5,3600,3600,3599,3600,3601,86400,3600,100,3600,7200,3600,3600,60], 3600)),
    ])
    prof("P208", "cts role-based standard", [
        _rule("cts critical-authentication peer-sgt range value must not exceed 30000", P_A,
              _capq("P208", 1, A, [2,100,1000,29999,30000,30001,50000,65519,30000,15000,30000,40000,3,30001,12345], 30000)),
        _rule("cts role-based sgt-map-list sgt must be at least 100", P_H,
              _floorq("P208", 2, H, [2,10,50,99,100,101,1000,65519,100,100,99,100,5000,20,500], 100)),
        _rule("cts role-based sgt-map-vlan sgt must be a multiple of 100", P_I,
              _multq("P208", 3, I, [100,200,1000,10000,65500,2,99,101,500,5000,100,60000,300,123,100], 100)),
        _rule("cts role-based permissions from range value must be exactly 1000", P_F,
              _exactq("P208", 4, F, [1000,0,1000,1000,999,1000,1001,65519,1000,500,1000,2000,1000,1000,100], 1000)),
    ])
    prof("P209", "cts server standard", [
        _rule("cts server deadtime must not exceed 432000", P_J,
              _capq("P209", 1, J, [0,1000,10000,431999,432000,432001,600000,864000,432000,200000,432000,500000,1,432001,123456], 432000)),
        _rule("cts server load-balance batch-size must be at least 100", P_K,
              _floorq("P209", 2, K, [1,10,50,99,100,101,1000,2147483647,100,100,99,100,5000,2,500], 100)),
        _rule("cts server test all deadtime must be a multiple of 1000", P_L,
              _multq("P209", 3, L, [0,1000,2000,10000,864000,1,999,1001,5000,50000,0,123000,3000,123,0], 1000)),
        _rule("cts server test all idle-time must be exactly 3600", P_M,
              _exactq("P209", 4, M, [3600,0,3600,3600,3599,3600,3601,14400,3600,100,3600,7200,3600,3600,60], 3600)),
    ])
    prof("P210", "cts server test and sxp listener standard", [
        _rule("cts server test server deadtime must not exceed 100000", P_N,
              _capq("P210", 1, N, [0,100,1000,99999,100000,100001,500000,864000,100000,50000,100000,200000,1,100001,12345], 100000)),
        _rule("cts server test server idle-time must be at least 600", P_O,
              _floorq("P210", 2, O, [0,100,500,599,600,601,3600,14400,600,600,599,600,7200,60,1200], 600)),
        _rule("cts sxp listener delete-hold-down must be a multiple of 10", P_P,
              _multq("P210", 3, Pp, [120,1000,10000,65530,200,121,129,131,500,5000,120,60000,300,123,120], 10)),
        _rule("cts sxp listener hold-time min-time must be exactly 3600", P_Q,
              _exactq("P210", 4, Q, [3600,1,3600,3600,3599,3600,3601,65534,3600,100,3600,7200,3600,3600,60], 3600)),
    ])
    prof("P211", "cts sxp relation standard", [
        _rule("the cts sxp reconciliation period must be below the cts sxp retry period", [P_R, P_S],
              _pairq("P211", 1, R, S,
                     [(0,1000),(1000,1000),(500,100),(100,900),(64000,64000),(1000,1001),(1001,1000),(0,64000),(2000,5000),(5000,2000),(300,3000),(3000,300),(250,350),(60000,1000),(4000,4001)])),
        _rule("cts sxp speaker hold-time must not exceed 30000", P_T,
              _capq("P211", 2, T, [1,100,1000,29999,30000,30001,50000,65534,30000,15000,30000,40000,2,30001,12345], 30000)),
        _rule("cts policy-server port must be at least 2000", P_B,
              _floorq("P211", 3, B, [1025,1500,1999,2000,2001,5000,65535,2000,2000,1999,2000,10000,1026,3000,4000], 2000)),
        _rule("cts server deadtime must be a multiple of 10000", P_J,
              _multq("P211", 4, J, [0,10000,20000,100000,860000,1,9999,10001,50000,500000,0,123000,30000,12345,0], 10000)),
    ])
    prof("P212", "cts timers standard", [
        _rule("cts policy-server timeout must not exceed 30", P_D,
              _capq("P212", 1, D, [1,5,10,29,30,31,45,60,30,15,30,40,2,31,25], 30)),
        _rule("cts role-based enforcement logging-interval must be at least 60", P_E,
              _floorq("P212", 2, E, [5,10,30,59,60,61,3600,86400,60,60,59,60,7200,6,600], 60)),
        _rule("cts sxp listener hold-time min-time must be a multiple of 100", P_Q,
              _multq("P212", 3, Q, [100,200,1000,10000,65500,1,99,101,500,5000,100,60000,300,123,100], 100)),
        _rule("cts sxp reconciliation period must be exactly 3600", P_R,
              _exactq("P212", 4, "The cts sxp reconciliation period", [3600,0,3600,3600,3599,3600,3601,64000,3600,100,3600,7200,3600,3600,60], 3600)),
    ])
    return P


def _rs_profiles_holdout():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P213", "cts holdout standard", [
        _rule("cts role-based sgt-map-list sgt must not exceed 20000", P_H,
              _capq("P213", 1, H, [2,100,1000,19999,20000,20001,50000,65519,20000,10000,20000,40000,3,20001,12345], 20000)),
        _rule("cts sxp listener delete-hold-down must be at least 1000", P_P,
              _floorq("P213", 2, Pp, [120,500,999,1000,1001,5000,65535,1000,1000,999,1000,10000,121,2000,3000], 1000)),
        _rule("cts sxp retry period must be a multiple of 500", P_S,
              _multq("P213", 3, "The cts sxp retry period", [0,500,1000,5000,64000,1,499,501,2500,25000,0,60000,1500,123,0], 500)),
        _rule("cts policy-server retransmit count must be exactly 3", P_C,
              _exactq("P213", 4, C, [3,0,3,3,2,3,4,5,3,1,3,0,3,3,2], 3)),
    ])
    prof("P214", "cts holdout relation standard", [
        _rule("the cts server test all idle-time must be below the cts server test server idle-time", [P_M, P_O],
              _pairq("P214", 1, HM, HO,
                     [(0,1000),(1000,1000),(500,100),(100,900),(14400,14400),(1000,1001),(1001,1000),(0,14400),(2000,5000),(5000,2000),(300,3000),(3000,300),(250,350),(10000,1000),(4000,4001)])),
        _rule("cts role-based permissions from-to range value must not exceed 40000", P_G,
              _capq("P214", 2, G, [0,100,1000,39999,40000,40001,50000,65519,40000,20000,40000,60000,1,40001,12345], 40000)),
        _rule("cts sxp speaker hold-time must be at least 5000", P_T,
              _floorq("P214", 3, T, [1,100,1000,4999,5000,5001,10000,65534,5000,5000,4999,5000,20000,10,6000], 5000)),
        _rule("cts server load-balance batch-size must be a multiple of 1000", P_K,
              _multq("P214", 4, K, [1000,2000,10000,100000,2147483000,1,999,1001,5000,50000,1000,123000,3000,12345,1000], 1000)),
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
    if not batch_guard("rs_cts", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = _rs_records(_rs_profiles70(), "V70-RS", "rs70",
                          "template_instance_v70", facts, revs)
    records, n_dedup = dedupe(records, all_prompts(
        exclude=PARTS / "rs_cts.jsonl"))
    assert_train_clean(records, "rs_cts")
    assign_splits(records, quota=24)
    write_part("rs_cts", records)
    return report("rs_cts", {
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
    out = _rs_records(_rs_profiles_holdout(), "V70-HRS", "hrs70",
                      "template_instance_v70_holdout", facts, revs)
    for r in out:
        r["split"] = "held_out_v70"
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
PART_NAMES = ("rs_cts",)


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v70 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v70]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v70 parts")
    train_add = sorted((r for r in all_v70 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v70 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v70_additions.jsonl", train_add),
                        ("dev_v70_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/tmp/v70cov/{out_name}")
        cov_out.parent.mkdir(parents=True, exist_ok=True)
        cmd = [sys.executable, str(HERE / "v3_coverage.py"),
               "--cache", str(V4.COV_CACHE),
               "--files"] + [str(f) for f in files] + \
              ["--out", str(cov_out)]
        subprocess.run(cmd, check=True, capture_output=True,
                       text=True)
        return json.loads(cov_out.read_text())

    base_files = [CORPUS / "train_v3_combined.jsonl"]
    for n in range(4, 70):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before70.json")
    after = coverage(base_files + [CORPUS / "train_v70_additions.jsonl",
                                   CORPUS / "dev_v70_additions.jsonl"],
                     "after70.json")
    addendum = {
        "corpus":  "v70 additions (tranche 68, DEPTH, RS, "
                   "cts profiles P207-P212 only; "
                   "train/dev only; benchmark v1, corpora v1-v69 "
                   "and holdouts v3-v69 frozen, untouched; no new "
                   "combined file — the v3 combined train remains "
                   "the checkpoint)",
        "generator": "gen_corpus_v70.py",
        "plan": "yang-learn/CORPUS_V70_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V70_LOG.md",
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
        "held_out_v70": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v70.jsonl",
            "overlap":  "zero prompts shared with any v1-v70 "
                        "train/dev file, holdout-v3..v69 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v70_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68248,
            "before_v70_raw": before["covered_strict_count"],
            "before_v70_normalized":
                before["covered_strict_normalized"],
            "with_v70_additions_raw": after["covered_strict_count"],
            "with_v70_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note":  "not computed in this build (same as v4-v69): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "RS verdicts via in-generator declarative "
                      "predicates over pyang facts (v3-v5, v23, "
                      "v25, v27, v29, v31, v33, v44, v46, v62, v64, "
                      "v66, v68 method); every batch independently "
                      "verified by fresh checker code "
                      "(verify_v70_rs.py, verify_v70_holdout.py) "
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
            "(probed 2026-12-04 in v61/v65). Extending the library requires "
            "re-validating all prior verdicts and was NOT done.",
            "VRF_DEF_MUST: static routes under ip/route/vrf "
            "require a full /native/vrf definition subtree to "
            "satisfy a cross-tree must; VRF route variants remain "
            "out of IV/SR/TE scope.",
            "NO_RENDERER: no deterministic CLI renderer exists "
            "for the new families, so PV was skipped for them."]}
    (CORPUS / "manifest_v70_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v70": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "rs_cts": gen_rs}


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
