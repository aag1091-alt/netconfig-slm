#!/usr/bin/env python3
"""Corpus v38 generator — DEPTH tranche 36 (RS, crypto rest-of-tree profiles).

Plan: yang-learn/CORPUS_V38_PLAN.md. Corpus v1–v37 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v38/*.jsonl,
corpus/holdout_v38.jsonl, corpus/train_v38_additions.jsonl,
corpus/dev_v38_additions.jsonl, corpus/manifest_v38_addendum.json.

RS method is v23/v25/v27/v29/v31/v33's, unchanged: hand-authored
deployment profiles (P87–P92 train, P93/P94 holdout) embedded in
the prompt; each rule is a declarative predicate over crypto
rest-of-tree leaves whose base facts come ONLY from pyang
(wide load, via gen_corpus_v4.wide_facts). Profile verdicts are computed by the
in-generator predicates and re-evaluated independently by
verify_v38_rs.py / verify_v38_holdout.py (fresh code that parses
the rule text and tested value(s) back out of each prompt).
Holdout-v38 (P93/P94) is generated BEFORE the train part and its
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
PARTS = CORPUS / "parts_v38"
HOLDOUT_FILE = CORPUS / "holdout_v38.jsonl"

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v38_" not in p.name and p.name != "holdout_v38.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v38":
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
    """Holdout profiles P93/P94 never appear in train/dev."""
    for r in records:
        blob = r["prompt"] + r["completion"]
        for pid in ("P93", "P94"):
            if f"profile {pid}" in blob:
                raise SystemExit(
                    f"{where}: record {r['id']} uses holdout "
                    f"profile {pid}")


# ------------------------------------------------------------ aaa paths
# ------------------------------------------------------------ crypto paths
# Rest-of-tree paths, exactly as in gen_corpus_v37.py (plan §1).
P_RETRY = "/native/crypto/ipsec/optional/retry"
P_IDLE = "/native/crypto/ipsec/security-association/idle-time"
P_LTSEC = "/native/crypto/ipsec/security-association/lifetime/seconds"
P_LIMIT = "/native/crypto/ipsec/profile/set/security-policy/limit"
P_IPRR = "/native/crypto/ipsec/profile/set/reverse-route/distance"
P_KEEP = "/native/crypto/isakmp/keepalive/number"
P_ISALIFE = "/native/crypto/isakmp/policy/lifetime"
P_DHCP = "/native/crypto/isakmp/client/configuration/group/dhcp/timeout"
P_GRPMAX = "/native/crypto/isakmp/client/configuration/group/max-users"
P_QOS = "/native/crypto/isakmp/profile/qos-group"
P_DMRR = "/native/crypto/dynamic-map/set/reverse-route/distance"
P_DMIDLE = "/native/crypto/dynamic-map/set/security-association/idle-time-container/idle-time"
P_DPD = "/native/crypto/ssl/ssl-authorization/policy/dpd-interval/client"
P_SSLKEEP = "/native/crypto/ssl/ssl-authorization/policy/keepalive"
P_MTU = "/native/crypto/ssl/ssl-authorization/policy/mtu"
P_SESS = "/native/crypto/ssl/ssl-authorization/policy/timeout/session"
P_SSLMAX = "/native/crypto/ssl/ssl-profile/max-users"
P_DAYS = "/native/crypto/pki/server/lifetime/days"
P_CRL = "/native/crypto/pki/crl/cache/size"
P_COUNT = "/native/crypto/pki/trustpoint/enrollment/retry/count"
P_PORT = "/native/crypto/pki/trustpoint/http-proxy/port"
P_TOKEN = "/native/crypto/pki/token/token-name/removal/timeout"
P_GDOI = "/native/crypto/gdoi/group/client/recovery-check/interval"
P_PDU = "/native/crypto/gdoi/group/server/local/redundancy/protocol/pdu"
P_MSEC = "/native/crypto/gdoi/group/server/local/sa/d3p/window/msec"
P_ERR = "/native/crypto/ssl/diagnose/error"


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


ACCTSTOP = "The aaa radius proxy timer acct-stop"

RETRY = "The crypto ipsec retry"
IDLE = "The crypto ipsec idle-time"
LTSEC = "The crypto ipsec lifetime seconds"
LIMIT = "The crypto ipsec profile limit"
KEEP = "The crypto isakmp keepalive number"
ISALIFE = "The crypto isakmp policy lifetime"
DHCP = "The crypto isakmp group dhcp timeout"
GRPMAX = "The crypto isakmp group max-users"
QOS = "The crypto isakmp profile qos-group"
DMRR = "The crypto dynamic-map reverse-route distance"
DMIDLE = "The crypto dynamic-map idle-time"
DPD = "The crypto ssl-authorization dpd client"
SSLKEEP = "The crypto ssl-authorization keepalive"
MTU = "The crypto ssl-authorization mtu"
SESS = "The crypto ssl-authorization session timeout"
SSLMAX = "The crypto ssl-profile max-users"
DAYS = "The crypto pki server lifetime days"
CRL = "The crypto pki crl cache size"
COUNT = "The crypto pki trustpoint retry count"
PORT = "The crypto pki trustpoint proxy port"
TOKEN = "The crypto pki token removal timeout"
GDOI = "The crypto gdoi recovery interval"
PDU = "The crypto gdoi redundancy pdu"
MSEC = "The crypto gdoi window msec"
ERR = "The crypto ssl diagnose error"


def _rs_profiles38():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P87", "crypto ipsec standard", [
        _rule("crypto ipsec retry must not exceed 3600", P_RETRY,
              _capq("P87", 1, RETRY, [60,100,500,1000,3599,3600,3601,7200,86400,3600,1800,3600,5000,60,3601], 3600)),
        _rule("crypto ipsec idle-time must be at least 600", P_IDLE,
              _floorq("P87", 2, IDLE, [60,100,300,599,600,601,1200,3600,86400,600,600,599,600,1800,120], 600)),
        _rule("crypto ipsec lifetime seconds must not exceed 43200", P_LTSEC,
              _capq("P87", 3, LTSEC, [120,1000,3600,7200,43199,43200,43201,86400,80000,43200,36000,43200,50000,600,43201], 43200)),
        _rule("crypto ipsec profile limit must not exceed 10000", P_LIMIT,
              _capq("P87", 4, LIMIT, [0,100,500,1000,9999,10000,10001,20000,50000,10000,5000,10000,15000,10,10001], 10000)),
    ])
    prof("P88", "crypto isakmp standard", [
        _rule("crypto isakmp keepalive number must not exceed 300", P_KEEP,
              _capq("P88", 1, KEEP, [10,20,60,100,299,300,301,600,3600,300,120,300,500,15,301], 300)),
        _rule("crypto isakmp policy lifetime must be at least 3600", P_ISALIFE,
              _floorq("P88", 2, ISALIFE, [60,100,500,3599,3600,3601,7200,43200,86400,3600,3600,3599,3600,10000,1000], 3600)),
        _rule("crypto isakmp group dhcp timeout must be exactly 10", P_DHCP,
              _exactq("P88", 3, DHCP, [10,4,10,10,9,10,11,30,10,5,10,20,10,10,7], 10)),
        _rule("crypto isakmp group max-users must not exceed 500", P_GRPMAX,
              _capq("P88", 4, GRPMAX, [1,10,50,100,499,500,501,1000,5000,500,250,500,750,5,501], 500)),
    ])
    prof("P89", "crypto dynamic-map ssl standard", [
        _rule("crypto dynamic-map reverse-route distance must not exceed 100", P_DMRR,
              _capq("P89", 1, DMRR, [1,5,10,50,99,100,101,200,255,100,75,100,150,2,101], 100)),
        _rule("crypto ssl-authorization dpd client must be at least 60", P_DPD,
              _floorq("P89", 2, DPD, [5,10,30,59,60,61,120,600,3600,60,60,59,60,300,20], 60)),
        _rule("crypto ssl-authorization keepalive must not exceed 300", P_SSLKEEP,
              _capq("P89", 3, SSLKEEP, [10,20,60,100,299,300,301,450,600,300,150,300,400,15,301], 300)),
        _rule("crypto ssl-authorization mtu must be at least 1000", P_MTU,
              _floorq("P89", 4, MTU, [576,600,800,999,1000,1001,1200,1400,1406,1000,1000,999,1000,1100,700], 1000)),
    ])
    prof("P90", "crypto pki standard", [
        _rule("crypto pki server lifetime days must not exceed 365", P_DAYS,
              _capq("P90", 1, DAYS, [0,30,90,180,364,365,366,730,7305,365,200,365,500,10,366], 365)),
        _rule("crypto pki crl cache size must not exceed 4096", P_CRL,
              _capq("P90", 2, CRL, [0,64,256,1024,4095,4096,4097,8192,131072,4096,2048,4096,6000,100,4097], 4096)),
        _rule("crypto pki trustpoint retry count must be a multiple of 5", P_COUNT,
              _multq("P90", 3, COUNT, [5,10,15,20,100,1,2,3,4,6,5,25,7,50,9], 5)),
        _rule("crypto pki trustpoint proxy port must be exactly 8080", P_PORT,
              _exactq("P90", 4, PORT, [8080,1,8080,8080,8079,8080,8081,10000,8080,80,8080,443,8080,8080,3128], 8080)),
    ])
    prof("P91", "crypto gdoi token standard", [
        _rule("crypto gdoi recovery interval must be at least 300", P_GDOI,
              _floorq("P91", 1, GDOI, [100,150,200,299,300,301,500,800,1000,300,300,299,300,600,120], 300)),
        _rule("crypto gdoi redundancy pdu must not exceed 10000", P_PDU,
              _capq("P91", 2, PDU, [1,100,500,1000,9999,10000,10001,20000,65000,10000,5000,10000,15000,10,10001], 10000)),
        _rule("crypto gdoi window msec must be a multiple of 1000", P_MSEC,
              _multq("P91", 3, MSEC, [1000,2000,5000,10000,100000,1500,2500,999,1001,3001,1000,20000,1234,50000,9999], 1000)),
        _rule("crypto pki token removal timeout must not exceed 120", P_TOKEN,
              _capq("P91", 4, TOKEN, [0,10,30,60,119,120,121,240,480,120,90,120,200,5,121], 120)),
    ])
    prof("P92", "crypto relation standard", [
        _rule("the crypto ipsec retry must be below the crypto isakmp policy lifetime", [P_RETRY, P_ISALIFE],
              _pairq("P92", 1, "crypto ipsec retry", "crypto isakmp policy lifetime",
                     [(60,3600),(3600,3600),(3600,60),(60,86400),(100,100),(100,101),(101,100),(8000,8000),(500,5000),(5000,500),(1000,2000),(2000,1000),(60,950),(950,60),(60,61)])),
        _rule("crypto isakmp profile qos-group must not exceed 512", P_QOS,
              _capq("P92", 2, QOS, [1,10,50,100,511,512,513,800,1023,512,256,512,700,5,513], 512)),
        _rule("crypto ssl-profile max-users must be at least 100", P_SSLMAX,
              _floorq("P92", 3, SSLMAX, [1,10,50,99,100,101,500,1000,10000,100,100,99,100,250,20], 100)),
        _rule("crypto ssl-authorization session timeout must not exceed 86400", P_SESS,
              _capq("P92", 4, SESS, [1,100,3600,7200,86399,86400,86401,100000,1209600,86400,43200,86400,90000,60,86401], 86400)),
    ])
    return P


def _rs_profiles_holdout():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P93", "crypto reserved standard", [
        _rule("crypto ipsec retry must be at least 300", P_RETRY,
              _floorq("P93", 1, RETRY, [60,100,200,299,300,301,600,3600,86400,300,300,299,300,1200,120], 300)),
        _rule("crypto ipsec profile limit must be exactly 1000", P_LIMIT,
              _exactq("P93", 2, LIMIT, [1000,0,1000,1000,999,1000,1001,50000,1000,100,1000,5000,1000,1000,2000], 1000)),
        _rule("crypto ssl diagnose error must not exceed 100", P_ERR,
              _capq("P93", 3, ERR, [1,5,10,50,99,100,101,500,1000,100,75,100,200,2,101], 100)),
        _rule("crypto dynamic-map idle-time must be at least 3600", P_DMIDLE,
              _floorq("P93", 4, DMIDLE, [60,100,600,3599,3600,3601,7200,43200,86400,3600,3600,3599,3600,10000,1000], 3600)),
    ])
    prof("P94", "crypto holdout relation standard", [
        _rule("the crypto ssl-authorization dpd client must be below the crypto ssl-authorization session timeout", [P_DPD, P_SESS],
              _pairq("P94", 1, "crypto ssl-authorization dpd client", "crypto ssl-authorization session timeout",
                     [(60,3600),(3600,3600),(3000,60),(5,1209600),(100,100),(100,101),(101,100),(3500,3500),(200,8000),(800,2000),(599,600),(600,599),(10,40000),(3000,10),(5,6)])),
        _rule("crypto pki server lifetime days must be at least 30", P_DAYS,
              _floorq("P94", 2, DAYS, [0,5,10,29,30,31,90,365,7305,30,30,29,30,180,7], 30)),
        _rule("crypto gdoi recovery interval must not exceed 800", P_GDOI,
              _capq("P94", 3, GDOI, [100,200,300,500,799,800,801,900,1000,800,600,800,850,150,801], 800)),
        _rule("crypto pki token removal timeout must be a multiple of 30", P_TOKEN,
              _multq("P94", 4, TOKEN, [0,30,60,90,480,10,15,29,31,45,0,120,7,300,100], 30)),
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
    if not batch_guard("rs_crypto_rest", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = _rs_records(_rs_profiles38(), "V38-RS", "rs38",
                          "template_instance_v38", facts, revs)
    records, n_dedup = dedupe(records, all_prompts(
        exclude=PARTS / "rs_crypto_rest.jsonl"))
    assert_train_clean(records, "rs_crypto_rest")
    assign_splits(records, quota=24)
    write_part("rs_crypto_rest", records)
    return report("rs_crypto_rest", {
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
    out = _rs_records(_rs_profiles_holdout(), "V38-HRS", "hrs38",
                      "template_instance_v38_holdout", facts, revs)
    for r in out:
        r["split"] = "held_out_v38"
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
PART_NAMES = ("rs_crypto_rest",)


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v38 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v38]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v38 parts")
    train_add = sorted((r for r in all_v38 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v38 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v38_additions.jsonl", train_add),
                        ("dev_v38_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/tmp/v38cov/{out_name}")
        cov_out.parent.mkdir(parents=True, exist_ok=True)
        cmd = [sys.executable, str(HERE / "v3_coverage.py"),
               "--cache", str(V4.COV_CACHE),
               "--files"] + [str(f) for f in files] + \
              ["--out", str(cov_out)]
        subprocess.run(cmd, check=True, capture_output=True,
                       text=True)
        return json.loads(cov_out.read_text())

    base_files = [CORPUS / "train_v3_combined.jsonl"]
    for n in range(4, 38):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before38.json")
    after = coverage(base_files + [CORPUS / "train_v38_additions.jsonl",
                                   CORPUS / "dev_v38_additions.jsonl"],
                     "after38.json")
    addendum = {
        "corpus":  "v38 additions (tranche 36, DEPTH, RS, crypto "
                   "rest-of-tree profiles P87-P92 only; train/dev only; "
                   "benchmark v1, corpora v1-v37 and holdouts "
                    "v3-v37 frozen, untouched; no new combined file "
                  "— the v3 combined train remains the checkpoint)",
        "generator": "gen_corpus_v38.py",
        "plan": "yang-learn/CORPUS_V38_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V38_LOG.md",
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
        "held_out_v38": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v38.jsonl",
            "overlap":  "zero prompts shared with any v1-v38 "
                        "train/dev file, holdout-v3..v37 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v38_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68248,
            "before_v38_raw": before["covered_strict_count"],
            "before_v38_normalized":
                before["covered_strict_normalized"],
            "with_v38_additions_raw": after["covered_strict_count"],
            "with_v38_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note":  "not computed in this build (same as v4-v37): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "RS verdicts via in-generator declarative "
                      "predicates over pyang facts (v3-v5, v23, "
                      "v25, v27, v29, v31, v33 method); every batch "
                      "independently verified by fresh checker code "
                       "(verify_v38_rs.py, verify_v38_holdout.py) "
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
    (CORPUS / "manifest_v38_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v38": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "rs_crypto_rest": gen_rs}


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
