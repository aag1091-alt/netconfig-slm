#!/usr/bin/env python3
"""Corpus v75 generator — DEPTH tranche 73 (RS, radius + tacacs
profiles).

Plan: yang-learn/CORPUS_V75_PLAN.md. Corpus v1–v74 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v75/*.jsonl,
corpus/holdout_v75.jsonl, corpus/train_v75_additions.jsonl,
corpus/dev_v75_additions.jsonl, corpus/manifest_v75_addendum.json.

RS method is v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44/v46/v62/
v64/v66/v68/v70/v73's, unchanged: hand-authored deployment profiles
(P223–P228 train, P229/P230 holdout) embedded in the prompt; each
rule is a declarative predicate over radius/tacacs leaves whose
base facts come ONLY from pyang (wide load, via
gen_corpus_v4.wide_facts). Source modules are resolved through
the transparent→full path index with a src_modules_any fallback
(the v45 _src_for pattern). Profile verdicts are computed by the
in-generator predicates and re-evaluated independently by
verify_v75_rs.py / verify_v75_holdout.py (fresh code that parses
the rule text and tested value(s) back out of each prompt).
Holdout-v75 (P229/P230) is generated BEFORE the train part and
its profile ids never appear in train/dev (asserted). Every
profile targets at least four DISTINCT leaves (the v23 P32
collision lesson). Supply note (plan §1): the v74 GO set carries
22 range classes for 32 rule slots, so leaves are leaf-disjoint
WITHIN every profile and reused across profiles only with a
different predicate (disclosed in the plan); all 22 range leaves
are covered at least once in train.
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
PARTS = CORPUS / "parts_v75"
HOLDOUT_FILE = CORPUS / "holdout_v75.jsonl"

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v75_" not in p.name and p.name != "holdout_v75.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v75":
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
    """Holdout profiles P229/P230 never appear in train/dev."""
    for r in records:
        blob = r["prompt"] + r["completion"]
        for pid in ("P229", "P230"):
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


# ------------------------------------------------- radius/tacacs paths
# The 22 v74 §1 range classes (plan §1), transparent paths verbatim
# from CORPUS_V74_PLAN.md §1.
P_A = "/native/radius/server/address/acct-port"
P_B = "/native/radius/server/address/auth-port"
P_C = "/native/radius/server/retransmit"
P_D = "/native/radius/server/timeout"
P_E = "/native/radius/server/backoff/exponential/backoff-retry"
P_F = "/native/radius/server/backoff/exponential/max-delay"
P_G = "/native/radius/server/dscp/acct"
P_H = "/native/radius/server/dscp/auth"
P_I = "/native/radius/server/tls-dtls-type/dtls/idletimeout"
P_J = "/native/radius/server/tls-dtls-type/dtls/port"
P_K = "/native/radius/server/tls-dtls-type/tls/idletimeout"
P_L = "/native/radius/server/tls-dtls-type/tls/port"
P_M = "/native/tacacs/server/port"
P_N = "/native/tacacs/server/timeout"
P_O = "/native/tacacs/server-ordered/server/port"
P_P = "/native/tacacs/server-ordered/server/timeout"
P_Q = "/native/tacacs/server-ordered/server/security-protocol/tls/connection-timeout"
P_R = "/native/tacacs/server-ordered/server/security-protocol/tls/idle-timeout"
P_S = "/native/tacacs/server-ordered/server/security-protocol/tls/port"
P_T = "/native/tacacs/server-ordered/server/security-protocol/tls/retries"
P_U = "/native/radius/server/automate-tester/idle-time-config"
P_V = "/native/radius/server/tls/port"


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


A = "The radius server address acct-port"
B = "The radius server address auth-port"
C = "The radius server retransmit count"
D = "The radius server timeout"
E = "The radius server backoff retry count"
F = "The radius server backoff max-delay"
G = "The radius server dscp acct value"
H = "The radius server dscp auth value"
I = "The radius server dtls idle timeout"
J = "The radius server dtls port"
K = "The radius server tls idle timeout"
L = "The radius server tls-dtls tls port"
M = "The tacacs server port"
N = "The tacacs server timeout"
O = "The tacacs ordered server port"
Pp = "The tacacs ordered server timeout"
Q = "The tacacs tls connection-timeout"
R = "The tacacs tls idle-timeout"
S = "The tacacs tls port"
T = "The tacacs tls retries"
U = "The radius server idle-time-config value"
V = "The radius server tls port"
PA = "radius server address acct-port value"
PB = "radius server address auth-port value"
QA = "tacacs ordered server timeout value"
QB = "tacacs server timeout value"


def _rs_profiles75():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P223", "radius server standard", [
        _rule("radius server address acct-port must not exceed 1813", P_A,
              _capq("P223", 1, A, [0,1,100,1000,1812,1813,1814,2000,10000,65534,1813,500,1813,3000,42], 1813)),
        _rule("radius server address auth-port must be at least 1645", P_B,
              _floorq("P223", 2, B, [0,1,100,1000,1644,1645,1646,2000,10000,65534,1645,1645,1644,5000,999], 1645)),
        _rule("radius server retransmit must be a multiple of 5", P_C,
              _multq("P223", 3, C, [0,5,10,15,20,25,50,100,1,3,7,99,5,10,45], 5)),
        _rule("radius server timeout must be exactly 5", P_D,
              _exactq("P223", 4, D, [5,1,5,5,4,5,6,1000,5,2,5,10,5,5,3], 5)),
    ])
    prof("P224", "radius backoff and dscp standard", [
        _rule("radius server backoff retry count must not exceed 10", P_E,
              _capq("P224", 1, E, [1,2,5,9,10,11,25,50,10,10,11,10,3,20,7], 10)),
        _rule("radius server backoff max-delay must be at least 30", P_F,
              _floorq("P224", 2, F, [1,5,10,29,30,31,60,120,30,30,29,30,90,2,45], 30)),
        _rule("radius server dscp acct must be a multiple of 8", P_G,
              _multq("P224", 3, G, [8,16,24,32,40,48,56,1,7,9,63,8,16,33,48], 8)),
        _rule("radius server dscp auth must be exactly 46", P_H,
              _exactq("P224", 4, H, [46,1,46,46,45,46,47,63,46,23,46,32,46,46,10], 46)),
    ])
    prof("P225", "radius tls standard", [
        _rule("radius server dtls idle timeout must not exceed 3600", P_I,
              _capq("P225", 1, I, [60,100,1000,3599,3600,3601,7200,86400,3600,1800,3600,4000,61,3601,2700], 3600)),
        _rule("radius server dtls port must be at least 2083", P_J,
              _floorq("P225", 2, J, [1,100,1000,2082,2083,2084,5000,65535,2083,2083,2082,2083,10000,10,3000], 2083)),
        _rule("radius server tls idle timeout must be a multiple of 60", P_K,
              _multq("P225", 3, K, [60,120,600,3600,86400,61,119,121,1800,7200,60,300,90,86400,600], 60)),
        _rule("radius server tls-dtls tls port must be exactly 2083", P_L,
              _exactq("P225", 4, L, [2083,1,2083,2083,2082,2083,2084,65535,2083,1000,2083,5000,2083,2083,100], 2083)),
    ])
    prof("P226", "tacacs server standard", [
        _rule("tacacs server port must not exceed 49", P_M,
              _capq("P226", 1, M, [1,10,20,48,49,50,100,65535,49,49,50,49,1000,2,25], 49)),
        _rule("tacacs server timeout must be at least 5", P_N,
              _floorq("P226", 2, N, [1,2,3,4,5,6,10,1000,5,5,4,5,100,1,50], 5)),
        _rule("tacacs ordered server port must be a multiple of 7", P_O,
              _multq("P226", 3, O, [7,14,49,700,7000,1,6,8,490,4900,7,77,100,65535,350], 7)),
        _rule("tacacs ordered server timeout must be exactly 10", P_P,
              _exactq("P226", 4, Pp, [10,1,10,10,9,10,11,1000,10,5,10,20,10,10,2], 10)),
    ])
    prof("P227", "tacacs tls standard", [
        _rule("tacacs tls connection-timeout must not exceed 30", P_Q,
              _capq("P227", 1, Q, [1,5,10,29,30,31,60,65535,30,30,31,30,15,100,20], 30)),
        _rule("tacacs tls idle-timeout must be at least 120", P_R,
              _floorq("P227", 2, R, [60,61,100,119,120,121,300,600,120,120,119,120,240,60,180], 120)),
        _rule("tacacs tls port must be a multiple of 100", P_S,
              _multq("P227", 3, S, [100,200,1000,10000,65500,1,99,101,443,5000,100,60000,700,12345,100], 100)),
        _rule("tacacs tls retries must be exactly 3", P_T,
              _exactq("P227", 4, T, [3,1,3,3,2,3,4,65535,3,5,3,10,3,3,100], 3)),
    ])
    prof("P228", "radius and tacacs relation standard", [
        _rule("the radius server address acct-port must be below the radius server address auth-port", [P_A, P_B],
              _pairq("P228", 1, PA, PB,
                     [(1,1000),(1000,1000),(500,100),(100,900),(65534,65534),(1000,1001),(1001,1000),(0,65534),(2000,5000),(5000,2000),(300,3000),(3000,300),(250,350),(60000,1000),(4000,4001)])),
        _rule("radius server idle-time-config must not exceed 10000", P_U,
              _capq("P228", 2, U, [1,100,1000,9999,10000,10001,20000,35791,10000,5000,10000,15000,2,10001,7500], 10000)),
        _rule("radius server tls port must be at least 443", P_V,
              _floorq("P228", 3, V, [1,10,100,442,443,444,1000,65535,443,443,442,443,5000,2,8080], 443)),
        _rule("tacacs tls retries must be a multiple of 5", P_T,
              _multq("P228", 4, T, [5,10,25,100,1000,1,2,3,7,99,5,50,12345,65535,500], 5)),
    ])
    return P


def _rs_profiles_holdout():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P229", "radius holdout standard", [
        _rule("radius server backoff retry count must be at least 5", P_E,
              _floorq("P229", 1, E, [1,3,4,5,7,12,30,50,5,5,4,5,22,2,18], 5)),
        _rule("radius server retransmit must not exceed 20", P_C,
              _capq("P229", 2, C, [0,1,5,19,20,21,50,100,20,20,21,20,10,2,33], 20)),
        _rule("radius server dtls idle timeout must be a multiple of 300", P_I,
              _multq("P229", 3, I, [300,600,3000,3600,86400,61,299,301,1500,7500,300,900,100,86400,6000], 300)),
        _rule("tacacs server port must be exactly 49", P_M,
              _exactq("P229", 4, M, [49,1,49,49,48,49,50,65535,49,25,49,100,49,49,10], 49)),
    ])
    prof("P230", "tacacs holdout standard", [
        _rule("the tacacs ordered server timeout must be below the tacacs server timeout", [P_P, P_N],
              _pairq("P230", 1, QA, QB,
                     [(1,100),(100,100),(50,10),(10,90),(1000,1000),(100,101),(101,100),(1,1000),(200,500),(500,200),(30,300),(300,30),(25,35),(900,100),(400,401)])),
        _rule("radius server tls idle timeout must be at least 600", P_K,
              _floorq("P230", 2, K, [60,100,300,599,600,601,3600,86400,600,600,599,600,7200,61,1800], 600)),
        _rule("tacacs tls connection-timeout must be a multiple of 10", P_Q,
              _multq("P230", 3, Q, [10,20,100,1000,65530,1,9,11,443,5000,10,60000,700,12345,100], 10)),
        _rule("radius server dtls port must not exceed 10000", P_J,
              _capq("P230", 4, J, [1,100,1000,9999,10000,10001,20000,65535,10000,5000,10000,15000,2,10001,7500], 10000)),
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
    if not batch_guard("rs_radtac", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = _rs_records(_rs_profiles75(), "V75-RS", "rs75",
                          "template_instance_v75", facts, revs)
    records, n_dedup = dedupe(records, all_prompts(
        exclude=PARTS / "rs_radtac.jsonl"))
    assert_train_clean(records, "rs_radtac")
    assign_splits(records, quota=24)
    write_part("rs_radtac", records)
    return report("rs_radtac", {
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
    out = _rs_records(_rs_profiles_holdout(), "V75-HRS", "hrs75",
                      "template_instance_v75_holdout", facts, revs)
    for r in out:
        r["split"] = "held_out_v75"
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
PART_NAMES = ("rs_radtac",)


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v75 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v75]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v75 parts")
    train_add = sorted((r for r in all_v75 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v75 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v75_additions.jsonl", train_add),
                        ("dev_v75_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/tmp/v75cov/{out_name}")
        cov_out.parent.mkdir(parents=True, exist_ok=True)
        cmd = [sys.executable, str(HERE / "v3_coverage.py"),
               "--cache", str(V4.COV_CACHE),
               "--files"] + [str(f) for f in files] + \
              ["--out", str(cov_out)]
        subprocess.run(cmd, check=True, capture_output=True,
                       text=True)
        return json.loads(cov_out.read_text())

    base_files = [CORPUS / "train_v3_combined.jsonl"]
    for n in range(4, 75):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before75.json")
    after = coverage(base_files + [CORPUS / "train_v75_additions.jsonl",
                                   CORPUS / "dev_v75_additions.jsonl"],
                     "after75.json")
    addendum = {
        "corpus":  "v75 additions (tranche 73, DEPTH, RS, "
                   "radius + tacacs profiles P223-P228 only; "
                   "train/dev only; benchmark v1, corpora v1-v74 "
                   "and holdouts v3-v74 frozen, untouched; no new "
                   "combined file — the v3 combined train remains "
                   "the checkpoint)",
        "generator": "gen_corpus_v75.py",
        "plan": "yang-learn/CORPUS_V75_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V75_LOG.md",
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
        "held_out_v75": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v75.jsonl",
            "overlap":  "zero prompts shared with any v1-v75 "
                        "train/dev file, holdout-v3..v74 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v75_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68248,
            "before_v75_raw": before["covered_strict_count"],
            "before_v75_normalized":
                before["covered_strict_normalized"],
            "with_v75_additions_raw": after["covered_strict_count"],
            "with_v75_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note":  "not computed in this build (same as v4-v74): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "RS verdicts via in-generator declarative "
                      "predicates over pyang facts (v3-v5, v23, "
                      "v25, v27, v29, v31, v33, v44, v46, v62, v64, "
                      "v66, v68, v70, v73 method); every batch independently "
                      "verified by fresh checker code "
                      "(verify_v75_rs.py, verify_v75_holdout.py) "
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
            "(probed 2026-12-04 in v61/v65). Extending the library requires "
            "re-validating all prior verdicts and was NOT done.",
            "VRF_DEF_MUST: static routes under ip/route/vrf "
            "require a full /native/vrf definition subtree to "
            "satisfy a cross-tree must; VRF route variants remain "
            "out of IV/SR/TE scope.",
            "NO_RENDERER: no deterministic CLI renderer exists "
            "for the new families, so PV was skipped for them."]}
    (CORPUS / "manifest_v75_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v75": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "rs_radtac": gen_rs}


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
