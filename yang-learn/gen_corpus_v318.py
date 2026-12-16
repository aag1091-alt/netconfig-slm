#!/usr/bin/env python3
"""Corpus v318 generator — DEPTH tranche 315 (RS, ip-under-FiftyGigabitEthernet profiles, second/final pass).

Plan: yang-learn/CORPUS_V318_PLAN.md. Corpus v1–v317 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v318/*.jsonl,
corpus/holdout_v318.jsonl, corpus/train_v318_additions.jsonl,
corpus/dev_v318_additions.jsonl, corpus/manifest_v318_addendum.json.

RS method is v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44/v46/v62/
v64/v66/v68/v70/v73/v75/v77/v79/v81/v83/v85/v87/v89/v91/v94/v96/
v99/v101/v103/v105/v107/v109/v111/v113/v115/v117/v119/v121/
v123/v125/v127/v129/v131/v133/v135/v137/v139/v141/v143/v145/
v147/v149/v151/v153/v155/v157/v159/v161/v163/v165/v167/v169/
v171/v173/v175/v177/v179-v317's, unchanged:
hand-authored deployment profiles (P1287–P1289 train, P1290/P1291
holdout) embedded in the prompt; each rule is a declarative
predicate over ip-under-FiftyGigabitEthernet leaves whose base facts come ONLY
from pyang (wide load, via gen_corpus_v4.wide_facts / the v130
classes() table). Source modules are resolved through the
transparent-to-full path index with a src_modules_any fallback
(the v45 _src_for pattern). Profile verdicts are computed by the
in-generator predicates and re-evaluated independently by
verify_v318_rs.py / verify_v318_holdout.py (fresh code that
parses the rule text and tested value(s) back out of each
prompt). Holdout-v318 (P1290/P1291) are generated BEFORE the
train part and its profile ids never appear in train/dev
(asserted). Every profile targets DISTINCT leaves within itself
(the v23 P32 collision lesson). Supply note (plan §1): the v130 GO
set carries 35 classes (35 range / 0 enumeration); this
tranche is the SECOND and FINAL RS pass over that supply (the
v282–v317 multi-pass precedent): it RS-targets ALL 10
eligible range classes remaining after the v131 pass,
disjoint from the 24 v131 leaves (the width<6 igmp/version
range class keeps its
v130 IV/SR/TE depth); the 10 rule slots cover 10 distinct leaves,
every leaf in exactly 1 train profile, so no leaf is reused
within or across train profiles; the holdout profiles
re-predicate 8 of the train leaves with different predicates
and thresholds; disclosed in the plan.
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
PARTS = CORPUS / "parts_v318"
HOLDOUT_FILE = CORPUS / "holdout_v318.jsonl"

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v318_" not in p.name and p.name != "holdout_v318.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v318":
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
    """Holdout profiles P1290/P1291 never appear in train/dev."""
    for r in records:
        blob = r["prompt"] + r["completion"]
        for pid in ("P1290", "P1291"):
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


# ------------------------------------------------- v130 paths (second/final RS pass)
# The 10 RS-targeted range leaves (plan §1) — ALL the
# eligible range classes of the v130 classes() table remaining
# after the v131 pass, in table order, transparent paths
# verbatim from that table (re-derived 2026-12-15: exactly 35
# classes, 35 range / 0 enumeration, matching the v130
# derivation; the width<6 igmp/version
# class is not an RS target in this tranche).
P_A = "/native/interface/FiftyGigabitEthernet/ip/igmp/helper-address/udl/MFR"
P_B = "/native/interface/FiftyGigabitEthernet/ip/igmp/mroute-proxy/MFR"
P_C = "/native/interface/FiftyGigabitEthernet/ip/igmp/tcn/query/count"
P_D = "/native/interface/FiftyGigabitEthernet/ip/igmp/tcn/query/interval"
P_E = "/native/interface/FiftyGigabitEthernet/ip/igmp/v3-query-max-response-time"
P_F = "/native/interface/FiftyGigabitEthernet/ip/router-ospf/ospf/message-digest-key/id"
P_G = "/native/interface/FiftyGigabitEthernet/ip/router-ospf/ospf/message-digest-key/md5/auth-type"
P_H = "/native/interface/FiftyGigabitEthernet/ip/router-ospf/ospf/multi-area/multi-area-id-cost/cost"
P_I = "/native/interface/FiftyGigabitEthernet/ip/router-ospf/ospf/multi-area/multi-area-id-delay/delay/normalize/interval"
P_J = "/native/interface/FiftyGigabitEthernet/ip/router-ospf/ospf/multi-area/multi-area-id-delay/delay/normalize/offset"

A = "The igmp helper-address MFR"
B = "The igmp mroute-proxy MFR"
C = "The igmp tcn query count"
D = "The igmp tcn query interval"
E = "The igmp v3-query-max-response-time"
F = "The ospf message-digest-key id"
G = "The ospf message-digest-key md5 auth-type"
H = "The ospf multi-area cost"
I = "The ospf multi-area delay-normalize interval"
J = "The ospf multi-area delay-normalize offset"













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


def _rs_profiles318():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P1287", "ip igmp helper proxy second pass standard", [
        _rule("igmp helper-address MFR must not exceed 1000000000", P_A,
              _capq("P1287", 1, A, [0, 1, 500000000, 999999999, 1000000000, 1000000000, 1000000001, 2147483647, 1000000000, 500000000, 1000000000, 1000000001, 0, 1000000001, 1573741824], 1000000000)),
        _rule("igmp mroute-proxy MFR must be at least 1000000", P_B,
              _floorq("P1287", 2, B, [0, 1, 999999, 1000000, 1000000, 1000001, 2147483647, 1000000, 1000000, 999999, 1000000, 2147483647, 0, 1000001, 1074241823], 1000000)),
        _rule("igmp tcn query count must not exceed 8", P_C,
              _capq("P1287", 3, C, [1, 2, 4, 7, 8, 8, 9, 10, 8, 4, 8, 9, 1, 9, 9], 8)),
        _rule("igmp tcn query interval must be a multiple of 5", P_D,
              _multq("P1287", 4, D, [5, 10, 15, 20, 25, 6, 7, 8, 30, 35, 9, 40, 10, 45, 50], 5)),
    ])
    prof("P1288", "ip ospf key second pass standard", [
        _rule("igmp v3-query-max-response-time must be at least 500", P_E,
              _floorq("P1288", 1, E, [1, 2, 499, 500, 500, 501, 3175, 500, 500, 499, 500, 3175, 1, 501, 1837], 500)),
        _rule("ospf message-digest-key id must not exceed 200", P_F,
              _capq("P1288", 2, F, [1, 2, 100, 199, 200, 200, 201, 255, 200, 100, 200, 201, 1, 201, 228], 200)),
        _rule("ospf message-digest-key md5 auth-type must be exactly 3", P_G,
              _exactq("P1288", 3, G, [3, 0, 3, 3, 2, 3, 4, 7, 3, 1, 3, 7, 3, 3, 1], 3)),
        _rule("ospf multi-area cost must be a multiple of 1000", P_H,
              _multq("P1288", 4, H, [1000, 2000, 3000, 4000, 5000, 1001, 1002, 1003, 6000, 7000, 1004, 8000, 1005, 9000, 10000], 1000)),
    ])
    prof("P1289", "ip ospf multi-area second pass standard", [
        _rule("ospf multi-area delay-normalize interval must not exceed 10000000", P_I,
              _capq("P1289", 1, I, [1, 2, 5000000, 9999999, 10000000, 10000000, 10000001, 16777215, 10000000, 5000000, 10000000, 10000001, 1, 10000001, 13388608], 10000000)),
        _rule("ospf multi-area delay-normalize offset must be at least 1000000", P_J,
              _floorq("P1289", 2, J, [0, 1, 999999, 1000000, 1000000, 1000001, 16777215, 1000000, 1000000, 999999, 1000000, 16777215, 0, 1000001, 8888607], 1000000)),
    ])
    return P


def _rs_profiles_holdout318():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P1290", "ip holdout second pass standard", [
        _rule("igmp helper-address MFR must be at least 500000000", P_A,
              _floorq("P1290", 1, A, [0, 1, 499999999, 500000000, 500000000, 500000001, 2147483647, 500000000, 500000000, 499999999, 500000000, 2147483647, 0, 500000001, 1323741823], 500000000)),
        _rule("igmp mroute-proxy MFR must not exceed 2000000000", P_B,
              _capq("P1290", 2, B, [0, 1, 1000000000, 1999999999, 2000000000, 2000000000, 2000000001, 2147483647, 2000000000, 1000000000, 2000000000, 2000000001, 0, 2000000001, 2073741824], 2000000000)),
        _rule("igmp tcn query interval must be at least 100", P_D,
              _floorq("P1290", 3, D, [1, 2, 99, 100, 100, 101, 255, 100, 100, 99, 100, 255, 1, 101, 177], 100)),
        _rule("igmp v3-query-max-response-time must not exceed 2000", P_E,
              _capq("P1290", 4, E, [1, 2, 1000, 1999, 2000, 2000, 2001, 3175, 2000, 1000, 2000, 2001, 1, 2001, 2588], 2000)),
    ])
    prof("P1291", "ip holdout second pass relation standard", [
        _rule("ospf message-digest-key id must be a multiple of 10", P_F,
              _multq("P1291", 1, F, [10, 20, 30, 40, 50, 11, 12, 13, 60, 70, 14, 80, 15, 90, 100], 10)),
        _rule("ospf message-digest-key md5 auth-type must not exceed 5", P_G,
              _capq("P1291", 2, G, [0, 1, 2, 4, 5, 5, 6, 7, 5, 2, 5, 6, 0, 6, 6], 5)),
        _rule("ospf multi-area cost must be at least 10000", P_H,
              _floorq("P1291", 3, H, [1, 2, 9999, 10000, 10000, 10001, 65535, 10000, 10000, 9999, 10000, 65535, 1, 10001, 37767], 10000)),
        _rule("ospf multi-area delay-normalize interval must be a multiple of 100000", P_I,
              _multq("P1291", 4, I, [100000, 200000, 300000, 400000, 500000, 100001, 100002, 100003, 600000, 700000, 100004, 800000, 100005, 900000, 1000000], 100000)),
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
    if not batch_guard("rs_50ip", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = _rs_records(_rs_profiles318(), "V318-RS", "rs318",
                          "template_instance_v318", facts, revs)
    records, n_dedup = dedupe(records, all_prompts(
        exclude=PARTS / "rs_50ip.jsonl"))
    assert_train_clean(records, "rs_50ip")
    assign_splits(records, quota=10)
    write_part("rs_50ip", records)
    return report("rs_50ip", {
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
    out = _rs_records(_rs_profiles_holdout318(), "V318-HRS", "hrs318",
                      "template_instance_v318_holdout", facts, revs)
    for r in out:
        r["split"] = "held_out_v318"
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
PART_NAMES = ("rs_50ip",)


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v318 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v318]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v318 parts")
    train_add = sorted((r for r in all_v318 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v318 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v318_additions.jsonl", train_add),
                        ("dev_v318_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/home/hatch/workspace/goals/small-ai-model-for-networking/hidden_files/v318cov/{out_name}")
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
    # v235 added no files (probe-stopped tranche); v236-v317 follow
    for n in range(93, 235):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    for n in range(236, 318):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before318.json")
    after = coverage(base_files + [CORPUS / "train_v318_additions.jsonl",
                                   CORPUS / "dev_v318_additions.jsonl"],
                     "after318.json")
    addendum = {
        "corpus":  "v318 additions (tranche 315, DEPTH, RS, "
                   "ip-under-FiftyGigabitEthernet profiles P1287-P1289 only (second/final RS pass); "
                   "train/dev only; benchmark v1, corpora v1-v317 "
                   "and holdouts v3-v317 frozen, untouched; no new "
                   "combined file — the v3 combined train remains "
                   "the checkpoint)",
        "generator": "gen_corpus_v318.py",
        "plan": "yang-learn/CORPUS_V318_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V318_LOG.md",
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
        "held_out_v318": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v318.jsonl",
            "overlap":  "zero prompts shared with any v1-v318 "
                        "train/dev file, holdout-v3..v317 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v318_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68248,
            "before_v318_raw": before["covered_strict_count"],
            "before_v318_normalized":
                before["covered_strict_normalized"],
            "with_v318_additions_raw": after["covered_strict_count"],
            "with_v318_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note":  "not computed in this build (same as v4-v317): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "RS verdicts via in-generator declarative "
                      "predicates over pyang facts (v3-v5, v23, "
                      "v25, v27, v29, v31, v33, v44, v46, v62, v64, "
                      "v66, v68, v70, v73, v75, v77, v79, v81, v83, v85, v87, v89, v91, v94, v96, v99, v101, v103, v105, v107, v109, v111, v113, v115, v117, v281-v317 method); every batch independently "
                      "verified by fresh checker code "
                      "(verify_v318_rs.py, verify_v318_holdout.py) "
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
            "Cisco-IOS-XE-track (v78), and the three direct radius-server leaves fail as plain members of their own container (v80), and the five snmp pimstdmib period leaves fail on the Cisco-IOS-XE-multicast:pimstdmib member (v84), and all 19 buffers candidates fail (v86), and the four mac classes and two system mmode classes fail (v88), and the 83 smaller-subtree classes fail (v90), and the whole /native/ip + /native/ipv6 trees fail (v92), and the 62 NO-GO FiftyGigabitEthernet classes of the v124 probe fail, and the four ospfv3 multi-area-id-cost classes reject leaf-omitted SR/TE states (v95/v106/v116/v126), and the 10 remaining selected range classes of the v130 ip-under-FiftyGigabitEthernet supply are in scope for RS in v318 (second/final RS pass; v131 covered the first 24, the 35 GO classes were built for IV/SR/TE in v130; the width<6 igmp/version range class keeps that depth and is not an RS target here, and there are no enumeration classes in this supply). Extending the library requires "
            "re-validating all prior verdicts and was NOT done.",
            "VRF_DEF_MUST: static routes under ip/route/vrf "
            "require a full /native/vrf definition subtree to "
            "satisfy a cross-tree must; VRF route variants remain "
            "out of IV/SR/TE scope.",
            "NO_RENDERER: no deterministic CLI renderer exists "
            "for the new families, so PV was skipped for them."]}
    (CORPUS / "manifest_v318_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v318": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "rs_50ip": gen_rs}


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
