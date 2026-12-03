#!/usr/bin/env python3
"""Corpus v36 generator — DEPTH tranche 34 (RS, AAA second-subtree profiles).

Plan: yang-learn/CORPUS_V36_PLAN.md. Corpus v1–v35 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v36/*.jsonl,
corpus/holdout_v36.jsonl, corpus/train_v36_additions.jsonl,
corpus/dev_v36_additions.jsonl, corpus/manifest_v36_addendum.json.

RS method is v23/v25/v27/v29/v31/v33's, unchanged: hand-authored
deployment profiles (P79–P84 train, P85/P86 holdout) embedded in
the prompt; each rule is a declarative predicate over AAA
second-subtree leaves whose base facts come ONLY from pyang
(wide load, via gen_corpus_v4.wide_facts). Profile verdicts are computed by the
in-generator predicates and re-evaluated independently by
verify_v36_rs.py / verify_v36_holdout.py (fresh code that parses
the rule text and tested value(s) back out of each prompt).
Holdout-v36 (P85/P86) is generated BEFORE the train part and its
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
PARTS = CORPUS / "parts_v36"
HOLDOUT_FILE = CORPUS / "holdout_v36.jsonl"

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v36_" not in p.name and p.name != "holdout_v36.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v36":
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
    """Holdout profiles P85/P86 never appear in train/dev."""
    for r in records:
        blob = r["prompt"] + r["completion"]
        for pid in ("P85", "P86"):
            if f"profile {pid}" in blob:
                raise SystemExit(
                    f"{where}: record {r['id']} uses holdout "
                    f"profile {pid}")


# ------------------------------------------------------------ aaa paths
# Second-subtree paths, exactly as in gen_corpus_v35.py (plan §1).
P_AAA = "/native/aaa"
P_GRP = P_AAA + "/group/server"
P_RADIUS = P_GRP + "/radius"
P_DSCP_AUTH = P_RADIUS + "/dscp/auth"
P_RCACHE_EXP = P_RADIUS + "/cache/expiry-time/expiry"
P_SP_R = P_RADIUS + "/server-private"
P_SP_ACCT = P_SP_R + "/acct-port"
P_SP_AUTH = P_SP_R + "/auth-port"
P_SP_RETRANS = P_SP_R + "/retransmit"
P_SP_TIMEOUT = P_SP_R + "/timeout"
P_TAC = P_GRP + "/tacacsplus"
P_TCACHE_EXP = P_TAC + "/cache/expiry"
P_SP_T = P_TAC + "/server-private"
P_SPT_PORT = P_SP_T + "/port"
P_SPT_TIMEOUT = P_SP_T + "/timeout"
P_SRV = P_AAA + "/server/radius"
P_TLS_PORT = P_SRV + "/dynamic-author/tls/port"
P_PROXY = P_SRV + "/proxy"
P_PT_ACCTSTOP = P_PROXY + "/timer/disconnect/acct-stop"
P_PT_REAUTH = P_PROXY + "/timer/disconnect/reauth-fail"
P_PT_IPADDR = P_PROXY + "/timer/ip-address"
P_PT_RECONN = P_PROXY + "/timer/reconnect"
P_PT_REQUEST = P_PROXY + "/timer/request"
P_PT_ROAMING = P_PROXY + "/timer/roaming"
P_SI_ATTR = P_PROXY + "/session-identifier/attribute"
P_SI_VSA_TYPE = P_PROXY + "/session-identifier/vsa/type"
P_SI_VSA_VENDOR = P_PROXY + "/session-identifier/vsa/vendor"
P_ATTR_LIST = P_AAA + "/attribute/list"
P_ATTR_TAG = P_ATTR_LIST + "/attribute/type/tag"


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


ACCTSTOP = "The aaa radius proxy timer acct-stop"
SIATTR = "The aaa radius proxy session-identifier attribute"
TLSPORT = "The aaa radius dynamic-author tls port"
RCACHE = "The aaa radius cache expiry"
ACCTPORT = "The aaa radius server-private acct-port"
SPTIMEOUT = "The aaa radius server-private timeout"
RETRANS = "The aaa radius server-private retransmit"
TAG = "The aaa attribute type tag"
TCACHE = "The aaa tacacsplus cache expiry"
TACPORT = "The aaa tacacsplus server-private port"
TACTIMEOUT = "The aaa tacacsplus server-private timeout"
DSCPAUTH = "The aaa radius dscp auth"
REAUTH = "The aaa radius proxy timer reauth-fail"
IPADDR = "The aaa radius proxy timer ip-address"
RECONN = "The aaa radius proxy timer reconnect"
VSATYPE = "The aaa radius proxy session-identifier vsa type"
ROAMING = "The aaa radius proxy timer roaming"
AUTHPORT = "The aaa radius server-private auth-port"
REQUEST = "The aaa radius proxy timer request"
VSAVENDOR = "The aaa radius proxy session-identifier vsa vendor"


def _rs_profiles36():
    P = []

    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})

    prof("P79", "aaa radius proxy standard", [
        _rule("aaa radius proxy timer acct-stop must not exceed "
              "3600", P_PT_ACCTSTOP,
              _capq("P79", 1, ACCTSTOP,
                    [0, 100, 500, 1000, 3599, 3600, 3601, 7200,
                     43200, 3600, 1800, 3600, 5000, 60, 3601], 3600)),
        _rule("aaa radius proxy session-identifier attribute must "
              "be at least 16", P_SI_ATTR,
              _floorq("P79", 2, SIATTR,
                      [1, 2, 5, 15, 16, 17, 32, 64, 255, 16, 20, 15,
                       16, 100, 10], 16)),
        _rule("aaa radius dynamic-author tls port must be exactly "
              "2083", P_TLS_PORT,
              _exactq("P79", 3, TLSPORT,
                      [2083, 0, 443, 2083, 3799, 2083, 1024, 65535,
                       2083, 2084, 2083, 2082, 2083, 5000, 2083],
                      2083)),
        _rule("aaa radius cache expiry must not exceed 86400",
              P_RCACHE_EXP,
              _capq("P79", 4, RCACHE,
                    [0, 3600, 7200, 43200, 86399, 86400, 86401,
                     604800, 2147483647, 86400, 36000, 86400, 100000,
                     60, 86401], 86400)),
    ])
    prof("P80", "aaa server-private discipline", [
        _rule("aaa radius server-private acct-port must not exceed "
              "2000", P_SP_ACCT,
              _capq("P80", 1, ACCTPORT,
                    [0, 100, 500, 1813, 1999, 2000, 2001, 5000,
                     65534, 2000, 1812, 2000, 3000, 49, 2001], 2000)),
        _rule("aaa radius server-private timeout must be at least "
              "5", P_SP_TIMEOUT,
              _floorq("P80", 2, SPTIMEOUT,
                      [1, 2, 3, 4, 5, 6, 10, 30, 1000, 5, 5, 4, 5,
                       100, 3], 5)),
        _rule("aaa radius server-private retransmit must be a "
              "multiple of 5", P_SP_RETRANS,
              _multq("P80", 3, RETRANS,
                     [0, 5, 10, 15, 100, 1, 2, 3, 4, 6, 0, 20, 7,
                      50, 9], 5)),
        _rule("aaa attribute type tag must not exceed 20",
              P_ATTR_TAG,
              _capq("P80", 4, TAG,
                    [1, 2, 5, 10, 19, 20, 21, 25, 31, 20, 15, 20,
                     22, 3, 21], 20)),
    ])
    prof("P81", "aaa tacacsplus second-subtree standard", [
        _rule("aaa tacacsplus cache expiry must be at least 3600",
              P_TCACHE_EXP,
              _floorq("P81", 1, TCACHE,
                      [0, 100, 500, 3599, 3600, 3601, 7200, 86400,
                       2147483647, 3600, 3600, 3599, 3600, 10000,
                       1000], 3600)),
        _rule("aaa tacacsplus server-private port must be exactly "
              "49", P_SPT_PORT,
              _exactq("P81", 2, TACPORT,
                      [49, 1, 49, 49, 1024, 49, 22, 65535, 49, 50,
                       49, 48, 49, 8080, 49], 49)),
        _rule("aaa tacacsplus server-private timeout must not "
              "exceed 30", P_SPT_TIMEOUT,
              _capq("P81", 3, TACTIMEOUT,
                    [1, 2, 5, 10, 29, 30, 31, 60, 1000, 30, 15, 30,
                     45, 3, 31], 30)),
        _rule("aaa radius dscp auth must not exceed 46",
              P_DSCP_AUTH,
              _capq("P81", 4, DSCPAUTH,
                    [1, 8, 16, 32, 45, 46, 47, 56, 63, 46, 40, 46,
                     48, 10, 47], 46)),
    ])
    prof("P82", "aaa proxy timer conservative", [
        _rule("aaa radius proxy timer reauth-fail must not exceed "
              "7200", P_PT_REAUTH,
              _capq("P82", 1, REAUTH,
                    [0, 100, 1000, 3600, 7199, 7200, 7201, 14400,
                     43200, 7200, 5000, 7200, 8000, 60, 7201], 7200)),
        _rule("aaa radius proxy timer ip-address must be at least "
              "300", P_PT_IPADDR,
              _floorq("P82", 2, IPADDR,
                      [0, 10, 60, 299, 300, 301, 600, 3600, 43200,
                       300, 300, 299, 300, 1000, 100], 300)),
        _rule("aaa radius proxy timer reconnect must be a "
              "multiple of 60", P_PT_RECONN,
              _multq("P82", 3, RECONN,
                     [0, 60, 120, 180, 3600, 1, 30, 59, 61, 90, 0,
                      600, 45, 43200, 100], 60)),
        _rule("aaa radius proxy session-identifier vsa type must "
              "be exactly 26", P_SI_VSA_TYPE,
              _exactq("P82", 4, VSATYPE,
                      [26, 1, 26, 26, 25, 26, 27, 255, 26, 2, 26,
                       100, 26, 26, 9], 26)),
    ])
    prof("P83", "aaa second-subtree relation standard", [
        _rule("the aaa radius server-private timeout must be "
              "below the aaa tacacsplus server-private timeout",
              [P_SP_TIMEOUT, P_SPT_TIMEOUT],
              _pairq("P83", 1, "aaa radius server-private timeout",
                     "aaa tacacsplus server-private timeout",
                     [(1, 5), (5, 5), (5, 1), (1, 1000), (10, 10),
                      (10, 11), (11, 10), (999, 999), (20, 80),
                      (80, 20), (49, 50), (50, 49), (5, 950),
                      (950, 5), (1, 2)])),
        _rule("aaa radius proxy timer roaming must not exceed "
              "1800", P_PT_ROAMING,
              _capq("P83", 2, ROAMING,
                    [0, 60, 300, 900, 1799, 1800, 1801, 3600, 43200,
                     1800, 1200, 1800, 2000, 30, 1801], 1800)),
        _rule("aaa radius server-private auth-port must not "
              "exceed 1812", P_SP_AUTH,
              _capq("P83", 3, AUTHPORT,
                    [0, 100, 500, 1811, 1812, 1813, 2000, 10000,
                     65534, 1812, 1024, 1812, 3000, 49, 1813],
                    1812)),
        _rule("aaa radius proxy timer request must be at least "
              "120", P_PT_REQUEST,
              _floorq("P83", 4, REQUEST,
                      [0, 10, 30, 119, 120, 121, 300, 3600, 43200,
                       120, 120, 119, 120, 600, 60], 120)),
    ])
    prof("P84", "aaa strict second subtree", [
        _rule("aaa radius proxy session-identifier vsa vendor "
              "must not exceed 1000", P_SI_VSA_VENDOR,
              _capq("P84", 1, VSAVENDOR,
                    [1, 9, 26, 100, 999, 1000, 1001, 5000, 65535,
                     1000, 500, 1000, 2000, 10, 1001], 1000)),
        _rule("aaa attribute type tag must be a multiple of 5",
              P_ATTR_TAG,
              _multq("P84", 2, TAG,
                     [5, 10, 15, 20, 30, 1, 2, 3, 4, 6, 5, 25, 7,
                      31, 9], 5)),
        _rule("aaa radius dscp auth must be at least 8",
              P_DSCP_AUTH,
              _floorq("P84", 3, DSCPAUTH,
                      [1, 2, 4, 7, 8, 9, 16, 32, 63, 8, 12, 7, 8,
                       46, 5], 8)),
        _rule("aaa radius proxy timer reconnect must not exceed "
              "14400", P_PT_RECONN,
              _capq("P84", 4, RECONN,
                    [0, 60, 600, 3600, 14399, 14400, 14401, 20000,
                     43200, 14400, 7200, 14400, 15000, 100, 14401],
                    14400)),
    ])
    return P


def _rs_profiles_holdout():
    P = []

    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})

    prof("P85", "aaa second-subtree reserved standard", [
        _rule("aaa radius proxy timer acct-stop must be at least "
              "600", P_PT_ACCTSTOP,
              _floorq("P85", 1, ACCTSTOP,
                      [0, 60, 300, 599, 600, 601, 1200, 3600, 43200,
                       600, 600, 599, 600, 1800, 100], 600)),
        _rule("aaa radius server-private acct-port must be "
              "exactly 1813", P_SP_ACCT,
              _exactq("P85", 2, ACCTPORT,
                      [1813, 0, 1813, 1813, 1812, 1813, 1814, 65534,
                       1813, 49, 1813, 2000, 1813, 1813, 1024],
                      1813)),
        _rule("aaa tacacsplus cache expiry must not exceed "
              "604800", P_TCACHE_EXP,
              _capq("P85", 3, TCACHE,
                    [0, 3600, 86400, 604799, 604800, 604801, 1000000,
                     2147483647, 604800, 100000, 604800, 700000, 60,
                     604801, 43200], 604800)),
        _rule("aaa radius proxy session-identifier vsa type must "
              "not exceed 100", P_SI_VSA_TYPE,
              _capq("P85", 4, VSATYPE,
                    [1, 9, 26, 50, 99, 100, 101, 200, 255, 100, 75,
                     100, 150, 2, 101], 100)),
    ])
    prof("P86", "aaa holdout timer relation standard", [
        _rule("the aaa radius proxy timer acct-stop must be below "
              "the aaa radius proxy timer roaming",
              [P_PT_ACCTSTOP, P_PT_ROAMING],
              _pairq("P86", 1, "aaa radius proxy timer acct-stop",
                     "aaa radius proxy timer roaming",
                     [(100, 500), (500, 500), (500, 100), (0, 43200),
                      (300, 300), (300, 301), (301, 300),
                      (40000, 40000), (200, 800), (800, 200),
                      (599, 600), (600, 599), (10, 40000),
                      (40000, 10), (0, 1)])),
        _rule("aaa radius server-private timeout must be a "
              "multiple of 10", P_SP_TIMEOUT,
              _multq("P86", 2, SPTIMEOUT,
                     [10, 20, 30, 100, 1000, 1, 2, 5, 9, 11, 10, 50,
                      7, 500, 15], 10)),
        _rule("aaa attribute type tag must be exactly 5",
              P_ATTR_TAG,
              _exactq("P86", 3, TAG,
                      [5, 1, 5, 5, 4, 5, 6, 31, 5, 2, 5, 10, 5, 5,
                       20], 5)),
        _rule("aaa radius dynamic-author tls port must not exceed "
              "10000", P_TLS_PORT,
              _capq("P86", 4, TLSPORT,
                    [0, 443, 2083, 5000, 9999, 10000, 10001, 20000,
                     65535, 10000, 8080, 10000, 15000, 1024, 10001],
                    10000)),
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
    if not batch_guard("rs_aaa2", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = _rs_records(_rs_profiles36(), "V36-RS", "rs36",
                          "template_instance_v36", facts, revs)
    records, n_dedup = dedupe(records, all_prompts(
        exclude=PARTS / "rs_aaa2.jsonl"))
    assert_train_clean(records, "rs_aaa2")
    assign_splits(records, quota=24)
    write_part("rs_aaa2", records)
    return report("rs_aaa2", {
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
    out = _rs_records(_rs_profiles_holdout(), "V36-HRS", "hrs36",
                      "template_instance_v36_holdout", facts, revs)
    for r in out:
        r["split"] = "held_out_v36"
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
PART_NAMES = ("rs_aaa2",)


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v36 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v36]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v36 parts")
    train_add = sorted((r for r in all_v36 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v36 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v36_additions.jsonl", train_add),
                        ("dev_v36_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/tmp/v36cov/{out_name}")
        cov_out.parent.mkdir(parents=True, exist_ok=True)
        cmd = [sys.executable, str(HERE / "v3_coverage.py"),
               "--cache", str(V4.COV_CACHE),
               "--files"] + [str(f) for f in files] + \
              ["--out", str(cov_out)]
        subprocess.run(cmd, check=True, capture_output=True,
                       text=True)
        return json.loads(cov_out.read_text())

    base_files = [CORPUS / "train_v3_combined.jsonl"]
    for n in range(4, 36):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before36.json")
    after = coverage(base_files + [CORPUS / "train_v36_additions.jsonl",
                                   CORPUS / "dev_v36_additions.jsonl"],
                     "after36.json")
    addendum = {
        "corpus":  "v36 additions (tranche 34, DEPTH, RS, AAA "
                   "second-subtree profiles P79-P84 only; train/dev only; "
                   "benchmark v1, corpora v1-v35 and holdouts "
                    "v3-v35 frozen, untouched; no new combined file "
                  "— the v3 combined train remains the checkpoint)",
        "generator": "gen_corpus_v36.py",
        "plan": "yang-learn/CORPUS_V36_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V36_LOG.md",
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
        "held_out_v36": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v36.jsonl",
            "overlap":  "zero prompts shared with any v1-v36 "
                        "train/dev file, holdout-v3..v35 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v36_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68248,
            "before_v36_raw": before["covered_strict_count"],
            "before_v36_normalized":
                before["covered_strict_normalized"],
            "with_v36_additions_raw": after["covered_strict_count"],
            "with_v36_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note":  "not computed in this build (same as v4-v35): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "RS verdicts via in-generator declarative "
                      "predicates over pyang facts (v3-v5, v23, "
                      "v25, v27, v29, v31, v33 method); every batch "
                      "independently verified by fresh checker code "
                       "(verify_v36_rs.py, verify_v36_holdout.py) "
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
    (CORPUS / "manifest_v36_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v36": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "rs_aaa2": gen_rs}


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
