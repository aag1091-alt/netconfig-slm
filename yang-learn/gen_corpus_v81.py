#!/usr/bin/env python3
"""Corpus v81 generator — DEPTH tranche 79 (RS, radius-server +
ldap + access-session profiles).

Plan: yang-learn/CORPUS_V81_PLAN.md. Corpus v1–v80 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v81/*.jsonl,
corpus/holdout_v81.jsonl, corpus/train_v81_additions.jsonl,
corpus/dev_v81_additions.jsonl, corpus/manifest_v81_addendum.json.

RS method is v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44/v46/v62/
v64/v66/v68/v70/v73/v75/v77/v79's, unchanged: hand-authored
deployment profiles (P247–P252 train, P253/P254 holdout) embedded
in the prompt; each rule is a declarative predicate over
radius-server/ldap/access-session leaves whose base facts come
ONLY from pyang (wide load, via gen_corpus_v4.wide_facts). Source
modules are resolved through the transparent-to-full path index
with a src_modules_any fallback (the v45 _src_for pattern).
Profile verdicts are computed by the in-generator predicates and
re-evaluated independently by verify_v81_rs.py /
verify_v81_holdout.py (fresh code that parses the rule text and
tested value(s) back out of each prompt). Holdout-v81 (P253/P254)
is generated BEFORE the train part and its profile ids never
appear in train/dev (asserted). Every profile targets at least
four DISTINCT leaves (the v23 P32 collision lesson). Supply note
(plan S1): the v80 GO set carries 24 range classes for 32 rule
slots, so the train profiles cover all 24 (train globally
leaf-disjoint) and the holdout profiles re-predicate 9 of those
leaves with different predicates, thresholds and question values
(the v23 holdout precedent); disclosed in the plan.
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
PARTS = CORPUS / "parts_v81"
HOLDOUT_FILE = CORPUS / "holdout_v81.jsonl"

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v81_" not in p.name and p.name != "holdout_v81.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v81":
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
    """Holdout profiles P253/P254 never appear in train/dev."""
    for r in records:
        blob = r["prompt"] + r["completion"]
        for pid in ("P253", "P254"):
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


# ------------------------------------------------- radius-server/ldap/access-session paths
# The 24 v80 §1 range classes (plan §1), transparent paths verbatim
# from CORPUS_V80_PLAN.md §1. v81 profiles target all 24 in train.
P_A = "/native/radius-server/cache/expiry-time/expiry"
P_B = "/native/radius-server/dead-criteria/time"
P_C = "/native/radius-server/dead-criteria/tries"
P_D = "/native/radius-server/dscp/acct"
P_E = "/native/radius-server/dscp/auth"
P_F = "/native/radius-server/host/acct-port"
P_G = "/native/radius-server/host/auth-port"
P_H = "/native/radius-server/host/retransmit"
P_I = "/native/radius-server/host/timeout"
P_J = "/native/radius-server/load-balance/method/least-outstanding/batch-size"
P_K = "/native/ldap/server-ordered/server/deadtime"
P_L = "/native/ldap/server-ordered/server/timeout/retransmit"
P_M = "/native/ldap/server-ordered/server/transport/port"
P_N = "/native/ldap/server/deadtime"
P_O = "/native/ldap/server/timeout/retransmit"
P_P = "/native/ldap/server/transport/port"
P_Q = "/native/access-session/acl/ack-timer"
P_R = "/native/access-session/cache/limit"
P_S = "/native/access-session/event-logging/enable/session-limit/event-limit"
P_T = "/native/access-session/event-logging/enable/session-limit/value"
P_U = "/native/access-session/interface-template/sticky/timer"
P_V = "/native/access-session/limit/profiles/profile/data-limit/value"
P_W = "/native/access-session/limit/profiles/profile/max-limit/value"
P_X = "/native/access-session/limit/profiles/profile/voice-limit/value"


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


A = "The radius-server cache expiry-time expiry"
B = "The radius-server dead-criteria time"
C = "The radius-server dead-criteria tries"
D = "The radius-server dscp acct"
E = "The radius-server dscp auth"
F = "The radius-server host acct-port"
G = "The radius-server host auth-port"
H = "The radius-server host retransmit"
I = "The radius-server host timeout"
J = "The radius-server load-balance batch-size"
K = "The ldap server-ordered deadtime"
L = "The ldap server-ordered timeout retransmit"
M = "The ldap server-ordered transport port"
N = "The ldap server deadtime"
O = "The ldap server timeout retransmit"
Pp = "The ldap server transport port"
Q = "The access-session acl ack-timer"
R = "The access-session cache limit"
S = "The access-session event-logging session-limit event-limit"
T = "The access-session session-limit value"
U = "The access-session interface-template sticky timer"
V = "The access-session data-limit value"
W = "The access-session max-limit value"
X = "The access-session voice-limit value"
PA = "radius-server host acct-port value"
PB = "radius-server host auth-port value"


def _rs_profiles81():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P247", "radius-server standard", [
        _rule("radius-server cache expiry-time expiry must not exceed 86400", P_A,
              _capq("P247", 1, A, [0,100,3600,86399,86400,86401,100000,2147483647,86400,43200,86400,90000,1,86401,60000], 86400)),
        _rule("radius-server dead-criteria time must be at least 30", P_B,
              _floorq("P247", 2, B, [1,10,29,30,31,60,90,120,30,30,29,30,45,2,75], 30)),
        _rule("radius-server dead-criteria tries must be a multiple of 5", P_C,
              _multq("P247", 3, C, [5,10,25,50,100,1,3,7,95,55,5,20,13,100,40], 5)),
        _rule("radius-server dscp acct must be exactly 46", P_D,
              _exactq("P247", 4, D, [46,1,46,46,45,46,47,63,46,32,46,16,46,46,2], 46)),
    ])
    prof("P248", "radius-server host standard", [
        _rule("radius-server host acct-port must not exceed 50000", P_F,
              _capq("P248", 1, F, [0,100,1024,49999,50000,50001,60000,65535,50000,25000,50000,55000,1,50001,40000], 50000)),
        _rule("radius-server host auth-port must be at least 1024", P_G,
              _floorq("P248", 2, G, [0,100,1023,1024,1025,5000,10000,65535,1024,1024,1023,1024,50000,1,8000], 1024)),
        _rule("radius-server host retransmit must be a multiple of 5", P_H,
              _multq("P248", 3, H, [5,10,25,50,100,1,3,7,95,55,5,20,13,100,40], 5)),
        _rule("radius-server host timeout must be exactly 500", P_I,
              _exactq("P248", 4, I, [500,1,500,500,499,500,501,1000,500,250,500,750,500,500,2], 500)),
    ])
    prof("P249", "radius-server load and ldap ordered standard", [
        _rule("radius-server dscp auth must not exceed 32", P_E,
              _capq("P249", 1, E, [1,8,16,31,32,33,48,63,32,24,32,40,2,33,20], 32)),
        _rule("radius-server load-balance batch-size must be at least 100", P_J,
              _floorq("P249", 2, J, [1,50,99,100,101,500,1000,2147483647,100,100,99,100,2500,2,750], 100)),
        _rule("ldap server-ordered deadtime must be a multiple of 60", P_K,
              _multq("P249", 3, K, [60,120,300,600,1440,1,59,61,900,1200,60,240,90,1440,660], 60)),
        _rule("ldap server-ordered timeout retransmit must be exactly 1000", P_L,
              _exactq("P249", 4, L, [1000,1,1000,1000,999,1000,1001,65535,1000,500,1000,2000,1000,1000,2], 1000)),
    ])
    prof("P250", "ldap standard", [
        _rule("ldap server-ordered transport port must not exceed 50000", P_M,
              _capq("P250", 1, M, [1,100,1024,49999,50000,50001,60000,65535,50000,25000,50000,55000,2,50001,40000], 50000)),
        _rule("ldap server deadtime must be at least 60", P_N,
              _floorq("P250", 2, N, [1,30,59,60,61,300,720,1440,60,60,59,60,900,2,450], 60)),
        _rule("ldap server timeout retransmit must be a multiple of 10", P_O,
              _multq("P250", 3, O, [10,100,500,1000,65530,1,9,11,5000,10000,10,300,15,65535,1000], 10)),
        _rule("ldap server transport port must be exactly 636", P_P,
              _exactq("P250", 4, Pp, [636,1,636,636,635,636,637,65535,636,389,636,1024,636,636,2], 636)),
    ])
    prof("P251", "access-session standard", [
        _rule("access-session acl ack-timer must not exceed 200", P_Q,
              _capq("P251", 1, Q, [20,50,100,199,200,201,250,300,200,150,200,220,21,201,175], 200)),
        _rule("access-session cache limit must be at least 1000", P_R,
              _floorq("P251", 2, R, [0,100,999,1000,1001,5000,10000,24000,1000,1000,999,1000,12000,1,8000], 1000)),
        _rule("access-session event-logging session-limit event-limit must be a multiple of 10", P_S,
              _multq("P251", 3, S, [10,20,50,100,200,1,3,7,150,90,10,40,13,200,60], 10)),
        _rule("access-session session-limit value must be exactly 1000", P_T,
              _exactq("P251", 4, T, [1000,1,1000,1000,999,1000,1001,4000,1000,500,1000,2000,1000,1000,2], 1000)),
    ])
    prof("P252", "access-session limits standard", [
        _rule("access-session interface-template sticky timer must not exceed 3600", P_U,
              _capq("P252", 1, U, [1,100,1000,3599,3600,3601,10000,65535,3600,1800,3600,7200,3600,3600,60], 3600)),
        _rule("access-session data-limit value must be at least 1000", P_V,
              _floorq("P252", 2, V, [0,100,999,1000,1001,5000,10000,65535,1000,1000,999,1000,50000,1,8000], 1000)),
        _rule("access-session max-limit value must be a multiple of 100", P_W,
              _multq("P252", 3, W, [100,200,500,1000,65000,1,99,101,5000,10000,100,300,150,65500,1000], 100)),
        _rule("access-session voice-limit value must be exactly 10000", P_X,
              _exactq("P252", 4, X, [10000,0,10000,10000,9999,10000,10001,65535,10000,5000,10000,20000,10000,10000,1], 10000)),
    ])
    return P


def _rs_profiles_holdout():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P253", "radius-server holdout standard", [
        _rule("radius-server cache expiry-time expiry must be at least 3600", P_A,
              _floorq("P253", 1, A, [0,100,3599,3600,3601,7200,86400,2147483647,3600,3600,3599,3600,10000,1,5000], 3600)),
        _rule("radius-server host timeout must not exceed 250", P_I,
              _capq("P253", 2, I, [1,50,100,249,250,251,500,1000,250,125,250,300,2,251,200], 250)),
        _rule("radius-server host retransmit must be a multiple of 10", P_H,
              _multq("P253", 3, H, [10,20,50,90,100,1,3,7,95,55,10,40,13,100,60], 10)),
        _rule("the radius-server host acct-port must be below the radius-server host auth-port", [P_F, P_G],
              _pairq("P253", 4, PA, PB,
                     [(0,1813),(1813,1813),(2000,1000),(100,200),(0,1),(65534,65535),(65535,0),(500,5000),(1000,1000),(150,300),(6000,3000),(250,400),(400,250),(1,65535),(333,334)])),
    ])
    prof("P254", "ldap and access-session holdout standard", [
        _rule("ldap server-ordered transport port must be at least 1024", P_M,
              _floorq("P254", 1, M, [1,100,1023,1024,1025,5000,10000,65535,1024,1024,1023,1024,50000,2,8000], 1024)),
        _rule("access-session cache limit must not exceed 12000", P_R,
              _capq("P254", 2, R, [0,100,1000,11999,12000,12001,20000,24000,12000,6000,12000,15000,1,12001,9000], 12000)),
        _rule("access-session interface-template sticky timer must be a multiple of 100", P_U,
              _multq("P254", 3, U, [100,300,700,2000,60000,1,50,150,4000,9000,100,800,250,65500,5000], 100)),
        _rule("ldap server transport port must be exactly 389", P_P,
              _exactq("P254", 4, Pp, [389,1,389,389,388,389,390,65535,389,636,389,1024,389,389,2], 389)),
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
    if not batch_guard("rs_rla", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = _rs_records(_rs_profiles81(), "V81-RS", "rs81",
                          "template_instance_v81", facts, revs)
    records, n_dedup = dedupe(records, all_prompts(
        exclude=PARTS / "rs_rla.jsonl"))
    assert_train_clean(records, "rs_rla")
    assign_splits(records, quota=24)
    write_part("rs_rla", records)
    return report("rs_rla", {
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
    out = _rs_records(_rs_profiles_holdout(), "V81-HRS", "hrs81",
                      "template_instance_v81_holdout", facts, revs)
    for r in out:
        r["split"] = "held_out_v81"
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
PART_NAMES = ("rs_rla",)


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v81 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v81]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v81 parts")
    train_add = sorted((r for r in all_v81 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v81 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v81_additions.jsonl", train_add),
                        ("dev_v81_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/tmp/v81cov/{out_name}")
        cov_out.parent.mkdir(parents=True, exist_ok=True)
        cmd = [sys.executable, str(HERE / "v3_coverage.py"),
               "--cache", str(V4.COV_CACHE),
               "--files"] + [str(f) for f in files] + \
              ["--out", str(cov_out)]
        subprocess.run(cmd, check=True, capture_output=True,
                       text=True)
        return json.loads(cov_out.read_text())

    base_files = [CORPUS / "train_v3_combined.jsonl"]
    for n in range(4, 81):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before81.json")
    after = coverage(base_files + [CORPUS / "train_v81_additions.jsonl",
                                   CORPUS / "dev_v81_additions.jsonl"],
                     "after81.json")
    addendum = {
        "corpus":  "v81 additions (tranche 79, DEPTH, RS, "
                   "radius-server + ldap + access-session profiles P247-P252 only; "
                   "train/dev only; benchmark v1, corpora v1-v80 "
                   "and holdouts v3-v80 frozen, untouched; no new "
                   "combined file — the v3 combined train remains "
                   "the checkpoint)",
        "generator": "gen_corpus_v81.py",
        "plan": "yang-learn/CORPUS_V81_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V81_LOG.md",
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
        "held_out_v81": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v81.jsonl",
            "overlap":  "zero prompts shared with any v1-v81 "
                        "train/dev file, holdout-v3..v80 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v81_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68248,
            "before_v81_raw": before["covered_strict_count"],
            "before_v81_normalized":
                before["covered_strict_normalized"],
            "with_v81_additions_raw": after["covered_strict_count"],
            "with_v81_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note":  "not computed in this build (same as v4-v80): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "RS verdicts via in-generator declarative "
                      "predicates over pyang facts (v3-v5, v23, "
                      "v25, v27, v29, v31, v33, v44, v46, v62, v64, "
                      "v66, v68, v70, v73, v75, v77, v79 method); every batch independently "
                      "verified by fresh checker code "
                      "(verify_v81_rs.py, verify_v81_holdout.py) "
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
            "Cisco-IOS-XE-track (v78), and the three direct radius-server leaves fail as plain members of their own container (v80). Extending the library requires "
            "re-validating all prior verdicts and was NOT done.",
            "VRF_DEF_MUST: static routes under ip/route/vrf "
            "require a full /native/vrf definition subtree to "
            "satisfy a cross-tree must; VRF route variants remain "
            "out of IV/SR/TE scope.",
            "NO_RENDERER: no deterministic CLI renderer exists "
            "for the new families, so PV was skipped for them."]}
    (CORPUS / "manifest_v81_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v81": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "rs_rla": gen_rs}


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
