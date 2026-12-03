#!/usr/bin/env python3
"""Corpus v40 generator — DEPTH tranche 38 (RS, crypto headroom profiles).

Plan: yang-learn/CORPUS_V40_PLAN.md. Corpus v1–v39 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v40/*.jsonl,
corpus/holdout_v40.jsonl, corpus/train_v40_additions.jsonl,
corpus/dev_v40_additions.jsonl, corpus/manifest_v40_addendum.json.

RS method is v23/v25/v27/v29/v31/v33/v36/v38's, unchanged:
hand-authored deployment profiles (P95–P100 train, P101/P102
holdout) embedded in the prompt; each rule is a declarative
predicate over crypto headroom leaves whose base facts come ONLY
from pyang (wide load, via gen_corpus_v4.wide_facts). Profile
verdicts are computed by the in-generator predicates and
re-evaluated independently by verify_v40_rs.py /
verify_v40_holdout.py (fresh code that parses the rule text and
tested value(s) back out of each prompt). Holdout-v40 (P101/P102)
is generated BEFORE the train part and its profile ids never
appear in train/dev (asserted). Every profile targets at least
four DISTINCT leaves (the v23 P32 collision lesson).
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
PARTS = CORPUS / "parts_v40"
HOLDOUT_FILE = CORPUS / "holdout_v40.jsonl"

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v40_" not in p.name and p.name != "holdout_v40.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v40":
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
    """Holdout profiles P101/P102 never appear in train/dev."""
    for r in records:
        blob = r["prompt"] + r["completion"]
        for pid in ("P101", "P102"):
            if f"profile {pid}" in blob:
                raise SystemExit(
                    f"{where}: record {r['id']} uses holdout "
                    f"profile {pid}")


# ------------------------------------------------------------ crypto paths
# Headroom paths, exactly as in gen_corpus_v39.py RANGE_SPECS (plan §1).
P_PPS_I = "/native/crypto/ipsec/security-association/dummy/pps"
P_SEC_I = "/native/crypto/ipsec/security-association/dummy/seconds"
P_IDLE_P = ("/native/crypto/ipsec/profile/set/security-association/"
            "idle-time-container/idle-time")
P_LTSEC_P = ("/native/crypto/ipsec/profile/set/security-association/"
             "lifetime/seconds")
P_SEC_P = ("/native/crypto/ipsec/profile/set/security-association/"
           "dummy/seconds")
P_RETRY = "/native/crypto/isakmp/keepalive/retry-number"
P_NATKA = "/native/crypto/isakmp/nat/keepalive"
P_XAUTH = "/native/crypto/isakmp/xauth/timeout"
P_MAXLOG = "/native/crypto/isakmp/client/configuration/group/max-logins"
P_ROUTEM = "/native/crypto/isakmp/client/configuration/group/route-metric"
P_VERSION = ("/native/crypto/isakmp/client/configuration/group/"
             "configuration/version")
P_ISAKA = "/native/crypto/isakmp/profile/keepalive/number"
P_VTNUM = ("/native/crypto/isakmp/profile/virtual-template-option/"
           "virtual-template-number")
P_PPS_DM = "/native/crypto/dynamic-map/set/security-association/dummy/pps"
P_SEC_DM = "/native/crypto/dynamic-map/set/security-association/dummy/seconds"
P_DAYS_DM = ("/native/crypto/dynamic-map/set/security-association/"
             "lifetime/days")
P_DPD_SRV = "/native/crypto/ssl/ssl-authorization/policy/dpd-interval/server"
P_PFX6 = "/native/crypto/ssl/ssl-authorization/policy/ipv6/prefix"
P_REKEY = "/native/crypto/ssl/ssl-authorization/policy/rekey/time"
P_IDLE_SSL = "/native/crypto/ssl/ssl-authorization/policy/timeout/idle"
P_VT_SSL = "/native/crypto/ssl/ssl-profile/virtual-template"
P_HOURS = "/native/crypto/pki/server/lifetime/hours"
P_MINUTES = "/native/crypto/pki/server/lifetime/minutes"
P_ROLLDAYS = "/native/crypto/pki/server/auto-rollover/days"
P_INTERVAL = "/native/crypto/pki/crl/download/schedule/retries/interval"
P_NUM_CRL = "/native/crypto/pki/crl/download/schedule/retries/number"
P_PERIOD = "/native/crypto/pki/trustpoint/enrollment/retry/period"
P_PORT_TP = "/native/crypto/pki/trustpoint/enrollment/http-proxy/port"
P_EXTEND = ("/native/crypto/pki/trustpoint/crl/cache/cache-choice/"
            "extend/extend")  # full path; transp elides cache-choice
P_TRACK = "/native/crypto/gdoi/group/client/status/active-sa/track"
P_LOWEST = "/native/crypto/gdoi/group/server/local/identifier/range/lowest"
P_HIGHEST = "/native/crypto/gdoi/group/server/local/identifier/range/highest"
P_RDAYS_G = "/native/crypto/gdoi/group/server/local/rekey/lifetime/days"
P_WS_G = ("/native/crypto/gdoi/group/server/local/sa/ipsec/replay/"
          "time/window-size")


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


PPS_I = "The crypto ipsec dummy pps"
SEC_I = "The crypto ipsec dummy seconds"
IDLE_P = "The crypto ipsec profile idle-time"
LTSEC_P = "The crypto ipsec profile lifetime seconds"
SEC_P = "The crypto ipsec profile dummy seconds"
RETRY = "The crypto isakmp keepalive retry"
NATKA = "The crypto isakmp nat keepalive"
XAUTH = "The crypto isakmp xauth timeout"
MAXLOG = "The crypto isakmp group max-logins"
ROUTEM = "The crypto isakmp group route-metric"
VERSION = "The crypto isakmp group version"
ISAKA = "The crypto isakmp profile keepalive number"
VTNUM = "The crypto isakmp profile virtual-template number"
PPS_DM = "The crypto dynamic-map dummy pps"
SEC_DM = "The crypto dynamic-map dummy seconds"
DAYS_DM = "The crypto dynamic-map lifetime days"
DPD_SRV = "The crypto ssl-authorization dpd server"
PFX6 = "The crypto ssl-authorization ipv6 prefix"
REKEY = "The crypto ssl-authorization rekey time"
IDLE_SSL = "The crypto ssl-authorization idle timeout"
VT_SSL = "The crypto ssl-profile virtual-template"
HOURS = "The crypto pki server lifetime hours"
MINUTES = "The crypto pki server lifetime minutes"
ROLLDAYS = "The crypto pki server rollover days"
INTERVAL = "The crypto pki crl retries interval"
NUM_CRL = "The crypto pki crl retries number"
PERIOD = "The crypto pki trustpoint retry period"
PORT_TP = "The crypto pki trustpoint enrollment proxy port"
EXTEND = "The crypto pki trustpoint crl extend"
TRACK = "The crypto gdoi track"
RDAYS_G = "The crypto gdoi rekey days"
WS_G = "The crypto gdoi replay window-size"


def _rs_profiles40():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P95", "crypto headroom ipsec standard", [
        _rule("crypto ipsec dummy pps must not exceed 10", P_PPS_I,
              _capq("P95", 1, PPS_I, [0,1,5,9,10,11,15,20,25,10,7,10,12,2,11], 10)),
        _rule("crypto ipsec dummy seconds must be at least 60", P_SEC_I,
              _floorq("P95", 2, SEC_I, [1,10,30,59,60,61,120,600,3600,60,60,59,60,300,20], 60)),
        _rule("crypto ipsec profile idle-time must be at least 3600", P_IDLE_P,
              _floorq("P95", 3, IDLE_P, [60,100,600,3599,3600,3601,7200,43200,86400,3600,3600,3599,3600,10000,1000], 3600)),
        _rule("crypto ipsec profile lifetime seconds must not exceed 86400", P_LTSEC_P,
              _capq("P95", 4, LTSEC_P, [120,1000,3600,7200,86399,86400,86401,100000,2592000,86400,43200,86400,90000,600,86401], 86400)),
    ])
    prof("P96", "crypto headroom isakmp standard", [
        _rule("crypto isakmp keepalive retry must not exceed 10", P_RETRY,
              _capq("P96", 1, RETRY, [2,3,5,9,10,11,20,30,60,10,7,10,15,4,11], 10)),
        _rule("crypto isakmp nat keepalive must be at least 60", P_NATKA,
              _floorq("P96", 2, NATKA, [5,10,30,59,60,61,120,600,3600,60,60,59,60,300,20], 60)),
        _rule("crypto isakmp xauth timeout must be exactly 30", P_XAUTH,
              _exactq("P96", 3, XAUTH, [30,5,30,30,29,30,31,90,30,10,30,60,30,30,45], 30)),
        _rule("crypto isakmp group max-logins must not exceed 5", P_MAXLOG,
              _capq("P96", 4, MAXLOG, [1,2,3,4,5,6,7,8,10,5,5,4,5,9,6], 5)),
    ])
    prof("P97", "crypto headroom isakmp profile standard", [
        _rule("crypto isakmp group route-metric must not exceed 100", P_ROUTEM,
              _capq("P97", 1, ROUTEM, [1,5,10,50,99,100,101,200,255,100,75,100,150,2,101], 100)),
        _rule("crypto isakmp group version must be at least 1000", P_VERSION,
              _floorq("P97", 2, VERSION, [1,10,100,999,1000,1001,5000,10000,32767,1000,1000,999,1000,2000,500], 1000)),
        _rule("crypto isakmp profile keepalive number must not exceed 600", P_ISAKA,
              _capq("P97", 3, ISAKA, [10,20,60,100,599,600,601,1200,3600,600,300,600,900,15,601], 600)),
        _rule("crypto isakmp profile virtual-template number must not exceed 1000", P_VTNUM,
              _capq("P97", 4, VTNUM, [1,10,100,500,999,1000,1001,2000,4095,1000,500,1000,1500,5,1001], 1000)),
    ])
    prof("P98", "crypto headroom dynamic-map ssl standard", [
        _rule("crypto dynamic-map lifetime days must not exceed 7", P_DAYS_DM,
              _capq("P98", 1, DAYS_DM, [1,2,3,5,6,7,8,10,30,7,7,6,7,15,8], 7)),
        _rule("crypto ssl-authorization dpd server must be at least 60", P_DPD_SRV,
              _floorq("P98", 2, DPD_SRV, [5,10,30,59,60,61,120,600,3600,60,60,59,60,300,20], 60)),
        _rule("crypto ssl-authorization ipv6 prefix must be exactly 64", P_PFX6,
              _exactq("P98", 3, PFX6, [64,1,64,64,63,64,65,128,64,32,64,96,64,64,48], 64)),
        _rule("crypto ssl-authorization rekey time must not exceed 7200", P_REKEY,
              _capq("P98", 4, REKEY, [240,300,600,1000,7199,7200,7201,10000,43200,7200,3600,7200,8000,500,7201], 7200)),
    ])
    prof("P99", "crypto headroom ssl pki standard", [
        _rule("crypto ssl-authorization idle timeout must be at least 3600", P_IDLE_SSL,
              _floorq("P99", 1, IDLE_SSL, [60,100,600,3599,3600,3601,7200,43200,86400,3600,3600,3599,3600,10000,1000], 3600)),
        _rule("crypto ssl-profile virtual-template must not exceed 50", P_VT_SSL,
              _capq("P99", 2, VT_SSL, [1,5,10,25,49,50,51,100,200,50,25,50,75,2,51], 50)),
        _rule("crypto pki server lifetime hours must not exceed 12", P_HOURS,
              _capq("P99", 3, HOURS, [0,1,3,6,11,12,13,18,23,12,6,12,15,2,13], 12)),
        _rule("crypto pki crl retries number must be a multiple of 3", P_NUM_CRL,
              _multq("P99", 4, NUM_CRL, [3,6,9,12,15,1,2,4,5,7,3,9,8,12,10], 3)),
    ])
    prof("P100", "crypto headroom relation standard", [
        _rule("the crypto gdoi identifier lowest must be below the crypto gdoi identifier highest", [P_LOWEST, P_HIGHEST],
              _pairq("P100", 1, "crypto gdoi identifier lowest", "crypto gdoi identifier highest",
                     [(0,127),(127,127),(100,10),(0,1),(50,50),(50,51),(51,50),(120,120),(10,100),(100,10),(25,75),(75,25),(0,64),(64,0),(33,34)])),
        _rule("crypto gdoi track must not exceed 500", P_TRACK,
              _capq("P100", 2, TRACK, [1,10,50,100,499,500,501,750,1000,500,250,500,600,5,501], 500)),
        _rule("crypto gdoi rekey days must be at least 7", P_RDAYS_G,
              _floorq("P100", 3, RDAYS_G, [1,2,3,6,7,8,10,20,30,7,7,6,7,14,4], 7)),
        _rule("crypto pki trustpoint retry period must not exceed 30", P_PERIOD,
              _capq("P100", 4, PERIOD, [1,5,10,20,29,30,31,45,60,30,15,30,40,2,31], 30)),
    ])
    return P


def _rs_profiles_holdout():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P101", "crypto headroom reserved standard", [
        _rule("crypto dynamic-map dummy pps must not exceed 20", P_PPS_DM,
              _capq("P101", 1, PPS_DM, [0,5,10,15,19,20,21,22,25,20,20,19,20,23,21], 20)),
        _rule("crypto ipsec profile dummy seconds must not exceed 600", P_SEC_P,
              _capq("P101", 2, SEC_P, [1,10,60,100,599,600,601,1200,3600,600,300,600,900,30,601], 600)),
        _rule("crypto pki server rollover days must not exceed 365", P_ROLLDAYS,
              _capq("P101", 3, ROLLDAYS, [0,30,90,180,364,365,366,730,1825,365,200,365,500,10,366], 365)),
        _rule("crypto pki trustpoint crl extend must not exceed 720", P_EXTEND,
              _capq("P101", 4, EXTEND, [1,60,120,300,719,720,721,1000,1440,720,360,720,900,30,721], 720)),
    ])
    prof("P102", "crypto headroom holdout relation standard", [
        _rule("the crypto pki server lifetime minutes must be below the crypto pki crl retries interval", [P_MINUTES, P_INTERVAL],
              _pairq("P102", 1, "crypto pki server lifetime minutes", "crypto pki crl retries interval",
                     [(0,600),(59,59),(50,15),(0,15),(30,30),(30,31),(31,30),(59,600),(10,100),(45,45),(20,200),(55,20),(5,500),(59,15),(0,16)])),
        _rule("crypto pki trustpoint enrollment proxy port must be exactly 8080", P_PORT_TP,
              _exactq("P102", 2, PORT_TP, [8080,1,8080,8080,8079,8080,8081,10000,8080,80,8080,443,8080,8080,3128], 8080)),
        _rule("crypto gdoi replay window-size must be a multiple of 10", P_WS_G,
              _multq("P102", 3, WS_G, [10,20,50,100,90,1,5,9,11,15,10,40,7,60,99], 10)),
        _rule("crypto dynamic-map dummy seconds must be at least 300", P_SEC_DM,
              _floorq("P102", 4, SEC_DM, [1,10,60,100,299,300,301,600,3600,300,300,299,300,1200,120], 300)),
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
    if not batch_guard("rs_crypto_headroom", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = _rs_records(_rs_profiles40(), "V40-RS", "rs40",
                          "template_instance_v40", facts, revs)
    records, n_dedup = dedupe(records, all_prompts(
        exclude=PARTS / "rs_crypto_headroom.jsonl"))
    assert_train_clean(records, "rs_crypto_headroom")
    assign_splits(records, quota=24)
    write_part("rs_crypto_headroom", records)
    return report("rs_crypto_headroom", {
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
    out = _rs_records(_rs_profiles_holdout(), "V40-HRS", "hrs40",
                      "template_instance_v40_holdout", facts, revs)
    for r in out:
        r["split"] = "held_out_v40"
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
PART_NAMES = ("rs_crypto_headroom",)


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v40 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v40]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v40 parts")
    train_add = sorted((r for r in all_v40 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v40 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v40_additions.jsonl", train_add),
                        ("dev_v40_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/tmp/v40cov/{out_name}")
        cov_out.parent.mkdir(parents=True, exist_ok=True)
        cmd = [sys.executable, str(HERE / "v3_coverage.py"),
               "--cache", str(V4.COV_CACHE),
               "--files"] + [str(f) for f in files] + \
              ["--out", str(cov_out)]
        subprocess.run(cmd, check=True, capture_output=True,
                       text=True)
        return json.loads(cov_out.read_text())

    base_files = [CORPUS / "train_v3_combined.jsonl"]
    for n in range(4, 40):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before40.json")
    after = coverage(base_files + [CORPUS / "train_v40_additions.jsonl",
                                   CORPUS / "dev_v40_additions.jsonl"],
                     "after40.json")
    addendum = {
        "corpus":  "v40 additions (tranche 38, DEPTH, RS, crypto "
                   "headroom profiles P95-P100 only; train/dev only; "
                   "benchmark v1, corpora v1-v39 and holdouts "
                    "v3-v39 frozen, untouched; no new combined file "
                  "— the v3 combined train remains the checkpoint)",
        "generator": "gen_corpus_v40.py",
        "plan": "yang-learn/CORPUS_V40_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V40_LOG.md",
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
        "held_out_v40": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v40.jsonl",
            "overlap":  "zero prompts shared with any v1-v40 "
                        "train/dev file, holdout-v3..v39 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v40_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68248,
            "before_v40_raw": before["covered_strict_count"],
            "before_v40_normalized":
                before["covered_strict_normalized"],
            "with_v40_additions_raw": after["covered_strict_count"],
            "with_v40_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note":  "not computed in this build (same as v4-v39): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "RS verdicts via in-generator declarative "
                      "predicates over pyang facts (v3-v5, v23, "
                      "v25, v27, v29, v31, v33 method); every batch "
                      "independently verified by fresh checker code "
                       "(verify_v40_rs.py, verify_v40_holdout.py) "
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
    (CORPUS / "manifest_v40_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v40": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "rs_crypto_headroom": gen_rs}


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
