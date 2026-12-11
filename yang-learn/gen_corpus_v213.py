#!/usr/bin/env python3
"""Corpus v213 generator — DEPTH tranche 210 (RS, ip-under-Virtual-Template profiles).

Plan: yang-learn/CORPUS_V213_PLAN.md. Corpus v1–v212 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v213/*.jsonl,
corpus/holdout_v213.jsonl, corpus/train_v213_additions.jsonl,
corpus/dev_v213_additions.jsonl, corpus/manifest_v213_addendum.json.

RS method is v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44/v46/v62/
v64/v66/v68/v70/v73/v75/v77/v79/v81/v83/v85/v87/v89/v91/v94/v96/
v99/v101/v103/v105/v107/v109/v111/v113/v115/v117/v119/v121/v123/v125/v127/v129/v131/v133/v135/v137/v139/v141/v143/v145/v147/v149/v151/v153/v155/v157/v159/v161/v163/v165/v167/v169/v171/v173/v175/v177/v179/v181/v183/v185/v187/v189/v191/v193/v195/v197/v199/v201/v203/v205/v207/v209/v211's, unchanged:
hand-authored deployment profiles (P767–P772 train, P773/P774
holdout) embedded in the prompt; each rule is a declarative
predicate over ip-under-Virtual-Template leaves whose base facts come ONLY
from pyang (wide load, via gen_corpus_v4.wide_facts / the v212 classes() table). Source modules
are resolved through the transparent-to-full path index with a
src_modules_any fallback (the v45 _src_for pattern). Profile
verdicts are computed by the in-generator predicates and
re-evaluated independently by verify_v213_rs.py /
verify_v213_holdout.py (fresh code that parses the rule text and
tested value(s) back out of each prompt). Holdout-v213 (P773/P774)
is generated BEFORE the train part and its profile ids never
appear in train/dev (asserted). Every profile targets at least
four DISTINCT leaves (the v23 P32 collision lesson). Supply note
(plan §1): the v212 GO set carries 18 range classes, of which
the 6 choice-ancestor helper-address/mroute-proxy leaves are
not RS-targeted (the v193 pattern), leaving 12 RS-target
leaves; the 24 train rules use those 12 leaves exactly twice
each, cross-profile only, each reuse with a different
predicate (the v83/v103 small-supply pattern); disclosed in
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
PARTS = CORPUS / "parts_v213"
HOLDOUT_FILE = CORPUS / "holdout_v213.jsonl"

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v213_" not in p.name and p.name != "holdout_v213.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v213":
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
    """Holdout profiles P773/P774 never appear in train/dev."""
    for r in records:
        blob = r["prompt"] + r["completion"]
        for pid in ("P773", "P774"):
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


# ------------------------------------------------- v212 paths
# The 12 RS-targeted train rule leaves (plan §1), transparent paths
# verbatim from the v212 classes() table (re-derived 2026-12-10:
# 18 classes, 18 range / 0 enumeration, matching the v206 probe
# counts; the 6 choice-ancestor range leaves keep their v212 IV
# depth only, disclosed in the plan).
BASE = "/native/interface/Virtual-Template/ip"
P_A = BASE + "/igmp/last-member-query-count"
P_B = BASE + "/igmp/last-member-query-interval"
P_C = BASE + "/igmp/query-interval"
P_D = BASE + "/igmp/query-max-response-time"
P_E = BASE + "/igmp/limit-container/limit"
P_F = BASE + "/igmp/proxy-report-interval"
P_G = BASE + "/igmp/querier-timeout"
P_H = BASE + "/igmp/robustness-variable"
P_I = BASE + "/igmp/tcn/query/count"
P_J = BASE + "/igmp/tcn/query/interval"
P_K = BASE + "/igmp/v3-query-max-response-time"
P_L = BASE + "/igmp/version"

A = "The igmp last-member-query-count"
B = "The igmp last-member-query-interval"
C = "The igmp query-interval"
D = "The igmp query-max-response-time"
E = "The igmp limit"
F = "The igmp proxy-report-interval"
G = "The igmp querier-timeout"
H = "The igmp robustness-variable"
I = "The igmp tcn query count"
J = "The igmp tcn query interval"
K = "The igmp v3-query-max-response-time"
L = "The igmp version"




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


def _rs_profiles213():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P767", "igmp query standard", [
        _rule("igmp last-member-query-count must not exceed 5", P_A,
              _capq("P767", 1, A, [1,2,3,4,5,6,7,5,5,6,1,4,6,5,3], 5)),
        _rule("igmp last-member-query-interval must be at least 1000", P_B,
              _floorq("P767", 2, B, [100,500,999,1000,1001,5000,25500,1000,1000,999,1000,10000,200,1001,2000], 1000)),
        _rule("igmp query-interval must be a multiple of 100", P_C,
              _multq("P767", 3, C, [100,200,500,1000,18000,1,99,150,5000,12300,100,700,250,17999,900], 100)),
        _rule("igmp query-max-response-time must be exactly 10", P_D,
              _exactq("P767", 4, D, [10,1,10,10,9,10,11,25,10,5,10,20,10,10,2], 10)),
    ])
    prof("P768", "igmp limit and timeout standard", [
        _rule("igmp limit must not exceed 32000", P_E,
              _capq("P768", 1, E, [1,1000,10000,31999,32000,32001,50000,64000,32000,16000,32000,32001,10,32001,24000], 32000)),
        _rule("igmp proxy-report-interval must be at least 500", P_F,
              _floorq("P768", 2, F, [1,100,499,500,501,1000,18000,500,500,499,500,5000,2,501,750], 500)),
        _rule("igmp querier-timeout must be a multiple of 10", P_G,
              _multq("P768", 3, G, [60,100,150,200,300,61,99,155,250,290,60,120,75,299,180], 10)),
        _rule("igmp robustness-variable must be exactly 3", P_H,
              _exactq("P768", 4, H, [3,1,3,3,2,3,4,7,3,2,3,5,3,3,1], 3)),
    ])
    prof("P769", "igmp tcn and version standard", [
        _rule("igmp tcn query count must not exceed 8", P_I,
              _capq("P769", 1, I, [1,2,5,7,8,9,10,8,8,9,1,6,9,8,4], 8)),
        _rule("igmp tcn query interval must be at least 10", P_J,
              _floorq("P769", 2, J, [1,2,9,10,11,50,255,10,10,9,10,100,3,11,25], 10)),
        _rule("igmp v3-query-max-response-time must be a multiple of 25", P_K,
              _multq("P769", 3, K, [25,50,100,500,3000,1,24,75,1000,1275,25,200,30,3174,900], 25)),
        _rule("igmp version must be exactly 2", P_L,
              _exactq("P769", 4, L, [2,1,2,2,3,2,1,3,2,2,2,3,2,2,1], 2)),
    ])
    prof("P770", "igmp query second standard", [
        _rule("igmp last-member-query-count must be at least 3", P_A,
              _floorq("P770", 1, A, [1,2,3,4,7,3,3,2,3,5,1,3,6,2,4], 3)),
        _rule("igmp last-member-query-interval must not exceed 10000", P_B,
              _capq("P770", 2, B, [100,500,9999,10000,10001,25500,10000,10000,10001,5000,100,20000,10001,7500,1000], 10000)),
        _rule("igmp query-interval must be at least 1000", P_C,
              _floorq("P770", 3, C, [1,100,999,1000,1001,5000,18000,1000,1000,999,1000,10000,2,1001,2000], 1000)),
        _rule("igmp query-max-response-time must not exceed 20", P_D,
              _capq("P770", 4, D, [1,5,10,19,20,21,25,20,20,21,10,20,2,21,15], 20)),
    ])
    prof("P771", "igmp limit second standard", [
        _rule("igmp limit must be at least 1000", P_E,
              _floorq("P771", 1, E, [1,100,999,1000,1001,10000,64000,1000,1000,999,1000,32000,10,1001,5000], 1000)),
        _rule("igmp proxy-report-interval must not exceed 9000", P_F,
              _capq("P771", 2, F, [1,100,1000,8999,9000,9001,18000,9000,9000,9001,5000,9000,10,9001,4500], 9000)),
        _rule("igmp querier-timeout must be at least 100", P_G,
              _floorq("P771", 3, G, [60,80,99,100,101,200,300,100,100,99,100,250,61,101,150], 100)),
        _rule("igmp robustness-variable must not exceed 5", P_H,
              _capq("P771", 4, H, [1,2,3,4,5,6,7,5,5,6,1,4,6,5,3], 5)),
    ])
    prof("P772", "igmp tcn second standard", [
        _rule("igmp tcn query count must be at least 3", P_I,
              _floorq("P772", 1, I, [1,2,3,4,10,3,3,2,3,5,1,3,9,2,6], 3)),
        _rule("igmp tcn query interval must not exceed 200", P_J,
              _capq("P772", 2, J, [1,10,100,199,200,201,255,200,200,201,50,200,2,201,150], 200)),
        _rule("igmp v3-query-max-response-time must not exceed 2000", P_K,
              _capq("P772", 3, K, [1,100,1000,1999,2000,2001,3000,3175,2000,1500,2000,2001,25,2001,1200], 2000)),
        _rule("igmp version must not exceed 2", P_L,
              _capq("P772", 4, L, [1,2,3,2,2,3,1,3,2,2,2,3,2,1,2], 2)),
    ])
    return P


def _rs_profiles_holdout():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P773", "holdout standard", [
        _rule("igmp last-member-query-count must be exactly 4", P_A,
              _exactq("P773", 1, A, [4,1,4,4,3,4,5,7,4,2,4,6,4,4,1], 4)),
        _rule("igmp limit must be a multiple of 1000", P_E,
              _multq("P773", 2, E, [1000,2000,5000,10000,60000,1,999,1500,30000,12300,1000,7000,2500,64000,9000], 1000)),
        _rule("igmp v3-query-max-response-time must be at least 500", P_K,
              _floorq("P773", 3, K, [1,100,499,500,501,1000,3175,500,500,499,500,2000,25,501,750], 500)),
        _rule("igmp tcn query interval must be a multiple of 5", P_J,
              _multq("P773", 4, J, [5,10,25,100,255,1,4,7,50,245,5,20,6,254,30], 5)),
    ])
    prof("P774", "holdout second standard", [
        _rule("igmp last-member-query-interval must be a multiple of 100", P_B,
              _multq("P774", 1, B, [100,200,500,1000,25500,101,199,150,5000,12300,100,700,250,25499,900], 100)),
        _rule("igmp querier-timeout must be exactly 200", P_G,
              _exactq("P774", 2, G, [200,60,200,200,199,200,201,300,200,100,200,250,200,200,61], 200)),
        _rule("igmp robustness-variable must be at least 2", P_H,
              _floorq("P774", 3, H, [1,2,3,2,1,4,7,2,2,1,2,5,1,3,2], 2)),
        _rule("igmp version must be at least 2", P_L,
              _floorq("P774", 4, L, [2,1,2,2,3,2,1,3,2,2,2,3,2,2,1], 2)),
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
    if not batch_guard("rs_virtualtemplateip", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = _rs_records(_rs_profiles213(), "V213-RS", "rs213",
                          "template_instance_v213", facts, revs)
    records, n_dedup = dedupe(records, all_prompts(
        exclude=PARTS / "rs_virtualtemplateip.jsonl"))
    assert_train_clean(records, "rs_virtualtemplateip")
    assign_splits(records, quota=24)
    write_part("rs_virtualtemplateip", records)
    return report("rs_virtualtemplateip", {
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
    out = _rs_records(_rs_profiles_holdout(), "V213-HRS", "hrs213",
                      "template_instance_v213_holdout", facts, revs)
    for r in out:
        r["split"] = "held_out_v213"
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
PART_NAMES = ("rs_virtualtemplateip",)


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v213 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v213]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v213 parts")
    train_add = sorted((r for r in all_v213 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v213 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v213_additions.jsonl", train_add),
                        ("dev_v213_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/home/hatch/workspace/goals/small-ai-model-for-networking/hidden_files/v213cov/{out_name}")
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
    # v92 added no files (probe-stopped tranche); v93-v212 follow
    for n in range(93, 213):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before203.json")
    after = coverage(base_files + [CORPUS / "train_v213_additions.jsonl",
                                   CORPUS / "dev_v213_additions.jsonl"],
                     "after203.json")
    addendum = {
        "corpus":  "v213 additions (tranche 210, DEPTH, RS, "
                   "ip-under-Virtual-Template profiles P767-P772 only; "
                   "train/dev only; benchmark v1, corpora v1-v212 "
                   "and holdouts v3-v212 frozen, untouched; no new "
                   "combined file — the v3 combined train remains "
                   "the checkpoint)",
        "generator": "gen_corpus_v213.py",
        "plan": "yang-learn/CORPUS_V213_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V213_LOG.md",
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
        "held_out_v213": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v213.jsonl",
            "overlap":  "zero prompts shared with any v1-v213 "
                        "train/dev file, holdout-v3..v212 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v213_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68248,
            "before_v213_raw": before["covered_strict_count"],
            "before_v213_normalized":
                before["covered_strict_normalized"],
            "with_v213_additions_raw": after["covered_strict_count"],
            "with_v213_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note":  "not computed in this build (same as v4-v212): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "RS verdicts via in-generator declarative "
                      "predicates over pyang facts (v3-v5, v23, "
                      "v25, v27, v29, v31, v33, v44, v46, v62, v64, "
                      "v66, v68, v70, v73, v75, v77, v79, v81, v83, v85, v87, v89, v91, v94, v96, v99, v101, v103, v105, v107, v109, v111, v113, v115, v117, v119, v121, v123, v125, v127, v129, v131, v133, v135, v137, v139, v141, v143, v145, v147, v149, v151, v153, v155, v157, v159, v161, v163, v165, v167, v169, v171, v173, v175, v177, v179, v181, v183, v185, v187, v189, v193, v195, v197, v199, v201, v203, v205, v207, v209, v211, v213 method); every batch independently "
                      "verified by fresh checker code "
                      "(verify_v213_rs.py, verify_v213_holdout.py) "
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
            "(v97; repeated in v108/v118/v128/v138/v148/v158/v168/v178/v190), and the 101 NO-GO "
            "Virtual-Template classes of the v206 probe were "
            "excluded at plan time (the 7 ip ones via NO_GO in v212). Extending the library requires "
            "re-validating all prior verdicts and was NOT done.",
            "VRF_DEF_MUST: static routes under ip/route/vrf "
            "require a full /native/vrf definition subtree to "
            "satisfy a cross-tree must; VRF route variants remain "
            "out of IV/SR/TE scope.",
            "NO_RENDERER: no deterministic CLI renderer exists "
            "for the new families, so PV was skipped for them."]}
    (CORPUS / "manifest_v213_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v213": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "rs_virtualtemplateip": gen_rs}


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
