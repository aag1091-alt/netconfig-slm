#!/usr/bin/env python3
"""Corpus v85 generator — DEPTH tranche 83 (RS, snmp + login + identity + user-name profiles).

Plan: yang-learn/CORPUS_V85_PLAN.md. Corpus v1–v84 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v85/*.jsonl,
corpus/holdout_v85.jsonl, corpus/train_v85_additions.jsonl,
corpus/dev_v85_additions.jsonl, corpus/manifest_v85_addendum.json.

RS method is v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44/v46/v62/
v64/v66/v68/v70/v73/v75/v77/v79/v81/v83's, unchanged: hand-authored
deployment profiles (P263–P268 train, P269/P270 holdout) embedded
in the prompt; each rule is a declarative predicate over
snmp/login/identity/user-name leaves whose base facts come ONLY
from pyang (wide load, via
gen_corpus_v4.wide_facts). Source modules are resolved through
the transparent-to-full path index with a src_modules_any
fallback (the v45 _src_for pattern). Profile verdicts are
computed by the in-generator predicates and re-evaluated
independently by verify_v85_rs.py / verify_v85_holdout.py (fresh
code that parses the rule text and tested value(s) back out of
each prompt). Holdout-v85 (P269/P270) is generated BEFORE the
train part and its profile ids never appear in train/dev
(asserted). Every profile targets at least four DISTINCT leaves
(the v23 P32 collision lesson). Supply note (plan §1): the v84
GO set carries 37 range classes, so the 24 train rules use 25
distinct leaves with no reuse anywhere in train; disclosed in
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
PARTS = CORPUS / "parts_v85"
HOLDOUT_FILE = CORPUS / "holdout_v85.jsonl"

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v85_" not in p.name and p.name != "holdout_v85.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v85":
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
    """Holdout profiles P269/P270 never appear in train/dev."""
    for r in records:
        blob = r["prompt"] + r["completion"]
        for pid in ("P269", "P270"):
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



# ------------------------------------------------- v84 paths
# The 25 train rule leaves (plan §1), transparent paths verbatim
# from CORPUS_V84_PLAN.md §1. v85 profiles target all 25 in train.
P_A = "/native/snmp/mib/flash/cache/interval"
P_B = "/native/snmp/mib/notification-log/globalsize"
P_C = "/native/snmp/monitor/response"
P_D = "/native/snmp/mib/event/sample/minimum"
P_E = "/native/login/block-config/block-for"
P_F = "/native/login/delay"
P_G = "/native/login/password-reuse-interval"
P_H = "/native/login/on-success/log/every"
P_I = "/native/login/password-warning-interval/days"
P_J = "/native/login/password-warning-interval/hours"
P_K = "/native/login/password-warning-interval/minutes"
P_L = "/native/login/password-warning-interval/months"
P_M = "/native/identity/policy/absolute-timer"
P_N = "/native/identity/policy/inactivity-timer"
P_O = "/native/identity/policy/sgt"
P_P = "/native/identity/policy/vlan"
P_Q = "/native/user-name/privilege"
P_R = "/native/user-name/type/network-user/guest-user/lifetime/day"
P_S = "/native/user-name/type/network-user/guest-user/lifetime/hour"
P_T = "/native/user-name/type/network-user/guest-user/max-login-limit"
P_U = "/native/login/block-config/attempts"
P_V = "/native/login/on-failure/log/every"
P_W = "/native/snmp/mib/flowmon/alarmhistorysize"
P_X = "/native/snmp/mib/notification-log/globalageout"
P_Y = "/native/identity/policy/no/vlan"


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


A = "The snmp flash cache interval"
B = "The snmp notification-log globalsize"
C = "The snmp monitor response"
D = "The snmp event sample minimum"
E = "The login block-config block-for"
F = "The login delay"
G = "The login password-reuse-interval"
H = "The login on-success log every"
I = "The login password-warning days"
J = "The login password-warning hours"
K = "The login password-warning minutes"
L = "The login password-warning months"
M = "The identity policy absolute-timer"
N = "The identity policy inactivity-timer"
O = "The identity policy sgt"
Pp = "The identity policy vlan"
Q = "The user-name privilege"
R = "The guest-user lifetime day"
S = "The guest-user lifetime hour"
T = "The guest-user max-login-limit"
W = "The snmp flowmon alarmhistorysize"
X = "The snmp notification-log globalageout"
Y = "The identity policy no vlan"
PA = "login block-config attempts value"
PB = "login on-failure log every value"
PC = "login password-warning hours value"
PD = "login password-warning minutes value"


def _rs_profiles85():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P263", "snmp standard", [
        _rule("snmp flash cache interval must not exceed 30", P_A,
              _capq("P263", 1, A, [1,5,10,29,30,31,45,60,30,15,30,50,2,31,20], 30)),
        _rule("snmp notification-log globalsize must be at least 5000", P_B,
              _floorq("P263", 2, B, [1,100,1000,4999,5000,5001,10000,15000,5000,7500,5000,4999,5000,12000,2500], 5000)),
        _rule("snmp monitor response must be a multiple of 500", P_C,
              _multq("P263", 3, C, [1000,1500,2000,5000,10000,1001,1100,1234,3000,4500,1000,2500,1750,10000,6000], 500)),
        _rule("snmp event sample minimum must be exactly 1000000", P_D,
              _exactq("P263", 4, D, [1000000,1,1000000,1000000,999999,1000000,1000001,2147483647,1000000,500000,1000000,2000000,1000000,1000000,42], 1000000)),
    ])
    prof("P264", "login block standard", [
        _rule("login block-config block-for must not exceed 300", P_E,
              _capq("P264", 1, E, [1,10,60,299,300,301,1000,65535,300,120,300,301,30,301,180], 300)),
        _rule("login delay must be a multiple of 2", P_F,
              _multq("P264", 2, F, [2,4,6,8,10,1,3,5,2,8,7,4,9,10,6], 2)),
        _rule("login password-reuse-interval must be at least 30", P_G,
              _floorq("P264", 3, G, [1,10,29,30,31,90,365,30,30,29,30,180,5,31,60], 30)),
        _rule("login on-success log every must be exactly 10", P_H,
              _exactq("P264", 4, H, [10,1,10,10,9,10,11,65535,10,5,10,100,10,10,2], 10)),
    ])
    prof("P265", "login warning standard", [
        _rule("login password-warning days must not exceed 14", P_I,
              _capq("P265", 1, I, [0,1,7,13,14,15,20,30,14,10,14,15,3,15,12], 14)),
        _rule("login password-warning hours must be at least 12", P_J,
              _floorq("P265", 2, J, [0,5,11,12,13,20,23,12,12,11,12,18,2,13,15], 12)),
        _rule("login password-warning minutes must be a multiple of 15", P_K,
              _multq("P265", 3, K, [0,15,30,45,1,10,59,20,15,30,7,45,16,0,30], 15)),
        _rule("login password-warning months must be exactly 6", P_L,
              _exactq("P265", 4, L, [6,0,6,6,5,6,7,11,6,3,6,9,6,6,1], 6)),
    ])
    prof("P266", "identity standard", [
        _rule("identity policy absolute-timer must not exceed 3600", P_M,
              _capq("P266", 1, M, [1,60,600,3599,3600,3601,10000,65535,3600,1800,3600,7200,100,3601,2400], 3600)),
        _rule("identity policy inactivity-timer must be at least 600", P_N,
              _floorq("P266", 2, N, [0,100,599,600,601,3600,65535,600,600,599,600,7200,50,601,1200], 600)),
        _rule("identity policy sgt must be a multiple of 10", P_O,
              _multq("P266", 3, O, [10,20,100,1000,65510,2,3,15,500,2000,10,50,25,65519,100], 10)),
        _rule("identity policy vlan must not exceed 2000", P_P,
              _capq("P266", 4, Pp, [1,100,500,1999,2000,2001,3000,4094,2000,1000,2000,2001,10,2001,1500], 2000)),
    ])
    prof("P267", "user-name standard", [
        _rule("user-name privilege must not exceed 10", P_Q,
              _capq("P267", 1, Q, [0,1,5,9,10,11,14,15,10,7,10,11,2,11,8], 10)),
        _rule("guest-user lifetime day must be at least 7", P_R,
              _floorq("P267", 2, R, [0,1,6,7,8,15,30,7,7,6,7,20,2,8,10], 7)),
        _rule("guest-user lifetime hour must be a multiple of 4", P_S,
              _multq("P267", 3, S, [0,4,8,12,20,1,2,5,16,0,4,23,6,8,12], 4)),
        _rule("guest-user max-login-limit must not exceed 32", P_T,
              _capq("P267", 4, T, [0,5,10,31,32,33,50,64,32,20,32,33,1,33,25], 32)),
    ])
    prof("P268", "mixed relation standard", [
        _rule("the login block-config attempts must be below the login on-failure log every", [P_U, P_V],
              _pairq("P268", 1, PA, PB,
                     [(1,2),(5,5),(10,5),(3,20),(1,65535),(65535,1),(15,15),(7,28),(28,7),(2,3),(100,200),(200,100),(4,4),(1,15),(20,10)])),
        _rule("snmp flowmon alarmhistorysize must be at least 10000", P_W,
              _floorq("P268", 2, W, [1,100,9999,10000,10001,50000,1000000,10000,10000,9999,10000,100000,500,10001,20000], 10000)),
        _rule("snmp notification-log globalageout must be a multiple of 1000", P_X,
              _multq("P268", 3, X, [1000,2000,3000,10000,1000000,1,999,1001,50000,123000,1000,7000,1500,4294967000,9000], 1000)),
        _rule("identity policy no vlan must be exactly 100", P_Y,
              _exactq("P268", 4, Y, [100,1,100,100,99,100,101,4094,100,50,100,1000,100,100,2], 100)),
    ])
    return P


def _rs_profiles_holdout():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P269", "holdout standard", [
        _rule("snmp flash cache interval must be at least 10", P_A,
              _floorq("P269", 1, A, [1,5,9,10,11,30,60,10,10,9,10,45,2,11,20], 10)),
        _rule("login delay must not exceed 5", P_F,
              _capq("P269", 2, F, [1,2,4,5,5,6,10,5,3,7,5,1,8,5,4], 5)),
        _rule("identity policy vlan must be at least 100", P_P,
              _floorq("P269", 3, Pp, [1,10,99,100,101,500,4094,100,100,99,100,1000,5,101,200], 100)),
        _rule("user-name privilege must be a multiple of 5", P_Q,
              _multq("P269", 4, Q, [0,5,10,15,1,2,7,3,5,10,4,15,6,0,5], 5)),
    ])
    prof("P270", "holdout relation standard", [
        _rule("the login password-warning hours must be below the login password-warning minutes", [P_J, P_K],
              _pairq("P270", 1, PC, PD,
                     [(0,30),(5,5),(10,5),(3,20),(0,59),(23,0),(15,15),(7,28),(20,10),(2,3),(12,59),(23,23),(4,4),(0,15),(18,45)])),
        _rule("login password-reuse-interval must be a multiple of 30", P_G,
              _multq("P270", 2, G, [30,60,90,300,360,1,10,29,31,150,30,120,45,365,330], 30)),
        _rule("snmp monitor response must be at least 2000", P_C,
              _floorq("P270", 3, C, [1000,1500,1999,2000,2001,5000,10000,2000,2000,1999,2000,7500,1200,2001,3000], 2000)),
        _rule("identity policy absolute-timer must be exactly 1800", P_M,
              _exactq("P270", 4, M, [1800,1,1800,1800,1799,1800,1801,65535,1800,900,1800,3600,1800,1800,100], 1800)),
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
    if not batch_guard("rs_sliu", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = _rs_records(_rs_profiles85(), "V85-RS", "rs85",
                          "template_instance_v85", facts, revs)
    records, n_dedup = dedupe(records, all_prompts(
        exclude=PARTS / "rs_sliu.jsonl"))
    assert_train_clean(records, "rs_sliu")
    assign_splits(records, quota=24)
    write_part("rs_sliu", records)
    return report("rs_sliu", {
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
    out = _rs_records(_rs_profiles_holdout(), "V85-HRS", "hrs85",
                      "template_instance_v85_holdout", facts, revs)
    for r in out:
        r["split"] = "held_out_v85"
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
PART_NAMES = ("rs_sliu",)


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v85 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v85]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v85 parts")
    train_add = sorted((r for r in all_v85 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v85 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v85_additions.jsonl", train_add),
                        ("dev_v85_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/home/hatch/workspace/goals/small-ai-model-for-networking/hidden_files/v85cov/{out_name}")
        cov_out.parent.mkdir(parents=True, exist_ok=True)
        cmd = [sys.executable, str(HERE / "v3_coverage.py"),
               "--cache", str(V4.COV_CACHE),
               "--files"] + [str(f) for f in files] + \
              ["--out", str(cov_out)]
        subprocess.run(cmd, check=True, capture_output=True,
                       text=True)
        return json.loads(cov_out.read_text())

    base_files = [CORPUS / "train_v3_combined.jsonl"]
    for n in range(4, 85):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before85.json")
    after = coverage(base_files + [CORPUS / "train_v85_additions.jsonl",
                                   CORPUS / "dev_v85_additions.jsonl"],
                     "after85.json")
    addendum = {
        "corpus":  "v85 additions (tranche 83, DEPTH, RS, "
                   "snmp + login + identity + user-name profiles P263-P268 only; "
                   "train/dev only; benchmark v1, corpora v1-v84 "
                   "and holdouts v3-v84 frozen, untouched; no new "
                   "combined file — the v3 combined train remains "
                   "the checkpoint)",
        "generator": "gen_corpus_v85.py",
        "plan": "yang-learn/CORPUS_V85_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V85_LOG.md",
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
        "held_out_v85": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v85.jsonl",
            "overlap":  "zero prompts shared with any v1-v85 "
                        "train/dev file, holdout-v3..v84 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v85_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68248,
            "before_v85_raw": before["covered_strict_count"],
            "before_v85_normalized":
                before["covered_strict_normalized"],
            "with_v85_additions_raw": after["covered_strict_count"],
            "with_v85_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note":  "not computed in this build (same as v4-v84): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "RS verdicts via in-generator declarative "
                      "predicates over pyang facts (v3-v5, v23, "
                      "v25, v27, v29, v31, v33, v44, v46, v62, v64, "
                      "v66, v68, v70, v73, v75, v77, v79, v81, v83 method); every batch independently "
                      "verified by fresh checker code "
                      "(verify_v85_rs.py, verify_v85_holdout.py) "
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
            "Cisco-IOS-XE-track (v78), and the three direct radius-server leaves fail as plain members of their own container (v80), and the five snmp pimstdmib period leaves fail on the Cisco-IOS-XE-multicast:pimstdmib member (v84). Extending the library requires "
            "re-validating all prior verdicts and was NOT done.",
            "VRF_DEF_MUST: static routes under ip/route/vrf "
            "require a full /native/vrf definition subtree to "
            "satisfy a cross-tree must; VRF route variants remain "
            "out of IV/SR/TE scope.",
            "NO_RENDERER: no deterministic CLI renderer exists "
            "for the new families, so PV was skipped for them."]}
    (CORPUS / "manifest_v85_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v85": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "rs_sliu": gen_rs}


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
