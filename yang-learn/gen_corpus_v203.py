#!/usr/bin/env python3
"""Corpus v203 generator — DEPTH tranche 200 (RS, ip-under-Tunnel profiles).

Plan: yang-learn/CORPUS_V203_PLAN.md. Corpus v1–v202 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v203/*.jsonl,
corpus/holdout_v203.jsonl, corpus/train_v203_additions.jsonl,
corpus/dev_v203_additions.jsonl, corpus/manifest_v203_addendum.json.

RS method is v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44/v46/v62/
v64/v66/v68/v70/v73/v75/v77/v79/v81/v83/v85/v87/v89/v91/v94/v96/
v99/v101/v103/v105/v107/v109/v111/v113/v115/v117/v119/v121/v123/v125/v127/v129/v131/v133/v135/v137/v139/v141/v143/v145/v147/v149/v151/v153/v155/v157/v159/v161/v163/v165/v167/v169/v171/v173/v175/v177/v179/v181/v183/v185/v187/v189/v191/v195/v197/v199/v201's, unchanged:
hand-authored deployment profiles (P727–P732 train, P733/P734
holdout) embedded in the prompt; each rule is a declarative
predicate over ip-under-Tunnel leaves whose base facts come ONLY
from pyang (wide load, via gen_corpus_v4.wide_facts / the v202 classes() table). Source modules
are resolved through the transparent-to-full path index with a
src_modules_any fallback (the v45 _src_for pattern). Profile
verdicts are computed by the in-generator predicates and
re-evaluated independently by verify_v203_rs.py /
verify_v203_holdout.py (fresh code that parses the rule text and
tested value(s) back out of each prompt). Holdout-v203 (P733/P734)
is generated BEFORE the train part and its profile ids never
appear in train/dev (asserted). Every profile targets at least
four DISTINCT leaves (the v23 P32 collision lesson). Supply note
(plan §1): the v202 GO set carries 35 range classes, so the 24
train rules use 24 distinct leaves (of 35) with no reuse
anywhere in train; the other 11 range leaves keep their
v202 IV/SR/TE depth only; disclosed in the plan.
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
PARTS = CORPUS / "parts_v203"
HOLDOUT_FILE = CORPUS / "holdout_v203.jsonl"

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v203_" not in p.name and p.name != "holdout_v203.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v203":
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
    """Holdout profiles P733/P734 never appear in train/dev."""
    for r in records:
        blob = r["prompt"] + r["completion"]
        for pid in ("P733", "P734"):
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


# ------------------------------------------------- v202 paths
# The 24 RS-targeted train rule leaves (plan §1), transparent paths
# verbatim from the v202 classes() table (re-derived 2026-12-10:
# 35 classes, 35 range / 0 enumeration, matching the v196 probe
# counts; the other 11 range leaves keep their v202 IV/SR/TE depth
# only, disclosed in the plan).
BASE = "/native/interface/Tunnel/ip"
P_A = BASE + "/igmp/last-member-query-count"
P_B = BASE + "/igmp/last-member-query-interval"
P_C = BASE + "/igmp/query-interval"
P_D = BASE + "/igmp/query-max-response-time"
P_E = BASE + "/igmp/limit-container/limit"
P_F = BASE + "/igmp/proxy-report-interval"
P_G = BASE + "/igmp/querier-timeout"
P_H = BASE + "/igmp/robustness-variable"
P_I = BASE + "/igmp/tcn/query/count"
P_J = BASE + "/igmp/tcn/query/interval"
P_K = BASE + "/igmp/v3-query-max-response-time"
P_L = BASE + "/igmp/version"
P_M = BASE + "/router-ospf/ospf/cost"
P_N = BASE + "/router-ospf/ospf/dead-interval"
P_O = BASE + "/router-ospf/ospf/hello-interval"
P_P = BASE + "/router-ospf/ospf/priority"
P_Q = BASE + "/router-ospf/ospf/delay/normalize/interval"
P_R = BASE + "/router-ospf/ospf/delay/normalize/offset"
P_S = BASE + "/router-ospf/ospf/packet-size"
P_T = BASE + "/router-ospf/ospf/retransmit-interval"
P_U = BASE + "/router-ospf/ospf/multi-area/multi-area-id-cost/cost"
P_V = BASE + "/router-ospf/ospf/multi-area/multi-area-id-delay/delay/normalize/interval"
P_W = BASE + "/router-ospf/ospf/multi-area/multi-area-id-delay/delay/normalize/offset"
P_X = BASE + "/router-ospf/ospf/transmit-delay"

A = "The igmp last-member-query-count"
B = "The igmp last-member-query-interval"
C = "The igmp query-interval"
D = "The igmp query-max-response-time"
E = "The igmp limit"
F = "The igmp proxy-report-interval"
G = "The igmp querier-timeout"
H = "The igmp robustness-variable"
I = "The igmp tcn query count"
J = "The igmp tcn query interval"
K = "The igmp v3-query-max-response-time"
L = "The igmp version"
M = "The ospf cost"
N = "The ospf dead-interval"
O = "The ospf hello-interval"
Pp = "The ospf priority"
Q = "The ospf delay-normalize interval"
R = "The ospf delay-normalize offset"
S = "The ospf packet-size"
T = "The ospf retransmit-interval"
U = "The ospf multi-area cost"
V = "The ospf multi-area delay-normalize interval"
W = "The ospf multi-area delay-normalize offset"
X = "The ospf transmit-delay"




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


def _rs_profiles203():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P727", "igmp query standard", [
        _rule("igmp last-member-query-count must not exceed 5", P_A,
              _capq("P727", 1, A, [1,2,3,4,5,6,7,5,5,6,1,4,6,5,3], 5)),
        _rule("igmp last-member-query-interval must be at least 1000", P_B,
              _floorq("P727", 2, B, [100,500,999,1000,1001,5000,25500,1000,1000,999,1000,10000,200,1001,2000], 1000)),
        _rule("igmp query-interval must be a multiple of 100", P_C,
              _multq("P727", 3, C, [100,200,500,1000,18000,1,99,150,5000,12300,100,700,250,17999,900], 100)),
        _rule("igmp query-max-response-time must be exactly 10", P_D,
              _exactq("P727", 4, D, [10,1,10,10,9,10,11,25,10,5,10,20,10,10,2], 10)),
    ])
    prof("P728", "igmp limit and timeout standard", [
        _rule("igmp limit must not exceed 32000", P_E,
              _capq("P728", 1, E, [1,1000,10000,31999,32000,32001,50000,64000,32000,16000,32000,32001,10,32001,24000], 32000)),
        _rule("igmp proxy-report-interval must be at least 500", P_F,
              _floorq("P728", 2, F, [1,100,499,500,501,1000,18000,500,500,499,500,5000,2,501,750], 500)),
        _rule("igmp querier-timeout must be a multiple of 10", P_G,
              _multq("P728", 3, G, [60,100,150,200,300,61,99,155,250,290,60,120,75,299,180], 10)),
        _rule("igmp robustness-variable must be exactly 3", P_H,
              _exactq("P728", 4, H, [3,1,3,3,2,3,4,7,3,2,3,5,3,3,1], 3)),
    ])
    prof("P729", "igmp tcn and version standard", [
        _rule("igmp tcn query count must not exceed 8", P_I,
              _capq("P729", 1, I, [1,2,5,7,8,9,10,8,8,9,1,6,9,8,4], 8)),
        _rule("igmp tcn query interval must be at least 10", P_J,
              _floorq("P729", 2, J, [1,2,9,10,11,50,255,10,10,9,10,100,3,11,25], 10)),
        _rule("igmp v3-query-max-response-time must be a multiple of 25", P_K,
              _multq("P729", 3, K, [25,50,100,500,3000,1,24,75,1000,1275,25,200,30,3174,900], 25)),
        _rule("igmp version must be exactly 2", P_L,
              _exactq("P729", 4, L, [2,1,2,2,3,2,1,3,2,2,2,3,2,2,1], 2)),
    ])
    prof("P730", "ospf timer standard", [
        _rule("ospf cost must not exceed 10000", P_M,
              _capq("P730", 1, M, [1,100,1000,9999,10000,10001,20000,65535,10000,5000,10000,10001,10,10001,7500], 10000)),
        _rule("ospf dead-interval must be at least 20", P_N,
              _floorq("P730", 2, N, [1,5,19,20,21,40,65535,20,20,19,20,100,2,21,30], 20)),
        _rule("ospf hello-interval must be a multiple of 5", P_O,
              _multq("P730", 3, O, [5,10,25,100,1000,1,4,7,500,995,5,20,6,65534,30], 5)),
        _rule("ospf priority must be exactly 64", P_P,
              _exactq("P730", 4, Pp, [64,0,64,64,63,64,65,255,64,32,64,100,64,64,1], 64)),
    ])
    prof("P731", "ospf delay and packet standard", [
        _rule("ospf delay-normalize interval must not exceed 10000000", P_Q,
              _capq("P731", 1, Q, [1,100,1000,9999999,10000000,10000001,12000000,16777215,10000000,5000000,10000000,10000001,10,10000001,7500000], 10000000)),
        _rule("ospf delay-normalize offset must be at least 1000", P_R,
              _floorq("P731", 2, R, [0,100,999,1000,1001,5000,16777215,1000,1000,999,1000,10000,2,1001,2000], 1000)),
        _rule("ospf packet-size must be a multiple of 16", P_S,
              _multq("P731", 3, S, [576,1024,1600,2048,8192,577,1000,1501,4096,9008,576,2016,1001,9999,5008], 16)),
        _rule("ospf retransmit-interval must be exactly 5", P_T,
              _exactq("P731", 4, T, [5,1,5,5,4,5,6,65535,5,3,5,100,5,5,2], 5)),
    ])
    prof("P732", "ospf multi-area standard", [
        _rule("ospf multi-area cost must not exceed 20000", P_U,
              _capq("P732", 1, U, [1,100,1000,19999,20000,20001,30000,65535,20000,10000,20000,20001,10,20001,15000], 20000)),
        _rule("ospf multi-area delay-normalize interval must be at least 5000", P_V,
              _floorq("P732", 2, V, [1,100,4999,5000,5001,10000,16777215,5000,5000,4999,5000,100000,2,5001,7500], 5000)),
        _rule("ospf multi-area delay-normalize offset must be a multiple of 1000", P_W,
              _multq("P732", 3, W, [0,1000,5000,10000,1000000,1,999,1500,500000,123000,0,7000,2500,16777215,9000], 1000)),
        _rule("ospf transmit-delay must be exactly 1", P_X,
              _exactq("P732", 4, X, [1,2,1,1,2,1,3,65535,1,1,1,100,1,1,2], 1)),
    ])
    return P


def _rs_profiles_holdout():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P733", "holdout standard", [
        _rule("igmp last-member-query-count must be at least 2", P_A,
              _floorq("P733", 1, A, [1,2,3,2,1,4,7,2,2,1,2,5,1,3,2], 2)),
        _rule("igmp querier-timeout must not exceed 240", P_G,
              _capq("P733", 2, G, [60,100,200,239,240,241,280,300,240,180,240,241,70,241,200], 240)),
        _rule("ospf cost must be a multiple of 1000", P_M,
              _multq("P733", 3, M, [1000,2000,5000,10000,60000,1,999,1500,30000,12300,1000,7000,2500,65500,9000], 1000)),
        _rule("igmp version must be exactly 3", P_L,
              _exactq("P733", 4, L, [3,1,3,3,2,3,1,3,3,2,3,1,3,3,2], 3)),
    ])
    prof("P734", "holdout relation standard", [
        _rule("ospf delay-normalize interval must not exceed 8000000", P_Q,
              _capq("P734", 1, Q, [1,100,1000,7999999,8000000,8000001,12000000,16777215,8000000,4000000,8000000,8000001,10,8000001,6000000], 8000000)),
        _rule("ospf packet-size must be at least 1500", P_S,
              _floorq("P734", 2, S, [576,1000,1499,1500,1501,2000,10000,1500,1500,1499,1500,5000,600,1501,3000], 1500)),
        _rule("igmp robustness-variable must be exactly 5", P_H,
              _exactq("P734", 3, H, [5,1,5,5,4,5,6,7,5,2,5,3,5,5,1], 5)),
        _rule("ospf transmit-delay must not exceed 10", P_X,
              _capq("P734", 4, X, [1,2,5,9,10,11,100,65535,10,7,10,11,1,11,8], 10)),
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
    if not batch_guard("rs_tunnelip", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = _rs_records(_rs_profiles203(), "V203-RS", "rs203",
                          "template_instance_v203", facts, revs)
    records, n_dedup = dedupe(records, all_prompts(
        exclude=PARTS / "rs_tunnelip.jsonl"))
    assert_train_clean(records, "rs_tunnelip")
    assign_splits(records, quota=24)
    write_part("rs_tunnelip", records)
    return report("rs_tunnelip", {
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
    out = _rs_records(_rs_profiles_holdout(), "V203-HRS", "hrs203",
                      "template_instance_v203_holdout", facts, revs)
    for r in out:
        r["split"] = "held_out_v203"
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
PART_NAMES = ("rs_tunnelip",)


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v203 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v203]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v203 parts")
    train_add = sorted((r for r in all_v203 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v203 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v203_additions.jsonl", train_add),
                        ("dev_v203_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/home/hatch/workspace/goals/small-ai-model-for-networking/hidden_files/v203cov/{out_name}")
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
    # v92 added no files (probe-stopped tranche); v93-v202 follow
    for n in range(93, 203):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before203.json")
    after = coverage(base_files + [CORPUS / "train_v203_additions.jsonl",
                                   CORPUS / "dev_v203_additions.jsonl"],
                     "after203.json")
    addendum = {
        "corpus":  "v203 additions (tranche 200, DEPTH, RS, "
                   "ip-under-Tunnel profiles P727-P732 only; "
                   "train/dev only; benchmark v1, corpora v1-v202 "
                   "and holdouts v3-v202 frozen, untouched; no new "
                   "combined file — the v3 combined train remains "
                   "the checkpoint)",
        "generator": "gen_corpus_v203.py",
        "plan": "yang-learn/CORPUS_V203_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V203_LOG.md",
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
        "held_out_v203": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v203.jsonl",
            "overlap":  "zero prompts shared with any v1-v203 "
                        "train/dev file, holdout-v3..v202 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v203_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68248,
            "before_v203_raw": before["covered_strict_count"],
            "before_v203_normalized":
                before["covered_strict_normalized"],
            "with_v203_additions_raw": after["covered_strict_count"],
            "with_v203_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note":  "not computed in this build (same as v4-v202): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "RS verdicts via in-generator declarative "
                      "predicates over pyang facts (v3-v5, v23, "
                      "v25, v27, v29, v31, v33, v44, v46, v62, v64, "
                      "v66, v68, v70, v73, v75, v77, v79, v81, v83, v85, v87, v89, v91, v94, v96, v99, v101, v103, v105, v107, v109, v111, v113, v115, v117, v119, v121, v123, v125, v127, v129, v131, v133, v135, v137, v139, v141, v143, v145, v147, v149, v151, v153, v155, v157, v159, v161, v163, v165, v167, v169, v171, v173, v175, v177, v179, v181, v183, v185, v187, v189, v195, v197, v199, v201, v203 method); every batch independently "
                      "verified by fresh checker code "
                      "(verify_v203_rs.py, verify_v203_holdout.py) "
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
            "Cisco-IOS-XE-track (v78), and the three direct radius-server leaves fail as plain members of their own container (v80), and the five snmp pimstdmib period leaves fail on the Cisco-IOS-XE-multicast:pimstdmib member (v84), and all 19 buffers candidates fail (v86), and the four mac classes and two system mmode classes fail (v88), and the 83 smaller-subtree classes fail (v90), and the v92 probe found "
            "the whole /native/ip + /native/ipv6 trees NO-GO "
            "(195 classes, RawMemberError), and the four ospfv3 "
            "multi-area-id-cost classes reject leaf-omitted "
            "SR/TE states (v95/v106/v116/v126/v136/v146/v156/v166), and the isis authentication-lan "
            "mode/options class rejects SR/TE after-states "
            "(v97; repeated in v108/v118/v128/v138/v148/v158/v168/v178/v190), and the 81 NO-GO "
            "Tunnel classes of the v196 probe were "
            "excluded at plan time (the 10 ip ones via NO_GO in v202). Extending the library requires "
            "re-validating all prior verdicts and was NOT done.",
            "VRF_DEF_MUST: static routes under ip/route/vrf "
            "require a full /native/vrf definition subtree to "
            "satisfy a cross-tree must; VRF route variants remain "
            "out of IV/SR/TE scope.",
            "NO_RENDERER: no deterministic CLI renderer exists "
            "for the new families, so PV was skipped for them."]}
    (CORPUS / "manifest_v203_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v203": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "rs_tunnelip": gen_rs}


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
