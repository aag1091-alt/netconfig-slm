#!/usr/bin/env python3
"""Corpus v263 generator — DEPTH tranche 260 (RS, Multilink ipv6 profiles).

Plan: yang-learn/CORPUS_V263_PLAN.md. Corpus v1–v262 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v263/*.jsonl,
corpus/holdout_v263.jsonl, corpus/train_v263_additions.jsonl,
corpus/dev_v263_additions.jsonl, corpus/manifest_v263_addendum.json.

RS method is v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44/v46/v48/v50/v54/v56/v58/v60/v62/v64/v66/v68/v70/v73/v75/v77/v79/v81/v83/v85/v87/v89/v91/v94/v96/v99/v101/v103/v105/v107/v109/v111/v113/v115/v117/v119/v121/v123/v125/v127/v129/v131/v133/v135/v137/v139/v141/v143/v145/v147/v149/v151/v153/v155/v157/v159/v161/v163/v165/v167/v169/v171/v173/v175/v177/v179/v181/v183/v185/v187/v189/v191/v195/v197/v199/v201/v203/v205/v207/v209/v211/v213/v215/v217/v219/v221/v223/v225/v227/v229/v232/v234/v237/v239/v241/v243/v245/v247/v249/v251/v253/v255/v257/v259/v261's, unchanged:
hand-authored deployment profiles (P959–P964 train, P965/P966
holdout) embedded in the prompt; each rule is a declarative
predicate over Multilink ipv6 leaves whose base facts come ONLY
from pyang (wide load, via gen_corpus_v4.wide_facts / the v262 classes() table). Source modules
are resolved through the transparent-to-full path index with a
src_modules_any fallback (the v45 _src_for pattern). Profile
verdicts are computed by the in-generator predicates and
re-evaluated independently by verify_v263_rs.py /
verify_v263_holdout.py (fresh code that parses the rule text and
tested value(s) back out of each prompt). Holdout-v263 (P965/P966)
is generated BEFORE the train part and its profile ids never
appear in train/dev (asserted). Every profile targets the 3
distinct leaves of the supply (the v23 P32 collision lesson —
no leaf is reused in two single-leaf rules within a profile).
Supply note
(plan §1): the v262 GO set carries only 3 classes (2 range /
1 enumeration), so profiles carry four rules over the 3
distinct leaves — one single-leaf rule per leaf plus one pair
rule over the two range leaves (the v205/v23 relation-rule
precedent; enum rules use the v23 one-of / must-not-be forms);
no profile reuses a leaf in two single-leaf rules, leaves are
reused across profiles only, each reuse with a different
predicate (the v83/v103 small-supply pattern, extended);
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
PARTS = CORPUS / "parts_v263"
HOLDOUT_FILE = CORPUS / "holdout_v263.jsonl"

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v263_" not in p.name and p.name != "holdout_v263.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v263":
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
    """Holdout profiles P965/P966 never appear in train/dev."""
    for r in records:
        blob = r["prompt"] + r["completion"]
        for pid in ("P965", "P966"):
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


# ------------------------------------------------- v262 paths
# The 3 RS-targeted train rule leaves (plan §1), transparent paths
# verbatim from the v262 classes() table (re-derived 2026-12-13:
# 3 classes, 2 range / 1 enumeration, matching the v252 probe
# counts; there are no other ipv6-under-Multilink GO
# classes, disclosed in the plan).
BASE = "/native/interface/Multilink/ipv6"
P_A = BASE + "/nd/ra/interval/interval_sec"
P_B = BASE + "/nd/ra/specific-route/lifetime"
P_C = BASE + "/nd/ra/specific-route/preference"

A = "The ipv6 nd ra interval"
B = "The ipv6 nd ra specific-route lifetime"
C = "The ipv6 nd ra specific-route preference"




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


PAIRS_AB = [(10, 40), (30, 120), (5, 10), (60, 40), (20, 20), (4, 5), (100, 200), (45, 44), (15, 30), (90, 120), (25, 25), (8, 9), (50, 100), (33, 32), (12, 60)]
PAIRS_AB2 = [(100, 1000), (200, 300), (500, 400), (4, 10), (60, 60), (30, 31), (31, 30), (1000, 2000), (45, 100), (100, 99), (600, 3600), (3600, 600), (12, 120), (120, 12), (50, 51)]
PAIRS_BA = [(100, 1000), (1000, 100), (500, 400), (0, 4), (60, 60), (30, 31), (31, 30), (1000, 2000), (45, 100), (100, 99), (600, 3600), (3600, 600), (12, 120), (120, 12), (50, 51)]


def _enum_oneofq(pid, ri, noun, vals, allowed):
    allowed = list(allowed)
    return [(f"{noun} is set to {v} (scenario {i + 1}). Is that "
             f"allowed?", v in allowed,
             f"profile {pid} rule ({ri}) requires {noun} to be "
             f"one of {', '.join(allowed)}; {v} "
             f"{'is one of them' if v in allowed else 'is not one of them'}")
            for i, v in enumerate(vals)]


def _enum_notq(pid, ri, noun, vals, banned):
    return [(f"{noun} is set to {v} (scenario {i + 1}). Is that "
             f"allowed?", v != banned,
             f"profile {pid} rule ({ri}) forbids {noun} of "
             f"{banned}; {v} "
             f"{'is not ' + banned if v != banned else 'is ' + banned}")
            for i, v in enumerate(vals)]


def _rs_profiles263():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P959", "Multilink ipv6 nd ra basic standard", [
        _rule("ipv6 nd ra interval must not exceed 3600", P_A,
              _capq("P959", 1, A, [4,100,1000,3599,3600,3601,5000,65535,3600,1800,3600,3601,10,3601,2700], 3600)),
        _rule("ipv6 nd ra specific-route lifetime must be at least 1000", P_B,
              _floorq("P959", 2, B, [0,100,999,1000,1001,5000,4294967295,1000,1000,999,1000,10000,2,1001,2000], 1000)),
        _rule("ipv6 nd ra specific-route preference must be one of High, Medium", P_C,
              _enum_oneofq("P959", 3, C, ["High","Medium","Low","High","Medium","Low","High","Medium","Low","High","Medium","Low","High","Medium","Low"], ["High","Medium"])),
        _rule("ipv6 nd ra interval must be below ipv6 nd ra specific-route lifetime", [P_A, P_B],
              _pairq("P959", 4, A, B, PAIRS_AB)),
    ])
    prof("P960", "Multilink ipv6 nd ra second standard", [
        _rule("ipv6 nd ra interval must be at least 60", P_A,
              _floorq("P960", 1, A, [4,10,59,60,61,1000,65535,60,60,59,60,5000,5,61,100], 60)),
        _rule("ipv6 nd ra specific-route lifetime must not exceed 86400", P_B,
              _capq("P960", 2, B, [0,100,1000,86399,86400,86401,100000,4294967295,86400,43200,86400,86401,1,86401,50000], 86400)),
        _rule("ipv6 nd ra specific-route preference must not be Low", P_C,
              _enum_notq("P960", 3, C, ["Low","High","Medium","Low","High","Medium","Low","High","Medium","Low","High","Medium","Low","High","Medium"], "Low")),
        _rule("ipv6 nd ra interval must be below ipv6 nd ra specific-route lifetime", [P_A, P_B],
              _pairq("P960", 4, A, B, PAIRS_AB2)),
    ])
    prof("P961", "Multilink ipv6 nd ra interval standard", [
        _rule("ipv6 nd ra interval must be a multiple of 100", P_A,
              _multq("P961", 1, A, [100,200,500,1000,18000,4,99,150,5000,12300,100,700,250,17999,900], 100)),
        _rule("ipv6 nd ra specific-route lifetime must be a multiple of 1000", P_B,
              _multq("P961", 2, B, [1000,2000,5000,32000,64000,1,999,1500,30000,12300,1000,7000,2500,63999,9000], 1000)),
        _rule("ipv6 nd ra specific-route preference must be one of Medium, Low", P_C,
              _enum_oneofq("P961", 3, C, ["Medium","Low","High","Medium","Low","High","Medium","Low","High","Medium","Low","High","Medium","Low","High"], ["Medium","Low"])),
        _rule("ipv6 nd ra interval must be below ipv6 nd ra specific-route lifetime", [P_A, P_B],
              _pairq("P961", 4, A, B, PAIRS_AB)),
    ])
    prof("P962", "Multilink ipv6 nd ra lifetime standard", [
        _rule("ipv6 nd ra interval must be exactly 600", P_A,
              _exactq("P962", 1, A, [600,4,600,600,599,600,601,65535,600,300,600,1200,600,600,5], 600)),
        _rule("ipv6 nd ra specific-route lifetime must be exactly 86400", P_B,
              _exactq("P962", 2, B, [86400,0,86400,86400,86399,86400,86401,100000,86400,43200,86400,1000,86400,86400,1], 86400)),
        _rule("ipv6 nd ra specific-route preference must not be High", P_C,
              _enum_notq("P962", 3, C, ["High","Medium","Low","High","Medium","Low","High","Medium","Low","High","Medium","Low","High","Medium","Low"], "High")),
        _rule("ipv6 nd ra interval must be below ipv6 nd ra specific-route lifetime", [P_A, P_B],
              _pairq("P962", 4, A, B, PAIRS_AB2)),
    ])
    prof("P963", "Multilink ipv6 nd ra preference standard", [
        _rule("ipv6 nd ra interval must not exceed 10000", P_A,
              _capq("P963", 1, A, [4,100,500,9999,10000,10001,25500,10000,10000,10001,5000,100,20000,10001,7500], 10000)),
        _rule("ipv6 nd ra specific-route lifetime must be at least 10000", P_B,
              _floorq("P963", 2, B, [0,100,9999,10000,10001,50000,4294967295,10000,10000,9999,10000,100000,2,10001,20000], 10000)),
        _rule("ipv6 nd ra specific-route preference must be one of High, Low", P_C,
              _enum_oneofq("P963", 3, C, ["High","Low","Medium","High","Low","Medium","High","Low","Medium","High","Low","Medium","High","Low","Medium"], ["High","Low"])),
        _rule("ipv6 nd ra interval must be below ipv6 nd ra specific-route lifetime", [P_A, P_B],
              _pairq("P963", 4, A, B, PAIRS_AB)),
    ])
    prof("P964", "Multilink ipv6 nd ra relation standard", [
        _rule("ipv6 nd ra interval must be below ipv6 nd ra specific-route lifetime", [P_A, P_B],
              _pairq("P964", 1, A, B, PAIRS_AB2)),
        _rule("ipv6 nd ra interval must be at least 1000", P_A,
              _floorq("P964", 2, A, [4,100,999,1000,1001,5000,65535,1000,1000,999,1000,10000,5,1001,2000], 1000)),
        _rule("ipv6 nd ra specific-route lifetime must not exceed 100000", P_B,
              _capq("P964", 3, B, [0,100,1000,99999,100000,100001,1000000,4294967295,100000,50000,100000,100001,1,100001,75000], 100000)),
        _rule("ipv6 nd ra specific-route preference must not be Medium", P_C,
              _enum_notq("P964", 4, C, ["Medium","High","Low","Medium","High","Low","Medium","High","Low","Medium","High","Low","Medium","High","Low"], "Medium")),
    ])
    return P


def _rs_profiles_holdout():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P965", "Multilink ipv6 nd ra holdout standard", [
        _rule("ipv6 nd ra interval must be a multiple of 15", P_A,
              _multq("P965", 1, A, [15,30,60,300,3600,4,14,16,45,100,15,90,7,65535,120], 15)),
        _rule("ipv6 nd ra specific-route lifetime must be a multiple of 100", P_B,
              _multq("P965", 2, B, [100,200,500,1000,25500,101,199,150,5000,12300,100,700,250,25499,900], 100)),
        _rule("ipv6 nd ra specific-route preference must be one of High", P_C,
              _enum_oneofq("P965", 3, C, ["High","Medium","Low","High","Medium","Low","High","Medium","Low","High","Medium","Low","High","Medium","Low"], ["High"])),
        _rule("ipv6 nd ra specific-route lifetime must be below ipv6 nd ra interval", [P_B, P_A],
              _pairq("P965", 4, B, A, PAIRS_BA)),
    ])
    prof("P966", "Multilink ipv6 nd ra holdout second standard", [
        _rule("ipv6 nd ra interval must be at least 500", P_A,
              _floorq("P966", 1, A, [4,100,499,500,501,1000,65535,500,500,499,500,5000,5,501,750], 500)),
        _rule("ipv6 nd ra specific-route lifetime must not exceed 5000", P_B,
              _capq("P966", 2, B, [0,100,1000,4999,5000,5001,10000,4294967295,5000,2500,5000,5001,1,5001,4000], 5000)),
        _rule("ipv6 nd ra specific-route preference must be one of Low", P_C,
              _enum_oneofq("P966", 3, C, ["Low","High","Medium","Low","High","Medium","Low","High","Medium","Low","High","Medium","Low","High","Medium"], ["Low"])),
        _rule("ipv6 nd ra specific-route lifetime must be below ipv6 nd ra interval", [P_B, P_A],
              _pairq("P966", 4, B, A, PAIRS_BA)),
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
    if not batch_guard("rs_multilinkipv6", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = _rs_records(_rs_profiles263(), "V263-RS", "rs263",
                          "template_instance_v263", facts, revs)
    records, n_dedup = dedupe(records, all_prompts(
        exclude=PARTS / "rs_multilinkipv6.jsonl"))
    assert_train_clean(records, "rs_multilinkipv6")
    assign_splits(records, quota=24)
    write_part("rs_multilinkipv6", records)
    return report("rs_multilinkipv6", {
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
    out = _rs_records(_rs_profiles_holdout(), "V263-HRS", "hrs263",
                      "template_instance_v263_holdout", facts, revs)
    for r in out:
        r["split"] = "held_out_v263"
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
PART_NAMES = ("rs_multilinkipv6",)


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v263 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v263]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v263 parts")
    train_add = sorted((r for r in all_v263 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v263 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v263_additions.jsonl", train_add),
                        ("dev_v263_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/home/hatch/workspace/goals/small-ai-model-for-networking/hidden_files/v263cov/{out_name}")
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
    # v235 added no files (probe-stopped tranche); v236-v262 follow
    for n in range(93, 235):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    for n in range(236, 263):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before263.json")
    after = coverage(base_files + [CORPUS / "train_v263_additions.jsonl",
                                   CORPUS / "dev_v263_additions.jsonl"],
                     "after263.json")
    addendum = {
        "corpus":  "v263 additions (tranche 260, DEPTH, RS, "
                   "Multilink ipv6 profiles P959-P964 only; "
                   "train/dev only; benchmark v1, corpora v1-v262 "
                   "and holdouts v3-v262 frozen, untouched; no new "
                   "combined file — the v3 combined train remains "
                   "the checkpoint)",
        "generator": "gen_corpus_v263.py",
        "plan": "yang-learn/CORPUS_V263_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V263_LOG.md",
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
        "held_out_v263": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v263.jsonl",
            "overlap":  "zero prompts shared with any v1-v263 "
                        "train/dev file, holdout-v3..v262 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v263_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68250,
            "before_v263_raw": before["covered_strict_count"],
            "before_v263_normalized":
                before["covered_strict_normalized"],
            "with_v263_additions_raw": after["covered_strict_count"],
            "with_v263_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note":  "not computed in this build (same as v4-v262): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "RS verdicts via in-generator declarative "
                      "predicates over pyang facts (v3-v5, v23, v25, v27, v29, v31, v33, v44, v46, v62, v64, v66, v68, v70, v73, v75, v77, v79, v81, v83, v85, v87, v89, v91, v94, v96, v99, v101, v103, v105, v107, v109, v111, v113, v115, v117, v119, v121, v123, v125, v127, v129, v131, v133, v135, v137, v139, v141, v143, v145, v147, v149, v151, v153, v155, v157, v159, v161, v163, v165, v167, v169, v171, v173, v175, v177, v179, v181, v183, v185, v187, v189, v195, v197, v199, v201, v203, v205, v207, v209, v211, v213, v215, v217, v219, v221, v223, v225, v227, v229, v232, v234, v237, v239, v241, v243, v245, v247, v249, v251, v253, v255, v257, v259, v261, v263 method); every batch independently "
                      "verified by fresh checker code "
                      "(verify_v263_rs.py, verify_v263_holdout.py) "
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
            "(v97; repeated in v108/v118/v128/v138/v148/v158/v168/v178/v190), and the 9 NO-GO "
            "Multilink classes of the v258 probe were "
            "excluded at plan time and the 3 ipv6-subtree GO classes are in scope (the 6 interface-native GO classes were built in v258/v259 and the 18 ip-subtree GO classes in v260/v261). Extending the library requires "
            "re-validating all prior verdicts and was NOT done.",
            "VRF_DEF_MUST: static routes under ip/route/vrf "
            "require a full /native/vrf definition subtree to "
            "satisfy a cross-tree must; VRF route variants remain "
            "out of IV/SR/TE scope.",
            "PCS_PARENT_MUST: Port-channel-subinterface ground "
            "stays blocked under the chain-only method (v235).",
            "NO_RENDERER: no deterministic CLI renderer exists "
            "for the new families, so PV was skipped for them."]}
    (CORPUS / "manifest_v263_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v263": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "rs_multilinkipv6": gen_rs}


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
