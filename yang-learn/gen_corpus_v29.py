#!/usr/bin/env python3
"""Corpus v29 generator — DEPTH tranche 27 (RS, crypto profiles).

Plan: yang-learn/CORPUS_V29_PLAN.md. Corpus v1–v28 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v29/*.jsonl,
corpus/holdout_v29.jsonl, corpus/train_v29_additions.jsonl,
corpus/dev_v29_additions.jsonl, corpus/manifest_v29_addendum.json.

RS method is v23/v25/v27's, unchanged: hand-authored deployment
profiles (P55–P60 train, P61/P62 holdout) embedded in the prompt;
each rule is a declarative predicate over crypto leaves whose
base facts come ONLY from pyang (wide load, via
gen_corpus_v4.wide_facts). Profile verdicts are computed by the
in-generator predicates and re-evaluated independently by
verify_v29_rs.py / verify_v29_holdout.py (fresh code that parses
the rule text and tested value(s) back out of each prompt).
Holdout-v29 (P61/P62) is generated BEFORE the train part and its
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
PARTS = CORPUS / "parts_v29"
HOLDOUT_FILE = CORPUS / "holdout_v29.jsonl"

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v29_" not in p.name and p.name != "holdout_v29.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v29":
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
    """Holdout profiles P61/P62 never appear in train/dev."""
    for r in records:
        blob = r["prompt"] + r["completion"]
        for pid in ("P61", "P62"):
            if f"profile {pid}" in blob:
                raise SystemExit(
                    f"{where}: record {r['id']} uses holdout "
                    f"profile {pid}")


# ------------------------------------------------------------ crypto paths
P_IKE_SA = "/native/crypto/call/admission/limit/ike/sa"
P_IPSEC_SA = "/native/crypto/call/admission/limit/ipsec/sa"
P_IKE_INNEG = "/native/crypto/call/admission/limit/ike/in-negotiation-sa"
P_HOLDTIME = "/native/crypto/ikev2/cluster-options/holdtime"
P_CLPORT = "/native/crypto/ikev2/cluster-options/port"
P_M_OL = "/native/crypto/ikev2/cluster-options/master/overload-limit"
P_M_WC = "/native/crypto/ikev2/cluster-options/master/weight/crypto-load"
P_M_WS = "/native/crypto/ikev2/cluster-options/master/weight/system-load"
P_S_HELLO = "/native/crypto/ikev2/cluster-options/secondary/hello"
P_S_UPDATE = "/native/crypto/ikev2/cluster-options/secondary/update"
P_S_PRIO = "/native/crypto/ikev2/cluster-options/secondary/priority"
P_S_MAXSESS = "/native/crypto/ikev2/cluster-options/secondary/max-session"
P_SL_HELLO = "/native/crypto/ikev2/cluster-options/slave/hello"
P_SL_PRIO = "/native/crypto/ikev2/cluster-options/slave/priority"
P_COOKIE = "/native/crypto/ikev2/cookie-challenge"
P_DPD = "/native/crypto/ikev2/dpd-container/dpd"
P_DPDQ = "/native/crypto/ikev2/dpd-container/dpd-query"
P_RETRY = "/native/crypto/ikev2/dpd-container/retry-interval"
P_FRAGMTU = "/native/crypto/ikev2/fragmentation/mtu"
P_NATKEEP = "/native/crypto/ikev2/nat/keepalive"
P_REDIR_GW = "/native/crypto/ikev2/redirect/gateway"
P_REDIR_MAX = "/native/crypto/ikev2/redirect/client/max-redirects"
P_DIAGERR = "/native/crypto/ikev2/diagnose/error"
P_SESS = "/native/crypto/ikev2/authorization/policy/session-lifetime"
P_DHCP_TO = "/native/crypto/ikev2/authorization/policy/dhcp/timeout"
P_V6PREFIX = "/native/crypto/ikev2/authorization/policy/ipv6/prefix"
P_CFGVER = "/native/crypto/ikev2/authorization/policy/configuration/version"
P_FLOWLIMIT = "/native/crypto/ikev2/authorization/policy/ipsec/flow-limit"
P_MOBPORT = ("/native/crypto/ikev2/authorization/policy/"
             "mobileopt-serv/port-number")
P_RDIST = ("/native/crypto/ikev2/authorization/policy/route/accept/"
           "any-option/distance")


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
    return [(f"Crypto is configured with {noun_a} {a} and {noun_b} "
             f"{b} (scenario {i + 1}). Is that allowed?", a < b,
             f"profile {pid} rule ({ri}) requires the {noun_a} to "
             f"be below the {noun_b}; {a} "
             f"{'is below' if a < b else 'is not below'} {b}")
            for i, (a, b) in enumerate(pairs)]


HOLDTIME = "The crypto ikev2 cluster holdtime"
IKESA = "The crypto call ike sa"
IPSECSA = "The crypto call ipsec sa"
IKEINNEG = "The crypto call ike in-negotiation-sa"
CLPORT = "The crypto ikev2 cluster port"
MOL = "The crypto ikev2 cluster master overload-limit"
SHELLO = "The crypto ikev2 cluster secondary hello"
SPRIO = "The crypto ikev2 cluster secondary priority"
SMAXSESS = "The crypto ikev2 cluster secondary max-session"
SLHELLO = "The crypto ikev2 cluster slave hello"
SLPRIO = "The crypto ikev2 cluster slave priority"
COOKIE = "The crypto ikev2 cookie-challenge"
DPD = "The crypto ikev2 dpd"
DPDQ = "The crypto ikev2 dpd-query"
RETRY = "The crypto ikev2 dpd retry-interval"
FRAGMTU = "The crypto ikev2 fragmentation mtu"
NATKEEP = "The crypto ikev2 nat keepalive"
REDIRGW = "The crypto ikev2 redirect gateway"
REDIRMAX = "The crypto ikev2 redirect max-redirects"
DIAGERR = "The crypto ikev2 diagnose error"
SESS = "The crypto ikev2 authorization policy session-lifetime"
DHCPTO = "The crypto ikev2 authorization policy dhcp timeout"
V6PREFIX = "The crypto ikev2 authorization policy ipv6 prefix"
CFGVER = "The crypto ikev2 authorization policy configuration version"
FLOWLIMIT = "The crypto ikev2 authorization policy ipsec flow-limit"
MOBPORT = "The crypto ikev2 authorization policy mobileopt-serv port-number"
RDIST = "The crypto ikev2 authorization policy route distance"
DPDQ_S = "the crypto ikev2 dpd-query"
REDIRGW_S = "the crypto ikev2 redirect gateway"
DPDQ_PERIODIC = ["periodic", "on-demand", "periodic", "periodic",
                 "on-demand", "periodic", "periodic", "on-demand",
                 "periodic", "on-demand", "periodic", "periodic",
                 "on-demand", "periodic", "periodic"]
DPDQ_NOT_ONDEMAND = ["periodic", "on-demand", "periodic", "periodic",
                     "on-demand", "periodic", "periodic", "on-demand",
                     "periodic", "on-demand", "periodic", "periodic",
                     "on-demand", "periodic", "periodic"]
REDIRGW_AUTH = ["auth", "init", "auth", "auth", "init", "auth",
                "init", "auth", "auth", "init", "auth", "auth",
                "init", "auth", "auth"]
REDIRGW_INIT = ["init", "auth", "init", "init", "auth", "init",
                "auth", "init", "init", "auth", "init", "init",
                "auth", "init", "init"]


def _rs_profiles29():
    P = []

    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})

    prof("P55", "crypto core design standard", [
        _rule("crypto ikev2 cluster holdtime must not exceed 60000",
              P_HOLDTIME,
              _capq("P55", 1, HOLDTIME,
                    [100, 1000, 5000, 30000, 59999, 60000, 60001,
                     90000, 120000, 60000, 45000, 60000, 75000, 500,
                     60001], 60000)),
        _rule("crypto call ike sa must not exceed 50000", P_IKE_SA,
              _capq("P55", 2, IKESA,
                    [0, 100, 1000, 10000, 49999, 50000, 50001, 75000,
                     99999, 50000, 25000, 50000, 60000, 42, 50001],
                    50000)),
        _rule("crypto ikev2 dpd must be at least 30", P_DPD,
              _floorq("P55", 3, DPD,
                      [10, 15, 20, 29, 30, 31, 60, 300, 3600, 30, 45,
                       29, 30, 120, 25], 30)),
        _rule("crypto ikev2 dpd-query must be periodic", P_DPDQ,
              _enum_eqq("P55", 4, DPDQ, DPDQ_S, DPDQ_PERIODIC,
                        "periodic")),
    ])
    prof("P56", "crypto admission discipline", [
        _rule("crypto call ipsec sa must be at least 100", P_IPSEC_SA,
              _floorq("P56", 1, IPSECSA,
                      [0, 1, 50, 99, 100, 101, 500, 1000, 99999, 100,
                       200, 99, 100, 5000, 42], 100)),
        _rule("crypto ikev2 cookie-challenge must be a multiple "
              "of 50", P_COOKIE,
              _multq("P56", 2, COOKIE,
                     [0, 50, 100, 500, 1000, 1, 49, 51, 75, 125, 50,
                      200, 1000, 25, 950], 50)),
        _rule("crypto ikev2 fragmentation mtu must not exceed 1400",
              P_FRAGMTU,
              _capq("P56", 3, FRAGMTU,
                    [68, 100, 576, 1000, 1399, 1400, 1401, 1450, 1500,
                     1400, 1200, 1400, 1476, 200, 1401], 1400)),
        _rule("crypto ikev2 nat keepalive must be at least 60",
              P_NATKEEP,
              _floorq("P56", 4, NATKEEP,
                      [5, 10, 30, 59, 60, 61, 120, 600, 3600, 60, 90,
                       59, 60, 300, 45], 60)),
    ])
    prof("P57", "crypto threshold policy", [
        _rule("crypto ikev2 cluster master overload-limit must be "
              "at least 60", P_M_OL,
              _floorq("P57", 1, MOL,
                      [50, 55, 59, 60, 61, 75, 90, 99, 60, 70, 59, 60,
                       80, 52, 60], 60)),
        _rule("crypto ikev2 cluster secondary priority must not "
              "exceed 80", P_S_PRIO,
              _capq("P57", 2, SPRIO,
                    [1, 10, 25, 50, 79, 80, 81, 90, 100, 80, 60, 80,
                     85, 7, 81], 80)),
        _rule("crypto ikev2 authorization policy session-lifetime "
              "must be at least 3600", P_SESS,
              _floorq("P57", 3, SESS,
                      [120, 600, 1800, 3599, 3600, 3601, 7200, 86400,
                       25920000, 3600, 5400, 3599, 3600, 10000, 3000],
                      3600)),
        _rule("crypto ikev2 redirect gateway must be auth",
              P_REDIR_GW,
              _enum_eqq("P57", 4, REDIRGW, REDIRGW_S, REDIRGW_AUTH,
                        "auth")),
    ])
    prof("P58", "crypto conservative edge", [
        _rule("crypto ikev2 cluster secondary hello must be at "
              "least 500", P_S_HELLO,
              _floorq("P58", 1, SHELLO,
                      [100, 200, 400, 499, 500, 501, 1000, 5000,
                       30000, 500, 750, 499, 500, 2000, 300], 500)),
        _rule("crypto ikev2 authorization policy dhcp timeout must "
              "not exceed 20", P_DHCP_TO,
              _capq("P58", 2, DHCPTO,
                    [4, 5, 10, 15, 19, 20, 21, 25, 30, 20, 12, 20, 22,
                     7, 21], 20)),
        _rule("crypto ikev2 authorization policy ipv6 prefix must "
              "not exceed 64", P_V6PREFIX,
              _capq("P58", 3, V6PREFIX,
                    [1, 8, 16, 32, 63, 64, 65, 96, 128, 64, 56, 64,
                     100, 24, 65], 64)),
        _rule("crypto ikev2 cluster port must be at least 1024",
              P_CLPORT,
              _floorq("P58", 4, CLPORT,
                      [1, 80, 443, 1023, 1024, 1025, 4500, 8080,
                       65535, 1024, 2000, 1023, 1024, 5000, 512],
                      1024)),
    ])
    prof("P59", "crypto relation standard", [
        _rule("the crypto ikev2 cluster secondary hello must be "
              "below the crypto ikev2 cluster secondary update",
              [P_S_HELLO, P_S_UPDATE],
              _pairq("P59", 1, "secondary hello", "secondary update",
                     [(1000, 5000), (5000, 5000), (5000, 1000),
                      (100, 60000), (2500, 2500), (3000, 3001),
                      (3001, 3000), (30000, 30000), (2000, 8000),
                      (8000, 2000), (4999, 5000), (5000, 4999),
                      (500, 9500), (9500, 500), (100, 200)])),
        _rule("crypto ikev2 cluster slave priority must not exceed "
              "50", P_SL_PRIO,
              _capq("P59", 2, SLPRIO,
                    [1, 5, 10, 25, 49, 50, 51, 75, 100, 50, 30, 50,
                     60, 3, 51], 50)),
        _rule("crypto ikev2 dpd-query must not be on-demand", P_DPDQ,
              _enum_notq("P59", 3, DPDQ, DPDQ_S, DPDQ_NOT_ONDEMAND,
                         "on-demand")),
        _rule("crypto ikev2 authorization policy ipsec flow-limit "
              "must be exactly 10000", P_FLOWLIMIT,
              _exactq("P59", 4, FLOWLIMIT,
                      [10000, 9999, 10001, 0, 10000, 20000, 10000,
                       50000, 10000, 5000, 10000, 9000, 10000, 12345,
                       10010], 10000)),
    ])
    prof("P60", "crypto strict core", [
        _rule("crypto ikev2 dpd retry-interval must be a multiple "
              "of 5", P_RETRY,
              _multq("P60", 1, RETRY,
                     [5, 10, 30, 60, 2, 3, 7, 12, 15, 5, 20, 60, 5,
                      11, 55], 5)),
        _rule("crypto ikev2 redirect max-redirects must not exceed "
              "100", P_REDIR_MAX,
              _capq("P60", 2, REDIRMAX,
                    [1, 5, 10, 50, 99, 100, 101, 200, 255, 100, 75,
                     100, 150, 3, 101], 100)),
        _rule("crypto ikev2 diagnose error must be at least 10",
              P_DIAGERR,
              _floorq("P60", 3, DIAGERR,
                      [1, 2, 5, 9, 10, 11, 50, 100, 1000, 10, 25, 9,
                       10, 500, 7], 10)),
        _rule("crypto ikev2 authorization policy configuration "
              "version must not exceed 100", P_CFGVER,
              _capq("P60", 4, CFGVER,
                    [1, 5, 10, 50, 99, 100, 101, 500, 32767, 100, 75,
                     100, 200, 3, 101], 100)),
    ])
    return P


def _rs_profiles_holdout():
    P = []

    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})

    prof("P61", "crypto reserved standard", [
        _rule("crypto call ike in-negotiation-sa must be at least "
              "1000", P_IKE_INNEG,
              _floorq("P61", 1, IKEINNEG,
                      [10, 100, 500, 999, 1000, 1001, 5000, 10000,
                       99999, 1000, 2000, 999, 1000, 7500, 750],
                      1000)),
        _rule("crypto ikev2 cluster slave hello must not exceed "
              "10000", P_SL_HELLO,
              _capq("P61", 2, SLHELLO,
                    [100, 500, 1000, 5000, 9999, 10000, 10001, 20000,
                     30000, 10000, 7500, 10000, 15000, 200, 10001],
                    10000)),
        _rule("crypto ikev2 redirect gateway must be init",
              P_REDIR_GW,
              _enum_eqq("P61", 3, REDIRGW, REDIRGW_S, REDIRGW_INIT,
                        "init")),
        _rule("crypto ikev2 authorization policy route distance "
              "must be a multiple of 25", P_RDIST,
              _multq("P61", 4, RDIST,
                     [25, 50, 100, 200, 250, 1, 24, 26, 30, 99, 25,
                      75, 250, 10, 125], 25)),
    ])
    prof("P62", "crypto holdout relation standard", [
        _rule("crypto ikev2 authorization policy mobileopt-serv "
              "port-number must be exactly 8443", P_MOBPORT,
              _exactq("P62", 1, MOBPORT,
                      [8443, 8442, 8444, 443, 8443, 8080, 8443,
                       65535, 8443, 8000, 8443, 8440, 8443, 9000,
                       8453], 8443)),
        _rule("the crypto ikev2 cluster master weight crypto-load "
              "must be below the crypto ikev2 cluster master weight "
              "system-load", [P_M_WC, P_M_WS],
              _pairq("P62", 2, "master weight crypto-load",
                     "master weight system-load",
                     [(10, 50), (50, 50), (50, 10), (0, 100),
                      (25, 25), (30, 31), (31, 30), (100, 100),
                      (20, 80), (80, 20), (49, 50), (50, 49),
                      (5, 95), (95, 5), (0, 1)])),
        _rule("crypto ikev2 cluster secondary max-session must be "
              "a multiple of 1000", P_S_MAXSESS,
              _multq("P62", 3, SMAXSESS,
                     [1000, 2000, 10000, 50000, 100000, 1, 999, 1001,
                      1500, 1000, 5000, 2500, 1000, 99999, 3000],
                     1000)),
        _rule("crypto ikev2 authorization policy session-lifetime "
              "must not exceed 86400", P_SESS,
              _capq("P62", 4, SESS,
                    [120, 3600, 7200, 43200, 86399, 86400, 86401,
                     100000, 25920000, 86400, 50000, 86400, 90000,
                     1000, 86401], 86400)),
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
    if not batch_guard("rs_crypto", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = _rs_records(_rs_profiles29(), "V29-RS", "rs29",
                          "template_instance_v29", facts, revs)
    records, n_dedup = dedupe(records, all_prompts(
        exclude=PARTS / "rs_crypto.jsonl"))
    assert_train_clean(records, "rs_crypto")
    assign_splits(records, quota=24)
    write_part("rs_crypto", records)
    return report("rs_crypto", {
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
    out = _rs_records(_rs_profiles_holdout(), "V29-HRS", "hrs29",
                      "template_instance_v29_holdout", facts, revs)
    for r in out:
        r["split"] = "held_out_v29"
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
PART_NAMES = ("rs_crypto",)


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v29 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v29]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v29 parts")
    train_add = sorted((r for r in all_v29 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v29 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v29_additions.jsonl", train_add),
                        ("dev_v29_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/tmp/v29cov/{out_name}")
        cov_out.parent.mkdir(parents=True, exist_ok=True)
        cmd = [sys.executable, str(HERE / "v3_coverage.py"),
               "--cache", str(V4.COV_CACHE),
               "--files"] + [str(f) for f in files] + \
              ["--out", str(cov_out)]
        subprocess.run(cmd, check=True, capture_output=True,
                       text=True)
        return json.loads(cov_out.read_text())

    base_files = [CORPUS / "train_v3_combined.jsonl"]
    for n in range(4, 29):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before29.json")
    after = coverage(base_files + [CORPUS / "train_v29_additions.jsonl",
                                   CORPUS / "dev_v29_additions.jsonl"],
                     "after29.json")
    addendum = {
        "corpus": "v29 additions (tranche 27, DEPTH, RS, crypto "
                  "profiles P55-P60 only; train/dev only; "
                  "benchmark v1, corpora v1-v28 and holdouts "
                  "v3-v28 frozen, untouched; no new combined file "
                  "— the v3 combined train remains the checkpoint)",
        "generator": "gen_corpus_v29.py",
        "plan": "yang-learn/CORPUS_V29_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V29_LOG.md",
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
        "held_out_v29": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v29.jsonl",
            "overlap": "zero prompts shared with any v1-v29 "
                       "train/dev file, holdout-v3..v28 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v29_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68248,
            "before_v29_raw": before["covered_strict_count"],
            "before_v29_normalized":
                before["covered_strict_normalized"],
            "with_v29_additions_raw": after["covered_strict_count"],
            "with_v29_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note": "not computed in this build (same as v4-v28): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "RS verdicts via in-generator declarative "
                      "predicates over pyang facts (v3-v5, v23, "
                      "v25, v27 method); every batch independently "
                      "verified by fresh checker code "
                      "(verify_v29_rs.py, verify_v29_holdout.py) "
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
    (CORPUS / "manifest_v29_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v29": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "rs_crypto": gen_rs}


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
