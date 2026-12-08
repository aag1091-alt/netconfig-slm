#!/usr/bin/env python3
"""Corpus v141 generator — DEPTH tranche 138 (RS, ip-under-TwoHundredGigE profiles).

Plan: yang-learn/CORPUS_V141_PLAN.md. Corpus v1–v140 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v141/*.jsonl,
corpus/holdout_v141.jsonl, corpus/train_v141_additions.jsonl,
corpus/dev_v141_additions.jsonl, corpus/manifest_v141_addendum.json.

RS method is v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44/v46/v62/
v64/v66/v68/v70/v73/v75/v77/v79/v81/v83/v85/v87/v89/v91/v94/v96/
v99/v101/v103/v105/v107/v109/v111/v113/v115/v117/v119/v121/v123/v125/v127/v129/v131/v133/v135/v137/v139's, unchanged:
hand-authored deployment profiles (P479–P484 train, P485/P486
holdout) embedded in the prompt; each rule is a declarative
predicate over ip-under-TwoHundredGigE leaves whose base facts come ONLY
from pyang (wide load, via gen_corpus_v4.wide_facts / the v140 classes() table). Source modules
are resolved through the transparent-to-full path index with a
src_modules_any fallback (the v45 _src_for pattern). Profile
verdicts are computed by the in-generator predicates and
re-evaluated independently by verify_v141_rs.py /
verify_v141_holdout.py (fresh code that parses the rule text and
tested value(s) back out of each prompt). Holdout-v141 (P485/P486)
is generated BEFORE the train part and its profile ids never
appear in train/dev (asserted). Every profile targets at least
four DISTINCT leaves (the v23 P32 collision lesson). Supply note
(plan §1): the v140 GO set carries 35 range classes, so the 24
train rules use 24 distinct leaves with no reuse anywhere in
train; disclosed in the plan.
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
PARTS = CORPUS / "parts_v141"
HOLDOUT_FILE = CORPUS / "holdout_v141.jsonl"

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v141_" not in p.name and p.name != "holdout_v141.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v141":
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
    """Holdout profiles P485/P486 never appear in train/dev."""
    for r in records:
        blob = r["prompt"] + r["completion"]
        for pid in ("P485", "P486"):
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


# ------------------------------------------------- v140 paths
# The 24 train rule leaves (plan §1), transparent paths verbatim
# from the v140 classes() table (re-derived 2026-12-07: 35 classes,
# 35 range / 0 enumeration, matching the v140 §1 probe counts).
GI = "/native/interface/TwoHundredGigE/ip"
OG = GI + "/router-ospf/ospf"
P_A = GI + "/igmp/helper-address/udl/CEM-ACR"
P_B = GI + "/igmp/helper-address/udl/Loopback"
P_C = GI + "/igmp/mroute-proxy/CEM-ACR"
P_D = GI + "/igmp/mroute-proxy/Loopback"
P_E = GI + "/igmp/last-member-query-count"
P_F = GI + "/igmp/last-member-query-interval"
P_G = GI + "/igmp/querier-timeout"
P_H = GI + "/igmp/query-interval"
P_I = GI + "/igmp/limit-container/limit"
P_J = GI + "/igmp/proxy-report-interval"
P_K = GI + "/igmp/query-max-response-time"
P_L = GI + "/igmp/robustness-variable"
P_M = OG + "/authentication-key/auth-type"
P_N = OG + "/cost"
P_O = OG + "/dead-interval"
P_P = OG + "/hello-interval"
P_Q = OG + "/priority"
P_R = OG + "/retransmit-interval"
P_S = OG + "/transmit-delay"
P_T = OG + "/resync-timeout"
P_U = OG + "/delay/normalize/interval"
P_V = OG + "/delay/normalize/offset"
P_W = OG + "/packet-size"
P_X = OG + "/ttl-security/hops"

A = "The igmp helper-address CEM-ACR"
B = "The igmp helper-address Loopback"
C = "The igmp mroute-proxy CEM-ACR"
D = "The igmp mroute-proxy Loopback"
E = "The igmp last-member-query-count"
F = "The igmp last-member-query-interval"
G = "The igmp querier-timeout"
H = "The igmp query-interval"
I = "The igmp limit"
J = "The igmp proxy-report-interval"
K = "The igmp query-max-response-time"
L = "The igmp robustness-variable"
M = "The ospf authentication type"
N = "The ospf cost"
O = "The ospf dead-interval"
Pp = "The ospf hello-interval"
Q = "The ospf priority"
R = "The ospf retransmit-interval"
S = "The ospf transmit-delay"
T = "The ospf resync-timeout"
U = "The ospf delay-normalize interval"
V = "The ospf delay-normalize offset"
W = "The ospf packet-size"
X = "The ospf ttl-security hops"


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


def _rs_profiles141():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P479", "igmp helper and mroute standard", [
        _rule("igmp helper-address CEM-ACR must not exceed 200", P_A,
              _capq("P479", 1, A, [0,10,100,199,200,201,250,255,200,150,200,201,5,201,175], 200)),
        _rule("igmp helper-address Loopback must be at least 1000000", P_B,
              _floorq("P479", 2, B, [0,1000,999999,1000000,1000001,5000000,2147483647,1000000,1000000,999999,1000000,10000000,2,1000001,2000000], 1000000)),
        _rule("igmp mroute-proxy CEM-ACR must be a multiple of 5", P_C,
              _multq("P479", 3, C, [5,10,25,100,250,1,4,7,200,230,5,20,3,254,90], 5)),
        _rule("igmp mroute-proxy Loopback must be exactly 1000000000", P_D,
              _exactq("P479", 4, D, [1000000000,1,1000000000,1000000000,999999999,1000000000,1000000001,2147483647,1000000000,500000000,1000000000,2000000000,1000000000,1000000000,2], 1000000000)),
    ])
    prof("P480", "igmp query timing standard", [
        _rule("igmp last-member-query-count must not exceed 5", P_E,
              _capq("P480", 1, E, [1,2,3,4,5,6,7,5,5,6,5,4,1,6,3], 5)),
        _rule("igmp last-member-query-interval must be at least 1000", P_F,
              _floorq("P480", 2, F, [100,200,999,1000,1001,5000,25500,1000,1000,999,1000,10000,101,1001,2000], 1000)),
        _rule("igmp querier-timeout must be a multiple of 10", P_G,
              _multq("P480", 3, G, [60,100,200,300,250,61,99,123,180,230,60,120,77,299,90], 10)),
        _rule("igmp query-interval must be exactly 9000", P_H,
              _exactq("P480", 4, H, [9000,1,9000,9000,8999,9000,9001,18000,9000,4500,9000,12000,9000,9000,2], 9000)),
    ])
    prof("P481", "igmp limits standard", [
        _rule("igmp limit must not exceed 32000", P_I,
              _capq("P481", 1, I, [1,100,1000,31999,32000,32001,50000,64000,32000,16000,32000,32001,10,32001,20000], 32000)),
        _rule("igmp proxy-report-interval must be at least 100", P_J,
              _floorq("P481", 2, J, [1,10,99,100,101,1000,18000,100,100,99,100,5000,2,101,500], 100)),
        _rule("igmp query-max-response-time must be a multiple of 5", P_K,
              _multq("P481", 3, K, [5,10,15,20,25,1,4,7,25,20,5,15,3,24,10], 5)),
        _rule("igmp robustness-variable must be exactly 4", P_L,
              _exactq("P481", 4, L, [4,1,4,4,3,4,5,7,4,2,4,6,4,4,1], 4)),
    ])
    prof("P482", "ospf basic standard", [
        _rule("ospf authentication type must not exceed 5", P_M,
              _capq("P482", 1, M, [0,1,2,4,5,6,7,5,5,6,5,3,0,6,4], 5)),
        _rule("ospf cost must be at least 100", P_N,
              _floorq("P482", 2, N, [1,10,99,100,101,1000,65535,100,100,99,100,5000,2,101,500], 100)),
        _rule("ospf dead-interval must be a multiple of 10", P_O,
              _multq("P482", 3, O, [10,100,1000,10000,65530,1,99,123,1000,5000,10,200,77,65534,900], 10)),
        _rule("ospf hello-interval must be exactly 1000", P_P,
              _exactq("P482", 4, Pp, [1000,1,1000,1000,999,1000,1001,65535,1000,500,1000,2000,1000,1000,2], 1000)),
    ])
    prof("P483", "ospf timers and priority standard", [
        _rule("ospf priority must not exceed 200", P_Q,
              _capq("P483", 1, Q, [0,10,100,199,200,201,250,255,200,150,200,201,5,201,175], 200)),
        _rule("ospf retransmit-interval must be at least 100", P_R,
              _floorq("P483", 2, R, [1,10,99,100,101,1000,65535,100,100,99,100,5000,2,101,500], 100)),
        _rule("ospf transmit-delay must be a multiple of 5", P_S,
              _multq("P483", 3, S, [5,100,1000,10000,65535,1,99,123,1000,5005,5,200,77,65534,900], 5)),
        _rule("ospf resync-timeout must be exactly 5000", P_T,
              _exactq("P483", 4, T, [5000,1,5000,5000,4999,5000,5001,65535,5000,2500,5000,10000,5000,5000,2], 5000)),
    ])
    prof("P484", "ospf delay and packet standard", [
        _rule("ospf delay-normalize interval must not exceed 10000000", P_U,
              _capq("P484", 1, U, [1,100,1000,9999999,10000000,10000001,12000000,16777215,10000000,5000000,10000000,10000001,10,10000001,7500000], 10000000)),
        _rule("ospf delay-normalize offset must be at least 1000", P_V,
              _floorq("P484", 2, V, [0,100,999,1000,1001,5000,16777215,1000,1000,999,1000,10000,2,1001,2000], 1000)),
        _rule("ospf packet-size must be a multiple of 8", P_W,
              _multq("P484", 3, W, [576,1000,2000,5000,10000,577,999,1234,8000,9992,576,1600,624,9999,9000], 8)),
        _rule("ospf ttl-security hops must be exactly 100", P_X,
              _exactq("P484", 4, X, [100,1,100,100,99,100,101,254,100,50,100,200,100,100,2], 100)),
    ])
    return P


def _rs_profiles_holdout():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P485", "holdout standard", [
        _rule("igmp helper-address CEM-ACR must be at least 50", P_A,
              _floorq("P485", 1, A, [0,10,49,50,51,100,255,50,50,49,50,200,1,51,75], 50)),
        _rule("ospf cost must not exceed 10000", P_N,
              _capq("P485", 2, N, [1,100,1000,9999,10000,10001,20000,65535,10000,5000,10000,10001,10,10001,7500], 10000)),
        _rule("igmp limit must be a multiple of 1000", P_I,
              _multq("P485", 3, I, [1000,2000,5000,32000,64000,1,999,1500,30000,12300,1000,7000,2500,63999,9000], 1000)),
        _rule("igmp last-member-query-count must be exactly 3", P_E,
              _exactq("P485", 4, E, [3,1,3,3,2,3,4,7,3,5,3,6,3,3,1], 3)),
    ])
    prof("P486", "holdout relation standard", [
        _rule("ospf delay-normalize interval must not exceed 8000000", P_U,
              _capq("P486", 1, U, [1,100,1000,7999999,8000000,8000001,12000000,16777215,8000000,4000000,8000000,8000001,10,8000001,6000000], 8000000)),
        _rule("igmp query-interval must be at least 100", P_H,
              _floorq("P486", 2, H, [1,10,99,100,101,1000,18000,100,100,99,100,5000,2,101,500], 100)),
        _rule("ospf packet-size must be exactly 1500", P_W,
              _exactq("P486", 3, W, [1500,576,1500,1500,1499,1500,1501,10000,1500,1000,1500,2000,1500,1500,577], 1500)),
        _rule("ospf priority must not exceed 100", P_Q,
              _capq("P486", 4, Q, [0,10,50,99,100,101,120,255,100,75,100,101,1,101,80], 100)),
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
    if not batch_guard("rs_200ip", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = _rs_records(_rs_profiles141(), "V141-RS", "rs141",
                          "template_instance_v141", facts, revs)
    records, n_dedup = dedupe(records, all_prompts(
        exclude=PARTS / "rs_200ip.jsonl"))
    assert_train_clean(records, "rs_200ip")
    assign_splits(records, quota=24)
    write_part("rs_200ip", records)
    return report("rs_200ip", {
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
    out = _rs_records(_rs_profiles_holdout(), "V141-HRS", "hrs141",
                      "template_instance_v141_holdout", facts, revs)
    for r in out:
        r["split"] = "held_out_v141"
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
PART_NAMES = ("rs_200ip",)


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v141 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v141]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v141 parts")
    train_add = sorted((r for r in all_v141 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v141 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v141_additions.jsonl", train_add),
                        ("dev_v141_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/home/hatch/workspace/goals/small-ai-model-for-networking/hidden_files/v141cov/{out_name}")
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
    # v92 added no files (probe-stopped tranche); v93-v140 follow
    for n in (93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115, 116, 117, 118, 119, 120, 121, 122, 123, 124, 125, 126, 127, 128, 129, 130, 131, 132, 133, 134, 135, 136, 137, 138, 139, 140):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before141.json")
    after = coverage(base_files + [CORPUS / "train_v141_additions.jsonl",
                                   CORPUS / "dev_v141_additions.jsonl"],
                     "after141.json")
    addendum = {
        "corpus":  "v141 additions (tranche 138, DEPTH, RS, "
                   "ip-under-TwoHundredGigE profiles P479-P484 only; "
                   "train/dev only; benchmark v1, corpora v1-v140 "
                   "and holdouts v3-v140 frozen, untouched; no new "
                   "combined file — the v3 combined train remains "
                   "the checkpoint)",
        "generator": "gen_corpus_v141.py",
        "plan": "yang-learn/CORPUS_V141_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V141_LOG.md",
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
        "held_out_v141": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v141.jsonl",
            "overlap":  "zero prompts shared with any v1-v141 "
                        "train/dev file, holdout-v3..v140 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v141_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68248,
            "before_v141_raw": before["covered_strict_count"],
            "before_v141_normalized":
                before["covered_strict_normalized"],
            "with_v141_additions_raw": after["covered_strict_count"],
            "with_v141_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note":  "not computed in this build (same as v4-v140): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "RS verdicts via in-generator declarative "
                      "predicates over pyang facts (v3-v5, v23, "
                      "v25, v27, v29, v31, v33, v44, v46, v62, v64, "
                      "v66, v68, v70, v73, v75, v77, v79, v81, v83, v85, v87, v89, v91, v94, v96, v99, v101, v103, v105, v107, v109, v111, v113, v115, v117, v119, v121, v123, v125, v127, v129, v131, v133, v135, v137, v139 method); every batch independently "
                      "verified by fresh checker code "
                      "(verify_v141_rs.py, verify_v141_holdout.py) "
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
            "Cisco-IOS-XE-ip and Cisco-IOS-XE-umbrella and for "
            "Cisco-IOS-XE-mdns-gateway (v76) and for "
            "Cisco-IOS-XE-track (v78), and the v92 probe found "
            "the whole /native/ip + /native/ipv6 trees NO-GO "
            "(195 classes, RawMemberError), and the four ospfv3 "
            "multi-area-id-cost classes reject leaf-omitted "
            "SR/TE states (v95/v106/v116/v126/v136), and the isis authentication-lan "
            "mode/options class rejects SR/TE after-states "
            "(v97; repeated in v108/v118/v128/v138), and the 61 NO-GO "
            "TwoHundredGigE classes of the v134 probe were "
            "excluded at plan time. Extending the library requires "
            "re-validating all prior verdicts and was NOT done.",
            "VRF_DEF_MUST: static routes under ip/route/vrf "
            "require a full /native/vrf definition subtree to "
            "satisfy a cross-tree must; VRF route variants remain "
            "out of IV/SR/TE scope.",
            "NO_RENDERER: no deterministic CLI renderer exists "
            "for the new families, so PV was skipped for them."]}
    (CORPUS / "manifest_v141_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v141": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "rs_200ip": gen_rs}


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
