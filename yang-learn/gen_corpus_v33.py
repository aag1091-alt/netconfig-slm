#!/usr/bin/env python3
"""Corpus v33 generator — DEPTH tranche 31 (RS, AAA profiles).

Plan: yang-learn/CORPUS_V33_PLAN.md. Corpus v1–v32 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v33/*.jsonl,
corpus/holdout_v33.jsonl, corpus/train_v33_additions.jsonl,
corpus/dev_v33_additions.jsonl, corpus/manifest_v33_addendum.json.

RS method is v23/v25/v27/v29/v31's, unchanged: hand-authored
deployment profiles (P71–P76 train, P77/P78 holdout) embedded in
the prompt; each rule is a declarative predicate over AAA
leaves whose base facts come ONLY from pyang (wide load, via
gen_corpus_v4.wide_facts). Profile verdicts are computed by the
in-generator predicates and re-evaluated independently by
verify_v33_rs.py / verify_v33_holdout.py (fresh code that parses
the rule text and tested value(s) back out of each prompt).
Holdout-v33 (P77/P78) is generated BEFORE the train part and its
profile ids never appear in train/dev (asserted). Every profile
targets at least four DISTINCT leaves (the v23 P32 collision
lesson).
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
PARTS = CORPUS / "parts_v33"
HOLDOUT_FILE = CORPUS / "holdout_v33.jsonl"

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v33_" not in p.name and p.name != "holdout_v33.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v33":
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
    """Holdout profiles P77/P78 never appear in train/dev."""
    for r in records:
        blob = r["prompt"] + r["completion"]
        for pid in ("P77", "P78"):
            if f"profile {pid}" in blob:
                raise SystemExit(
                    f"{where}: record {r['id']} uses holdout "
                    f"profile {pid}")


# ------------------------------------------------------------ aaa paths
P_AAA = "/native/aaa"
P_MAXSESS = P_AAA + "/max-sessions"
P_SESSID = P_AAA + "/session-id"
P_JITTER = P_AAA + "/accounting/jitter/maximum"
P_ATTEMPTS = P_AAA + "/authentication/attempts/login"
P_DISPLAY = P_AAA + "/login/display"
P_TRACK = P_AAA + "/login/success-track-conf-time"
P_ROUTE = P_AAA + "/route/download/update-period"
P_DYNAUTH = P_AAA + "/server/radius/dynamic-author/port"
P_MAXFAIL = P_AAA + "/local/authentication/attempts/max-fail"
P_MEMDIS = P_AAA + "/memory/threshold/accounting/disable"
P_MEMREJ = P_AAA + "/memory/threshold/authentication/reject"
P_CC = P_AAA + "/common-criteria"
P_CC_MINLEN = P_CC + "/min-length"
P_CC_CHARCH = P_CC + "/char-changes"
P_CC_LOWER = P_CC + "/lower-case"
P_CC_UPPER = P_CC + "/upper-case"
P_CC_NUM = P_CC + "/numeric-count"
P_CC_SPECIAL = P_CC + "/special-case"
P_CC_DAY = P_CC + "/lifetime/day"
P_CC_HOURS = P_CC + "/lifetime/hours"
P_CC_MINUTES = P_CC + "/lifetime/minutes"
P_CC_MONTH = P_CC + "/lifetime/month"
P_CC_YEAR = P_CC + "/lifetime/year"
P_DEADTIME = P_AAA + "/group/server/radius/deadtime"
P_DSCP_ACCT = P_AAA + "/group/server/radius/dscp/acct"
P_MACDELIM = P_AAA + "/group/server/radius/mac-delimiter"
P_TAC_TO = P_AAA + "/group/server/tacacsplus/timeout"
P_TAC_PICK = P_AAA + "/group/server/tacacsplus/pick-method"
P_ACCT_CMD_LEVEL = P_AAA + "/accounting/commands/level"
P_AUTHZ_CMD_LEVEL = P_AAA + "/authorization/commands/level"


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
    return [(f"AAA is configured with {noun_a} {a} and {noun_b} "
             f"{b} (scenario {i + 1}). Is that allowed?", a < b,
             f"profile {pid} rule ({ri}) requires the {noun_a} to "
             f"be below the {noun_b}; {a} "
             f"{'is below' if a < b else 'is not below'} {b}")
            for i, (a, b) in enumerate(pairs)]


MAXSESS = "The aaa max-sessions"
MINLEN = "The aaa common-criteria min-length"
DEADTIME = "The aaa radius deadtime"
SESSID = "The aaa session-id"
JITTER = "The aaa accounting jitter maximum"
ATTEMPTS = "The aaa authentication attempts login"
DISPLAY = "The aaa login display"
TRACK = "The aaa login success-track-conf-time"
ROUTE = "The aaa route download update-period"
DYNAUTH = "The aaa radius dynamic-author port"
MAXFAIL = "The aaa local max-fail"
TAC_PICK = "The aaa tacacsplus pick-method"
MEMDIS = "The aaa memory accounting disable"
MEMREJ = "The aaa memory authentication reject"
CHARCH = "The aaa common-criteria char-changes"
MACDELIM = "The aaa radius mac-delimiter"
LIFEDAY = "The aaa common-criteria lifetime day"
TAC_TO = "The aaa tacacsplus timeout"
LIFEHOURS = "The aaa common-criteria lifetime hours"
NUMCNT = "The aaa common-criteria numeric-count"
DSCPACCT = "The aaa radius dscp acct"
ACCTCMD = "The aaa accounting commands level"
SPECIAL = "The aaa common-criteria special-case"
LIFEMIN = "The aaa common-criteria lifetime minutes"
AUTHZCMD = "The aaa authorization commands level"
LIFEYEAR = "The aaa common-criteria lifetime year"
LIFEMONTH = "The aaa common-criteria lifetime month"
SESSID_S = "the aaa session-id"
DISPLAY_S = "the aaa login display"
TAC_PICK_S = "the aaa tacacsplus pick-method"
MACDELIM_S = "the aaa radius mac-delimiter"
SESSID_UNIQUE = ["unique", "common", "unique", "unique", "common",
                 "unique", "common", "unique", "unique", "common",
                 "unique", "unique", "common", "unique", "unique"]
SESSID_NOT_COMMON = SESSID_UNIQUE
DISPLAY_LF = ["last-failure", "last-success", "last-failure",
              "last-failure", "number-failures", "last-failure",
              "last-success", "last-failure", "last-failure",
              "number-failures", "last-failure", "last-failure",
              "last-success", "last-failure", "last-failure"]
DISPLAY_LS = ["last-success", "last-failure", "last-success",
              "last-success", "number-failures", "last-success",
              "last-failure", "last-success", "last-success",
              "number-failures", "last-success", "last-success",
              "last-failure", "last-success", "last-success"]
PICK_RR = ["round-robin", "next", "round-robin", "round-robin",
           "load-balanced", "round-robin", "next", "round-robin",
           "round-robin", "load-balanced", "round-robin",
           "round-robin", "next", "round-robin", "round-robin"]
PICK_NOT_NEXT = ["round-robin", "next", "load-balanced", "round-robin",
                 "next", "round-robin", "load-balanced", "next",
                 "round-robin", "load-balanced", "next", "round-robin",
                 "load-balanced", "next", "round-robin"]
MAC_HYPHEN = ["hyphen", "colon", "hyphen", "hyphen", "none",
              "hyphen", "single-hyphen", "hyphen", "hyphen", "colon",
              "hyphen", "hyphen", "none", "hyphen", "hyphen"]


def _rs_profiles33():
    P = []

    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})

    prof("P71", "aaa core design standard", [
        _rule("aaa max-sessions must not exceed 20000",
              P_MAXSESS,
              _capq("P71", 1, MAXSESS,
                    [1024, 2000, 5000, 10000, 19999, 20000, 20001,
                     30000, 64000, 20000, 15000, 20000, 25000, 1100,
                     20001], 20000)),
        _rule("aaa common-criteria min-length must be at least 8",
              P_CC_MINLEN,
              _floorq("P71", 2, MINLEN,
                      [1, 2, 4, 7, 8, 9, 16, 32, 127, 8, 12, 7, 8,
                       64, 5], 8)),
        _rule("aaa radius deadtime must not exceed 60", P_DEADTIME,
              _capq("P71", 3, DEADTIME,
                    [0, 5, 10, 30, 59, 60, 61, 120, 1440, 60, 45,
                     60, 90, 1, 61], 60)),
        _rule("aaa session-id must be unique", P_SESSID,
              _enum_eqq("P71", 4, SESSID, SESSID_S, SESSID_UNIQUE,
                        "unique")),
    ])
    prof("P72", "aaa accounting discipline", [
        _rule("aaa accounting jitter maximum must not exceed 1000",
              P_JITTER,
              _capq("P72", 1, JITTER,
                    [0, 100, 250, 500, 999, 1000, 1001, 5000,
                     2147483, 1000, 750, 1000, 2000, 10, 1001],
                    1000)),
        _rule("aaa authentication attempts login must not exceed "
              "5", P_ATTEMPTS,
              _capq("P72", 2, ATTEMPTS,
                    [1, 2, 3, 4, 5, 6, 10, 25, 5, 5, 6, 3, 5, 7, 6],
                    5)),
        _rule("aaa login display must be last-failure", P_DISPLAY,
              _enum_eqq("P72", 3, DISPLAY, DISPLAY_S, DISPLAY_LF,
                        "last-failure")),
        _rule("aaa login success-track-conf-time must be at least "
              "12", P_TRACK,
              _floorq("P72", 4, TRACK,
                      [0, 2, 6, 11, 12, 13, 18, 24, 12, 12, 11, 12,
                       20, 5, 11], 12)),
    ])
    prof("P73", "aaa threshold policy", [
        _rule("aaa route download update-period must be at least "
              "60", P_ROUTE,
              _floorq("P73", 1, ROUTE,
                      [1, 10, 30, 59, 60, 61, 120, 720, 1440, 60,
                       300, 59, 60, 1000, 45], 60)),
        _rule("aaa radius dynamic-author port must be at least "
              "1024", P_DYNAUTH,
              _floorq("P73", 2, DYNAUTH,
                      [0, 100, 500, 1023, 1024, 1025, 3799, 10000,
                       65535, 1024, 2048, 1023, 1024, 8080, 999],
                      1024)),
        _rule("aaa local max-fail must not exceed 5", P_MAXFAIL,
              _capq("P73", 3, MAXFAIL,
                    [1, 2, 3, 4, 5, 6, 10, 100, 65535, 5, 5, 6, 4,
                     5, 7], 5)),
        _rule("aaa tacacsplus pick-method must be round-robin",
              P_TAC_PICK,
              _enum_eqq("P73", 4, TAC_PICK, TAC_PICK_S, PICK_RR,
                        "round-robin")),
    ])
    prof("P74", "aaa conservative edge", [
        _rule("aaa memory accounting disable must not exceed 10",
              P_MEMDIS,
              _capq("P74", 1, MEMDIS,
                    [1, 2, 5, 9, 10, 11, 12, 15, 10, 10, 11, 7, 10,
                     13, 11], 10)),
        _rule("aaa memory authentication reject must be at least "
              "5", P_MEMREJ,
              _floorq("P74", 2, MEMREJ,
                      [2, 3, 4, 5, 6, 8, 10, 15, 5, 5, 4, 5, 12, 4,
                       5], 5)),
        _rule("aaa common-criteria char-changes must be at least "
              "3", P_CC_CHARCH,
              _floorq("P74", 3, CHARCH,
                      [1, 2, 3, 4, 5, 8, 16, 127, 3, 3, 2, 3, 10, 2,
                       3], 3)),
        _rule("aaa radius mac-delimiter must be hyphen", P_MACDELIM,
              _enum_eqq("P74", 4, MACDELIM, MACDELIM_S, MAC_HYPHEN,
                        "hyphen")),
    ])
    prof("P75", "aaa relation standard", [
        _rule("the aaa common-criteria lower-case must be below "
              "the aaa common-criteria upper-case",
              [P_CC_LOWER, P_CC_UPPER],
              _pairq("P75", 1, "aaa common-criteria lower-case",
                     "aaa common-criteria upper-case",
                     [(1, 5), (5, 5), (5, 1), (0, 127), (3, 3),
                      (3, 4), (4, 3), (127, 127), (2, 8), (8, 2),
                      (6, 7), (7, 6), (0, 10), (10, 0), (0, 1)])),
        _rule("aaa common-criteria lifetime day must not exceed "
              "20", P_CC_DAY,
              _capq("P75", 2, LIFEDAY,
                    [0, 2, 5, 10, 19, 20, 21, 25, 30, 20, 15, 20,
                     22, 1, 21], 20)),
        _rule("aaa tacacsplus timeout must be at least 10",
              P_TAC_TO,
              _floorq("P75", 3, TAC_TO,
                      [1, 2, 5, 9, 10, 11, 30, 100, 1000, 10, 60,
                       9, 10, 500, 7], 10)),
        _rule("aaa session-id must not be common", P_SESSID,
              _enum_notq("P75", 4, SESSID, SESSID_S, SESSID_NOT_COMMON,
                         "common")),
    ])
    prof("P76", "aaa strict core", [
        _rule("aaa common-criteria lifetime hours must be a "
              "multiple of 4", P_CC_HOURS,
              _multq("P76", 1, LIFEHOURS,
                     [0, 4, 8, 12, 20, 1, 2, 3, 5, 6, 4, 16, 0, 7,
                      23], 4)),
        _rule("aaa common-criteria numeric-count must be at least "
              "2", P_CC_NUM,
              _floorq("P76", 2, NUMCNT,
                      [0, 1, 2, 3, 5, 8, 16, 127, 2, 2, 1, 2, 10, 1,
                       2], 2)),
        _rule("aaa radius dscp acct must not exceed 46", P_DSCP_ACCT,
              _capq("P76", 3, DSCPACCT,
                    [1, 8, 16, 32, 45, 46, 47, 56, 63, 46, 40, 46,
                     48, 10, 47], 46)),
        _rule("aaa accounting commands level must be exactly 15",
              P_ACCT_CMD_LEVEL,
              _exactq("P76", 4, ACCTCMD,
                      [15, 14, 0, 1, 15, 7, 15, 10, 15, 3, 15, 12,
                       15, 5, 15], 15)),
    ])
    return P


def _rs_profiles_holdout():
    P = []

    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})

    prof("P77", "aaa reserved standard", [
        _rule("aaa common-criteria special-case must be at least "
              "2", P_CC_SPECIAL,
              _floorq("P77", 1, SPECIAL,
                      [0, 1, 2, 3, 5, 8, 16, 127, 2, 2, 1, 2, 10, 1,
                       2], 2)),
        _rule("aaa common-criteria lifetime minutes must not "
              "exceed 30", P_CC_MINUTES,
              _capq("P77", 2, LIFEMIN,
                    [0, 5, 10, 20, 29, 30, 31, 45, 59, 30, 15, 30,
                     40, 1, 31], 30)),
        _rule("aaa authorization commands level must be a "
              "multiple of 5", P_AUTHZ_CMD_LEVEL,
              _multq("P77", 3, AUTHZCMD,
                     [0, 5, 10, 15, 1, 2, 3, 4, 6, 0, 5, 7, 15, 9,
                      10], 5)),
        _rule("aaa login display must be last-success", P_DISPLAY,
              _enum_eqq("P77", 4, DISPLAY, DISPLAY_S, DISPLAY_LS,
                        "last-success")),
    ])
    prof("P78", "aaa holdout relation standard", [
        _rule("aaa common-criteria lifetime year must be exactly "
              "2", P_CC_YEAR,
              _exactq("P78", 1, LIFEYEAR,
                      [2, 1, 3, 0, 2, 5, 2, 10, 2, 4, 2, 7, 2, 99,
                       2], 2)),
        _rule("the aaa radius deadtime must be below the aaa "
              "tacacsplus timeout",
              [P_DEADTIME, P_TAC_TO],
              _pairq("P78", 2, "aaa radius deadtime",
                     "aaa tacacsplus timeout",
                     [(10, 50), (50, 50), (50, 10), (0, 1000),
                      (25, 25), (30, 31), (31, 30), (900, 900),
                      (20, 80), (80, 20), (49, 50), (50, 49),
                      (5, 950), (950, 5), (0, 1)])),
        _rule("aaa common-criteria lifetime month must be a "
              "multiple of 3", P_CC_MONTH,
              _multq("P78", 3, LIFEMONTH,
                     [0, 3, 6, 9, 1, 2, 4, 5, 7, 0, 3, 8, 11, 10,
                      6], 3)),
        _rule("aaa tacacsplus pick-method must not be next",
              P_TAC_PICK,
              _enum_notq("P78", 4, TAC_PICK, TAC_PICK_S, PICK_NOT_NEXT,
                         "next")),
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
    if not batch_guard("rs_aaa", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = _rs_records(_rs_profiles33(), "V33-RS", "rs33",
                          "template_instance_v33", facts, revs)
    records, n_dedup = dedupe(records, all_prompts(
        exclude=PARTS / "rs_aaa.jsonl"))
    assert_train_clean(records, "rs_aaa")
    assign_splits(records, quota=24)
    write_part("rs_aaa", records)
    return report("rs_aaa", {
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
    out = _rs_records(_rs_profiles_holdout(), "V33-HRS", "hrs33",
                      "template_instance_v33_holdout", facts, revs)
    for r in out:
        r["split"] = "held_out_v33"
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
PART_NAMES = ("rs_aaa",)


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v33 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v33]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v33 parts")
    train_add = sorted((r for r in all_v33 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v33 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v33_additions.jsonl", train_add),
                        ("dev_v33_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/tmp/v33cov/{out_name}")
        cov_out.parent.mkdir(parents=True, exist_ok=True)
        cmd = [sys.executable, str(HERE / "v3_coverage.py"),
               "--cache", str(V4.COV_CACHE),
               "--files"] + [str(f) for f in files] + \
              ["--out", str(cov_out)]
        subprocess.run(cmd, check=True, capture_output=True,
                       text=True)
        return json.loads(cov_out.read_text())

    base_files = [CORPUS / "train_v3_combined.jsonl"]
    for n in range(4, 33):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before33.json")
    after = coverage(base_files + [CORPUS / "train_v33_additions.jsonl",
                                   CORPUS / "dev_v33_additions.jsonl"],
                     "after33.json")
    addendum = {
        "corpus":  "v33 additions (tranche 31, DEPTH, RS, AAA "
                   "profiles P71-P76 only; train/dev only; "
                   "benchmark v1, corpora v1-v32 and holdouts "
                   "v3-v32 frozen, untouched; no new combined file "
                  "— the v3 combined train remains the checkpoint)",
        "generator": "gen_corpus_v33.py",
        "plan": "yang-learn/CORPUS_V33_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V33_LOG.md",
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
        "held_out_v33": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v33.jsonl",
            "overlap":  "zero prompts shared with any v1-v33 "
                        "train/dev file, holdout-v3..v32 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v33_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68248,
            "before_v33_raw": before["covered_strict_count"],
            "before_v33_normalized":
                before["covered_strict_normalized"],
            "with_v33_additions_raw": after["covered_strict_count"],
            "with_v33_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note":  "not computed in this build (same as v4-v32): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "RS verdicts via in-generator declarative "
                      "predicates over pyang facts (v3-v5, v23, "
                      "v25, v27, v29, v31 method); every batch "
                      "independently verified by fresh checker code "
                       "(verify_v33_rs.py, verify_v33_holdout.py) "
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
    (CORPUS / "manifest_v33_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v33": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "rs_aaa": gen_rs}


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
