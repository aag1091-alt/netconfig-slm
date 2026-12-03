#!/usr/bin/env python3
"""Corpus v27 generator — DEPTH tranche 25 (RS, policy profiles).

Plan: yang-learn/CORPUS_V27_PLAN.md. Corpus v1–v26 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v27/*.jsonl,
corpus/holdout_v27.jsonl, corpus/train_v27_additions.jsonl,
corpus/dev_v27_additions.jsonl, corpus/manifest_v27_addendum.json.

RS method is v23/v25's, unchanged: hand-authored deployment
profiles (P47–P52 train, P53/P54 holdout) embedded in the prompt;
each rule is a declarative predicate over policy leaves whose
base facts come ONLY from pyang (wide load, via
gen_corpus_v4.wide_facts). Profile verdicts are computed by the
in-generator predicates and re-evaluated independently by
verify_v27_rs.py / verify_v27_holdout.py (fresh code that parses
the rule text and tested value(s) back out of each prompt).
Holdout-v27 (P53/P54) is generated BEFORE the train part and its
profile ids never appear in train/dev (asserted). Every profile
targets four DISTINCT leaves (the v23 P32 collision lesson).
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
PARTS = CORPUS / "parts_v27"
HOLDOUT_FILE = CORPUS / "holdout_v27.jsonl"

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v27_" not in p.name and p.name != "holdout_v27.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v27":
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
    """Holdout profiles P53/P54 never appear in train/dev."""
    for r in records:
        blob = r["prompt"] + r["completion"]
        for pid in ("P53", "P54"):
            if f"profile {pid}" in blob:
                raise SystemExit(
                    f"{where}: record {r['id']} uses holdout "
                    f"profile {pid}")


# ------------------------------------------------------------ policy paths
P_COS = "/native/policy/class-map/match/cos"
P_QOSG = "/native/policy/class-map/match/qos-group"
P_TC = "/native/policy/class-map/match/traffic-class"
P_DC = "/native/policy/class-map/match/discard-class"
P_FRDLCI = "/native/policy/class-map/match/fr-dlci"
P_AGIDX = "/native/policy/class-map/match/access-group/index"
P_SGT = "/native/policy/class-map/match/sgt-name"
P_EFP = "/native/policy/class-map/match/service/efp"
P_AMP = ("/native/policy/class-map/match/"
         "authorizing-method-priority/equal")
P_PREMATCH = "/native/policy/class-map/prematch"
P_CMTYPE = "/native/policy/class-map/type"
P_PMTYPE = "/native/policy/policy-map/type"
P_BITS = ("/native/policy/policy-map/class/action-list/"
          "action-param/bandwidth-case/bandwidth/bits")
P_BPCT = ("/native/policy/policy-map/class/action-list/"
          "action-param/bandwidth-case/bandwidth/percent")
P_PPCT = ("/native/policy/policy-map/class/action-list/"
          "action-param/priority-case/priority/priority-type/"
          "percent/percent")
P_BURST = ("/native/policy/policy-map/class/action-list/"
           "action-param/priority-case/priority/burst")
P_FQQL = ("/native/policy/policy-map/class/action-list/"
          "action-param/fair-queue-case/fair-queue/queue-limit")
P_TRUST = ("/native/policy/policy-map/class/action-list/"
           "action-param/trust-case/trust")
P_EVNUM = "/native/policy/policy-map/event/class-number/number"


# ------------------------------------------------------------ question builders
def _rule(text, paths, questions):
    if isinstance(paths, str):
        paths = [paths]
    return {"text": text, "paths": paths, "questions": questions}


def _capq(pid, ri, noun, vals, cap):
    return [(f"{noun} is set to {v} (scenario {i + 1}). Is that "
             f"allowed?", v <= cap,
             f"profile {pid} rule ({ri}) caps {noun[4:]} at {cap}; "
             f"{v} {'is within the cap' if v <= cap else 'exceeds it'}")
            for i, v in enumerate(vals)]


def _floorq(pid, ri, noun, vals, floor):
    return [(f"{noun} is set to {v} (scenario {i + 1}). Is that "
             f"allowed?", v >= floor,
             f"profile {pid} rule ({ri}) requires {noun[4:]} of at "
             f"least {floor}; {v} "
             f"{'meets it' if v >= floor else 'is below it'}")
            for i, v in enumerate(vals)]


def _multq(pid, ri, noun, vals, mult):
    return [(f"{noun} is set to {v} (scenario {i + 1}). Is that "
             f"allowed?", v % mult == 0,
             f"profile {pid} rule ({ri}) requires {noun[4:]} to be "
             f"a multiple of {mult}; {v} "
             f"{'is one' if v % mult == 0 else 'is not one'}")
            for i, v in enumerate(vals)]


def _exactq(pid, ri, noun, vals, target):
    return [(f"{noun} is set to {v} (scenario {i + 1}). Is that "
             f"allowed?", v == target,
             f"profile {pid} rule ({ri}) requires {noun[4:]} of "
             f"exactly {target}; {v} "
             f"{'is ' + str(target) if v == target else 'is not ' + str(target)}")
            for i, v in enumerate(vals)]


def _enum_eqq(pid, ri, noun, short, vals, target):
    return [(f"{noun} is set to {v} (scenario {i + 1}). Is that "
             f"allowed?", v == target,
             f"profile {pid} rule ({ri}) requires {short} to be "
             f"{target}; {v} "
             f"{'is ' + target if v == target else 'is not ' + target}")
            for i, v in enumerate(vals)]


def _enum_notq(pid, ri, noun, short, vals, banned):
    return [(f"{noun} is set to {v} (scenario {i + 1}). Is that "
             f"allowed?", v != banned,
             f"profile {pid} rule ({ri}) forbids {short} of "
             f"{banned}; {v} "
             f"{'is not ' + banned if v != banned else 'is ' + banned}")
            for i, v in enumerate(vals)]


def _pairq(pid, ri, noun_a, noun_b, pairs):
    return [(f"Policy is configured with {noun_a} {a} and {noun_b} "
             f"{b} (scenario {i + 1}). Is that allowed?", a < b,
             f"profile {pid} rule ({ri}) requires the {noun_a} to "
             f"be below the {noun_b}; {a} "
             f"{'is below' if a < b else 'is not below'} {b}")
            for i, (a, b) in enumerate(pairs)]


COS = "The policy class-map match cos"
QOSG = "The policy class-map match qos-group"
TC = "The policy class-map match traffic-class"
DC = "The policy class-map match discard-class"
FRDLCI = "The policy class-map match fr-dlci"
AGIDX = "The policy class-map match access-group index"
SGT = "The policy class-map match sgt-name"
EFP = "The policy class-map match service efp"
AMP = "The policy class-map match authorizing-method-priority equal"
EVNUM = "The policy-map event class-number number"
BITS = "The policy-map bandwidth bits"
BPCT = "The policy-map bandwidth percent"
PPCT = "The policy-map priority percent"
BURST = "The policy-map priority burst"
FQQL = "The policy-map fair-queue queue-limit"
PREMATCH = "The policy class-map prematch"
CMTYPE = "The policy class-map type"
PMTYPE = "The policy-map type"
TRUST = "The policy-map trust"
PREMATCH_S = "the policy class-map prematch"
CMTYPE_S = "the policy class-map type"
PMTYPE_S = "the policy-map type"
TRUST_S = "the policy-map trust"
PREMATCH_ALL = ["match-all", "match-any", "match-none", "match-all",
                "match-all", "match-any", "match-all", "match-none",
                "match-all", "match-any", "match-all", "match-none",
                "match-all", "match-all", "match-any"]
CMTYPE_TRAFFIC = ["traffic", "inspect", "traffic", "control",
                  "traffic", "appnav", "traffic", "stack", "traffic",
                  "inspect", "traffic", "multicast-flows", "traffic",
                  "traffic", "control"]
TRUST_NOT_COS = ["dscp", "cos", "ip-precedence", "dscp", "cos",
                 "dscp", "ip-precedence", "cos", "dscp",
                 "ip-precedence", "dscp", "cos", "dscp",
                 "ip-precedence", "dscp"]
PMTYPE_QUEUEING = ["queueing", "inspect", "queueing", "control",
                   "queueing", "appnav", "queueing", "service",
                   "queueing", "epbr", "queueing", "umbrella",
                   "queueing", "queueing", "control"]
PMTYPE_INSPECT = ["inspect", "queueing", "inspect", "control",
                  "inspect", "service", "inspect", "appnav",
                  "inspect", "epbr", "inspect", "umbrella",
                  "inspect", "inspect", "queueing"]


def _rs_profiles27():
    P = []

    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})

    prof("P47", "policy core design standard", [
        _rule("policy class-map match cos must not exceed 5", P_COS,
              _capq("P47", 1, COS,
                    [0, 1, 2, 3, 4, 5, 6, 7, 5, 4, 5, 6, 3, 5, 7],
                    5)),
        _rule("policy class-map match qos-group must be at least "
              "10", P_QOSG,
              _floorq("P47", 2, QOSG,
                      [0, 1, 5, 9, 10, 11, 25, 50, 99, 10, 20, 9,
                       10, 75, 3], 10)),
        _rule("policy-map bandwidth bits must not exceed 10000000",
              P_BITS,
              _capq("P47", 3, BITS,
                    [100, 8000, 100000, 1000000, 9999999, 10000000,
                     10000001, 20000000, 40000000, 10000000, 5000000,
                     10000000, 15000000, 1000, 10000001], 10000000)),
        _rule("policy class-map prematch must be match-all",
              P_PREMATCH,
              _enum_eqq("P47", 4, PREMATCH, PREMATCH_S, PREMATCH_ALL,
                        "match-all")),
    ])
    prof("P48", "policy queueing discipline", [
        _rule("policy-map bandwidth percent must be at least 25",
              P_BPCT,
              _floorq("P48", 1, BPCT,
                      [1, 5, 10, 24, 25, 26, 50, 75, 100, 25, 30,
                       24, 25, 60, 15], 25)),
        _rule("policy-map fair-queue queue-limit must be a multiple "
              "of 100", P_FQQL,
              _multq("P48", 2, FQQL,
                     [100, 200, 1000, 10000, 32700, 1, 99, 101, 150,
                      250, 100, 500, 1000, 50, 30000], 100)),
        _rule("policy class-map match traffic-class must not "
              "exceed 5", P_TC,
              _capq("P48", 3, TC,
                    [1, 2, 3, 4, 5, 6, 7, 5, 3, 5, 6, 2, 5, 7, 4],
                    5)),
        _rule("policy class-map match fr-dlci must be at least "
              "100", P_FRDLCI,
              _floorq("P48", 4, FRDLCI,
                      [16, 50, 99, 100, 101, 200, 500, 1007, 100,
                       150, 99, 100, 300, 42, 100], 100)),
    ])
    prof("P49", "policy threshold policy", [
        _rule("policy class-map match discard-class must be at "
              "least 2", P_DC,
              _floorq("P49", 1, DC,
                      [0, 1, 2, 3, 4, 5, 6, 7, 2, 4, 1, 2, 6, 0, 2],
                      2)),
        _rule("policy class-map match access-group index must not "
              "exceed 2000", P_AGIDX,
              _capq("P49", 2, AGIDX,
                    [1, 100, 500, 1999, 2000, 2001, 2500, 2799, 2000,
                     1000, 2000, 2200, 42, 2001, 1500], 2000)),
        _rule("policy-map priority burst must be a multiple of "
              "1000", P_BURST,
              _multq("P49", 3, BURST,
                     [1000, 2000, 64000, 100000, 2000000, 32, 999,
                      1001, 1500, 2500, 1000, 5000, 1000, 500,
                      1000000], 1000)),
        _rule("policy class-map type must be traffic", P_CMTYPE,
              _enum_eqq("P49", 4, CMTYPE, CMTYPE_S, CMTYPE_TRAFFIC,
                        "traffic")),
    ])
    prof("P50", "policy conservative edge", [
        _rule("policy class-map match cos must be at least 2",
              P_COS,
              _floorq("P50", 1, COS,
                      [0, 1, 2, 3, 4, 5, 6, 7, 2, 4, 1, 2, 6, 0, 2],
                      2)),
        _rule("policy class-map match sgt-name must not exceed "
              "10000", P_SGT,
              _capq("P50", 2, SGT,
                    [2, 100, 1000, 9999, 10000, 10001, 20000, 65519,
                     10000, 5000, 10000, 15000, 42, 10001, 7777],
                    10000)),
        _rule("policy-map event class-number number must not "
              "exceed 200", P_EVNUM,
              _capq("P50", 3, EVNUM,
                    [1, 10, 50, 100, 199, 200, 201, 254, 200, 150,
                     200, 220, 42, 201, 100], 200)),
        _rule("policy class-map match service efp must be at "
              "least 100", P_EFP,
              _floorq("P50", 4, EFP,
                      [1, 10, 50, 99, 100, 101, 500, 1000, 4000, 100,
                       200, 99, 100, 777, 50], 100)),
    ])
    prof("P51", "policy relation standard", [
        _rule("the policy-map bandwidth percent must be below the "
              "policy-map priority percent", [P_BPCT, P_PPCT],
              _pairq("P51", 1, "bandwidth percent",
                     "priority percent",
                     [(10, 50), (50, 50), (50, 10), (1, 100),
                      (25, 25), (30, 31), (31, 30), (100, 100),
                      (20, 80), (80, 20), (49, 50), (50, 49),
                      (5, 95), (95, 5), (1, 2)])),
        _rule("policy class-map match qos-group must not exceed "
              "50", P_QOSG,
              _capq("P51", 2, QOSG,
                    [0, 5, 10, 25, 49, 50, 51, 75, 99, 50, 30, 50,
                     60, 7, 51], 50)),
        _rule("policy-map trust must not be cos", P_TRUST,
              _enum_notq("P51", 3, TRUST, TRUST_S, TRUST_NOT_COS,
                         "cos")),
        _rule("policy-map bandwidth bits must be exactly 8000",
              P_BITS,
              _exactq("P51", 4, BITS,
                      [8000, 7999, 8001, 100, 8000, 16000, 8000,
                       100000, 8000, 4000, 8000, 7000, 8000,
                       40000000, 8010], 8000)),
    ])
    prof("P52", "policy strict core", [
        _rule("policy class-map match authorizing-method-priority "
              "equal must not exceed 200", P_AMP,
              _capq("P52", 1, AMP,
                    [1, 10, 50, 100, 199, 200, 201, 254, 200, 150,
                     200, 220, 42, 201, 100], 200)),
        _rule("policy class-map match fr-dlci must be a multiple "
              "of 10", P_FRDLCI,
              _multq("P52", 2, FRDLCI,
                     [20, 100, 200, 500, 1000, 16, 99, 101, 150,
                      155, 100, 300, 1000, 42, 990], 10)),
        _rule("policy-map priority percent must be at least 10",
              P_PPCT,
              _floorq("P52", 3, PPCT,
                      [1, 5, 9, 10, 11, 25, 50, 100, 10, 20, 9, 10,
                       75, 3, 10], 10)),
        _rule("policy-map type must be queueing", P_PMTYPE,
              _enum_eqq("P52", 4, PMTYPE, PMTYPE_S, PMTYPE_QUEUEING,
                        "queueing")),
    ])
    return P


def _rs_profiles_holdout():
    P = []

    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})

    prof("P53", "policy reserved standard", [
        _rule("policy-map bandwidth bits must be at least 1000000",
              P_BITS,
              _floorq("P53", 1, BITS,
                      [100, 8000, 100000, 999999, 1000000, 1000001,
                       5000000, 40000000, 1000000, 500000, 1000000,
                       2000000, 999999, 1000000, 10000000], 1000000)),
        _rule("policy class-map match cos must not exceed 3",
              P_COS,
              _capq("P53", 2, COS,
                    [0, 1, 2, 3, 4, 5, 6, 7, 3, 2, 3, 4, 1, 3, 5],
                    3)),
        _rule("policy-map type must be inspect", P_PMTYPE,
              _enum_eqq("P53", 3, PMTYPE, PMTYPE_S, PMTYPE_INSPECT,
                        "inspect")),
        _rule("policy-map fair-queue queue-limit must be a "
              "multiple of 1000", P_FQQL,
              _multq("P53", 4, FQQL,
                     [1000, 2000, 10000, 32000, 1000, 1, 999, 1001,
                      1500, 1000, 5000, 2500, 1000, 32768, 3000],
                     1000)),
    ])
    prof("P54", "policy holdout relation standard", [
        _rule("policy class-map match qos-group must be exactly "
              "42", P_QOSG,
              _exactq("P54", 1, QOSG,
                      [42, 41, 43, 0, 42, 99, 42, 1, 42, 50, 42, 40,
                       42, 10, 44], 42)),
        _rule("the policy class-map match traffic-class must be "
              "below the policy class-map match discard-class",
              [P_TC, P_DC],
              _pairq("P54", 2, "traffic-class", "discard-class",
                     [(1, 5), (5, 5), (5, 1), (1, 7), (3, 3),
                      (2, 3), (3, 2), (7, 7), (2, 6), (6, 2),
                      (4, 5), (5, 4), (1, 2), (2, 1), (1, 0)])),
        _rule("policy class-map match sgt-name must be a multiple "
              "of 100", P_SGT,
              _multq("P54", 3, SGT,
                     [100, 200, 1000, 10000, 65500, 2, 99, 101, 150,
                      250, 100, 500, 1000, 50, 31300], 100)),
        _rule("policy-map bandwidth percent must not exceed 75",
              P_BPCT,
              _capq("P54", 4, BPCT,
                    [1, 10, 25, 50, 74, 75, 76, 100, 75, 60, 75, 80,
                     33, 76, 50], 75)),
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
    if not batch_guard("rs_policy", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = _rs_records(_rs_profiles27(), "V27-RS", "rs27",
                          "template_instance_v27", facts, revs)
    records, n_dedup = dedupe(records, all_prompts(
        exclude=PARTS / "rs_policy.jsonl"))
    assert_train_clean(records, "rs_policy")
    assign_splits(records, quota=24)
    write_part("rs_policy", records)
    return report("rs_policy", {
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
    out = _rs_records(_rs_profiles_holdout(), "V27-HRS", "hrs27",
                      "template_instance_v27_holdout", facts, revs)
    for r in out:
        r["split"] = "held_out_v27"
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
PART_NAMES = ("rs_policy",)


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v27 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v27]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v27 parts")
    train_add = sorted((r for r in all_v27 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v27 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v27_additions.jsonl", train_add),
                        ("dev_v27_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/tmp/v27cov/{out_name}")
        cov_out.parent.mkdir(parents=True, exist_ok=True)
        cmd = [sys.executable, str(HERE / "v3_coverage.py"),
               "--cache", str(V4.COV_CACHE),
               "--files"] + [str(f) for f in files] + \
              ["--out", str(cov_out)]
        subprocess.run(cmd, check=True, capture_output=True,
                       text=True)
        return json.loads(cov_out.read_text())

    base_files = [CORPUS / "train_v3_combined.jsonl"]
    for n in range(4, 27):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before27.json")
    after = coverage(base_files + [CORPUS / "train_v27_additions.jsonl",
                                   CORPUS / "dev_v27_additions.jsonl"],
                     "after27.json")
    addendum = {
        "corpus": "v27 additions (tranche 25, DEPTH, RS, policy "
                  "profiles P47-P52 only; train/dev only; "
                  "benchmark v1, corpora v1-v26 and holdouts "
                  "v3-v26 frozen, untouched; no new combined file "
                  "— the v3 combined train remains the checkpoint)",
        "generator": "gen_corpus_v27.py",
        "plan": "yang-learn/CORPUS_V27_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V27_LOG.md",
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
        "held_out_v27": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v27.jsonl",
            "overlap": "zero prompts shared with any v1-v27 "
                       "train/dev file, holdout-v3..v26 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v27_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68248,
            "before_v27_raw": before["covered_strict_count"],
            "before_v27_normalized":
                before["covered_strict_normalized"],
            "with_v27_additions_raw": after["covered_strict_count"],
            "with_v27_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note": "not computed in this build (same as v4-v26): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "RS verdicts via in-generator declarative "
                      "predicates over pyang facts (v3-v5, v23, "
                      "v25 method); every batch independently "
                      "verified by fresh checker code "
                      "(verify_v27_rs.py, verify_v27_holdout.py) "
                      "that re-evaluates each verdict by parsing "
                      "the rule text and tested value(s) out of "
                      "the prompt; all additions prompt-deduped "
                      "against every earlier split, part and "
                      "holdout",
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
    (CORPUS / "manifest_v27_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v27": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "rs_policy": gen_rs}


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
