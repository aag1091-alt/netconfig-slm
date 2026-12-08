#!/usr/bin/env python3
"""Corpus v147 generator — DEPTH tranche 144 (RS, ospfv3-under-FourHundredGigE profiles).

Plan: yang-learn/CORPUS_V147_PLAN.md. Corpus v1–v146 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v147/*.jsonl,
corpus/holdout_v147.jsonl, corpus/train_v147_additions.jsonl,
corpus/dev_v147_additions.jsonl, corpus/manifest_v147_addendum.json.

RS method is v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44/v46/v62/
v64/v66/v68/v70/v73/v75/v77/v79/v81/v83/v85/v87/v89/v91/v94/v96/
v99/v101/v103/v105/v107/v109/v111/v113/v115/v117/v119/v121/v123/v125/v127/v129/v131/v133/v135/v137/v139/v141/v143/v145's, unchanged:
hand-authored deployment profiles (P503–P508 train, P509/P510
holdout) embedded in the prompt; each rule is a declarative
predicate over ospfv3-under-FourHundredGigE leaves whose base facts come ONLY
from pyang (wide load, via gen_corpus_v4.wide_facts / the v146 classes() table). Source modules
are resolved through the transparent-to-full path index with a
src_modules_any fallback (the v45 _src_for pattern). Profile
verdicts are computed by the in-generator predicates and
re-evaluated independently by verify_v147_rs.py /
verify_v147_holdout.py (fresh code that parses the rule text and
tested value(s) back out of each prompt). Holdout-v147 (P509/P510)
is generated BEFORE the train part and its profile ids never
appear in train/dev (asserted). Every profile targets at least
four DISTINCT leaves (the v23 P32 collision lesson). Supply note
(plan §1): the v146 GO set carries 99 range classes, so the 24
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
PARTS = CORPUS / "parts_v147"
HOLDOUT_FILE = CORPUS / "holdout_v147.jsonl"

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v147_" not in p.name and p.name != "holdout_v147.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v147":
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
    """Holdout profiles P509/P510 never appear in train/dev."""
    for r in records:
        blob = r["prompt"] + r["completion"]
        for pid in ("P509", "P510"):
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


# ------------------------------------------------- v146 paths
# The 24 train rule leaves (plan §1), transparent paths verbatim
# from the v146 classes() table (re-verified 2026-12-07).
P_A = "/native/interface/FourHundredGigE/ospfv3/cost-config/dynamic/default"
P_B = "/native/interface/FourHundredGigE/ospfv3/cost-config/dynamic/hysteresis/percent"
P_C = "/native/interface/FourHundredGigE/ospfv3/cost-config/value"
P_D = "/native/interface/FourHundredGigE/ospfv3/cost/value"
P_E = "/native/interface/FourHundredGigE/ospfv3/dead-interval"
P_F = "/native/interface/FourHundredGigE/ospfv3/hello-interval"
P_G = "/native/interface/FourHundredGigE/ospfv3/priority"
P_H = "/native/interface/FourHundredGigE/ospfv3/retransmit-interval"
P_I = "/native/interface/FourHundredGigE/ospfv3/process-id/cost-config/dynamic/hysteresis/threshold"
P_J = "/native/interface/FourHundredGigE/ospfv3/process-id/cost-config/value"
P_K = "/native/interface/FourHundredGigE/ospfv3/process-id/cost/dynamic/weight/latency/value"
P_L = "/native/interface/FourHundredGigE/ospfv3/process-id/dead-interval"
P_M = "/native/interface/FourHundredGigE/ospfv3/process-id/ipv4/cost/value"
P_N = "/native/interface/FourHundredGigE/ospfv3/process-id/ipv4/hello-interval"
P_O = "/native/interface/FourHundredGigE/ospfv3/process-id/ipv4/packet-size"
P_P = "/native/interface/FourHundredGigE/ospfv3/process-id/ipv4/priority"
P_Q = "/native/interface/FourHundredGigE/ospfv3/process-id/ipv6/cost-config/dynamic/default"
P_R = "/native/interface/FourHundredGigE/ospfv3/process-id/ipv6/multi-area/cost"
P_S = "/native/interface/FourHundredGigE/ospfv3/process-id/ipv6/packet-size"
P_T = "/native/interface/FourHundredGigE/ospfv3/process-id/ipv6/transmit-delay"
P_U = "/native/interface/FourHundredGigE/ospfv3/process-id/manet/peering/link-metrics-config/link-metrics-value"
P_V = "/native/interface/FourHundredGigE/ospfv3/process-id/multi-area/cost"
P_W = "/native/interface/FourHundredGigE/ospfv3/process-id/packet-size"
P_X = "/native/interface/FourHundredGigE/ospfv3/process-id/priority"

A = "The ospfv3 cost-config dynamic default"
B = "The ospfv3 cost-config hysteresis percent"
C = "The ospfv3 cost-config value"
D = "The ospfv3 cost value"
E = "The ospfv3 dead-interval"
F = "The ospfv3 hello-interval"
G = "The ospfv3 priority"
H = "The ospfv3 retransmit-interval"
I = "The process ospfv3 cost-config hysteresis threshold"
J = "The process ospfv3 cost-config value"
K = "The process ospfv3 latency weight"
L = "The process ospfv3 dead-interval"
M = "The ipv4 ospfv3 cost value"
N = "The ipv4 ospfv3 hello-interval"
O = "The ipv4 ospfv3 packet-size"
Pp = "The ipv4 ospfv3 priority"
Q = "The ipv6 ospfv3 cost-config dynamic default"
R = "The ipv6 ospfv3 multi-area cost"
S = "The ipv6 ospfv3 packet-size"
T = "The ipv6 ospfv3 transmit-delay"
U = "The process ospfv3 link-metrics value"
V = "The process ospfv3 multi-area cost"
W = "The process ospfv3 packet-size"
X = "The process ospfv3 priority"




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


def _rs_profiles147():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P503", "ospfv3 cost-config standard", [
        _rule("ospfv3 cost-config dynamic default must not exceed 32768", P_A,
              _capq("P503", 1, A, [0,100,1000,32767,32768,32769,40000,65535,32768,16000,32768,32769,10,32769,20000], 32768)),
        _rule("ospfv3 cost-config hysteresis percent must be at least 10", P_B,
              _floorq("P503", 2, B, [1,5,9,10,11,50,100,10,10,9,10,75,2,11,25], 10)),
        _rule("ospfv3 cost-config value must be a multiple of 1000", P_C,
              _multq("P503", 3, C, [1000,2000,5000,10000,60000,1,999,1500,20000,12300,1000,7000,2500,65000,9000], 1000)),
        _rule("ospfv3 cost value must be exactly 100", P_D,
              _exactq("P503", 4, D, [100,1,100,100,99,100,101,65535,100,50,100,200,100,100,2], 100)),
    ])
    prof("P504", "ospfv3 timers and priority standard", [
        _rule("ospfv3 dead-interval must not exceed 3600", P_E,
              _capq("P504", 1, E, [1,100,1000,3599,3600,3601,5000,65535,3600,1800,3600,3601,10,3601,2000], 3600)),
        _rule("ospfv3 hello-interval must be at least 10", P_F,
              _floorq("P504", 2, F, [1,5,9,10,11,30,65535,10,10,9,10,60,2,11,20], 10)),
        _rule("ospfv3 priority must be a multiple of 10", P_G,
              _multq("P504", 3, G, [0,10,20,50,250,1,9,15,100,230,0,70,25,255,90], 10)),
        _rule("ospfv3 retransmit-interval must be exactly 5", P_H,
              _exactq("P504", 4, H, [5,1,5,5,4,5,6,65535,5,3,5,10,5,5,2], 5)),
    ])
    prof("P505", "process ospfv3 cost standard", [
        _rule("process ospfv3 cost-config hysteresis threshold must not exceed 10000", P_I,
              _capq("P505", 1, I, [0,100,1000,9999,10000,10001,20000,65535,10000,5000,10000,10001,10,10001,7500], 10000)),
        _rule("process ospfv3 cost-config value must be at least 1000", P_J,
              _floorq("P505", 2, J, [1,100,999,1000,1001,5000,65535,1000,1000,999,1000,10000,2,1001,2000], 1000)),
        _rule("process ospfv3 latency weight must be a multiple of 5", P_K,
              _multq("P505", 3, K, [0,5,10,25,100,1,4,7,50,95,0,20,3,99,30], 5)),
        _rule("process ospfv3 dead-interval must be exactly 40", P_L,
              _exactq("P505", 4, L, [40,1,40,40,39,40,41,65535,40,20,40,80,40,40,2], 40)),
    ])
    prof("P506", "ipv4 ospfv3 process standard", [
        _rule("ipv4 ospfv3 cost value must not exceed 10000", P_M,
              _capq("P506", 1, M, [1,100,1000,9999,10000,10001,20000,65535,10000,5000,10000,10001,10,10001,7500], 10000)),
        _rule("ipv4 ospfv3 hello-interval must be at least 5", P_N,
              _floorq("P506", 2, N, [1,2,4,5,6,10,65535,5,5,4,5,30,1,6,15], 5)),
        _rule("ipv4 ospfv3 packet-size must be a multiple of 100", P_O,
              _multq("P506", 3, O, [600,1000,2000,5000,10000,576,999,1234,3000,7500,600,700,650,9900,900], 100)),
        _rule("ipv4 ospfv3 priority must be exactly 1", P_P,
              _exactq("P506", 4, Pp, [1,0,1,1,2,1,255,1,10,1,100,1,1,1,3], 1)),
    ])
    prof("P507", "ipv6 ospfv3 process standard", [
        _rule("ipv6 ospfv3 cost-config dynamic default must not exceed 32768", P_Q,
              _capq("P507", 1, Q, [0,100,1000,32767,32768,32769,40000,65535,32768,16000,32768,32769,10,32769,20000], 32768)),
        _rule("ipv6 ospfv3 multi-area cost must be at least 500", P_R,
              _floorq("P507", 2, R, [1,100,499,500,501,1000,65535,500,500,499,500,5000,2,501,750], 500)),
        _rule("ipv6 ospfv3 packet-size must not exceed 9000", P_S,
              _capq("P507", 3, S, [576,1000,5000,8999,9000,9001,10000,9000,9000,9001,600,6000,9001,8000,9500], 9000)),
        _rule("ipv6 ospfv3 transmit-delay must be a multiple of 5", P_T,
              _multq("P507", 4, T, [5,10,25,100,1000,1,4,7,500,1235,5,20,3,65535,90], 5)),
    ])
    prof("P508", "process ospfv3 manet and packet standard", [
        _rule("process ospfv3 link-metrics value must not exceed 60000", P_U,
              _capq("P508", 1, U, [0,100,1000,59999,60000,60001,65535,60000,60000,60001,10,30000,60001,45000,50000], 60000)),
        _rule("process ospfv3 multi-area cost must be at least 100", P_V,
              _floorq("P508", 2, V, [1,50,99,100,101,1000,65535,100,100,99,100,500,2,101,250], 100)),
        _rule("process ospfv3 packet-size must be a multiple of 200", P_W,
              _multq("P508", 3, W, [600,1000,2000,5000,10000,576,999,1234,3000,7600,600,700,650,9800,900], 200)),
        _rule("process ospfv3 priority must be exactly 10", P_X,
              _exactq("P508", 4, X, [10,0,10,10,9,10,11,255,10,5,10,20,10,10,1], 10)),
    ])
    return P


def _rs_profiles_holdout():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P509", "holdout standard", [
        _rule("ospfv3 cost-config dynamic default must be at least 1000", P_A,
              _floorq("P509", 1, A, [0,100,999,1000,1001,5000,65535,1000,1000,999,1000,10000,1,1001,2000], 1000)),
        _rule("ospfv3 hello-interval must be exactly 30", P_F,
              _exactq("P509", 2, F, [30,1,30,30,29,30,31,65535,30,10,30,60,30,30,2], 30)),
        _rule("ipv4 ospfv3 packet-size must not exceed 8000", P_O,
              _capq("P509", 3, O, [576,1000,5000,7999,8000,8001,10000,8000,8000,8001,600,6000,8001,7000,9500], 8000)),
        _rule("ospfv3 priority must be a multiple of 5", P_G,
              _multq("P509", 4, G, [0,5,10,25,250,1,4,7,100,255,0,20,3,254,90], 5)),
    ])
    prof("P510", "holdout relation standard", [
        _rule("ipv4 ospfv3 cost value must not exceed 20000", P_M,
              _capq("P510", 1, M, [1,100,1000,19999,20000,20001,40000,65535,20000,10000,20000,20001,10,20001,15000], 20000)),
        _rule("ipv6 ospfv3 packet-size must be at least 1500", P_S,
              _floorq("P510", 2, S, [576,1000,1499,1500,1501,5000,10000,1500,1500,1499,1500,9000,577,1501,2000], 1500)),
        _rule("process ospfv3 link-metrics value must be exactly 1000", P_U,
              _exactq("P510", 3, U, [1000,0,1000,1000,999,1000,1001,65535,1000,500,1000,2000,1000,1000,1], 1000)),
        _rule("process ospfv3 priority must not exceed 100", P_X,
              _capq("P510", 4, X, [0,10,50,99,100,101,200,255,100,75,100,101,1,101,80], 100)),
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
    if not batch_guard("rs_400ospf", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = _rs_records(_rs_profiles147(), "V147-RS", "rs147",
                          "template_instance_v147", facts, revs)
    records, n_dedup = dedupe(records, all_prompts(
        exclude=PARTS / "rs_400ospf.jsonl"))
    assert_train_clean(records, "rs_400ospf")
    assign_splits(records, quota=24)
    write_part("rs_400ospf", records)
    return report("rs_400ospf", {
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
    out = _rs_records(_rs_profiles_holdout(), "V147-HRS", "hrs147",
                      "template_instance_v147_holdout", facts, revs)
    for r in out:
        r["split"] = "held_out_v147"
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
PART_NAMES = ("rs_400ospf",)


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v147 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v147]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v147 parts")
    train_add = sorted((r for r in all_v147 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v147 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v147_additions.jsonl", train_add),
                        ("dev_v147_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/home/hatch/workspace/goals/small-ai-model-for-networking/hidden_files/v147cov/{out_name}")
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
    # v92 added no files (probe-stopped tranche); v93-v146 follow
    for n in (93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115, 116, 117, 118, 119, 120, 121, 122, 123, 124, 125, 126, 127, 128, 129, 130, 131, 132, 133, 134, 135, 136, 137, 138, 139, 140, 141, 142, 143, 144, 145, 146):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before147.json")
    after = coverage(base_files + [CORPUS / "train_v147_additions.jsonl",
                                   CORPUS / "dev_v147_additions.jsonl"],
                     "after147.json")
    addendum = {
        "corpus":  "v147 additions (tranche 144, DEPTH, RS, "
                   "ospfv3-under-FourHundredGigE profiles P503-P508 only; "
                   "train/dev only; benchmark v1, corpora v1-v146 "
                   "and holdouts v3-v146 frozen, untouched; no new "
                   "combined file — the v3 combined train remains "
                   "the checkpoint)",
        "generator": "gen_corpus_v147.py",
        "plan": "yang-learn/CORPUS_V147_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V147_LOG.md",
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
        "held_out_v147": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v147.jsonl",
            "overlap":  "zero prompts shared with any v1-v147 "
                        "train/dev file, holdout-v3..v146 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v147_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68248,
            "before_v147_raw": before["covered_strict_count"],
            "before_v147_normalized":
                before["covered_strict_normalized"],
            "with_v147_additions_raw": after["covered_strict_count"],
            "with_v147_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note":  "not computed in this build (same as v4-v146): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "RS verdicts via in-generator declarative "
                      "predicates over pyang facts (v3-v5, v23, "
                      "v25, v27, v29, v31, v33, v44, v46, v62, v64, "
                      "v66, v68, v70, v73, v75, v77, v79, v81, v83, v85, v87, v89, v91, v94, v96, v99, v101, v103, v105, v107, v109, v111, v113, v115, v117, v119, v121, v123, v125, v127, v129, v131, v133, v135, v137, v139, v141, v143, v145 method); every batch independently "
                      "verified by fresh checker code "
                      "(verify_v147_rs.py, verify_v147_holdout.py) "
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
            "Cisco-IOS-XE-track (v78), and the three direct radius-server leaves fail as plain members of their own container (v80), and the five snmp pimstdmib period leaves fail on the Cisco-IOS-XE-multicast:pimstdmib member (v84), and all 19 buffers candidates fail (v86), and the four mac classes and two system mmode classes fail (v88), and the 83 smaller-subtree classes fail (v90), and the whole /native/ip + /native/ipv6 trees fail (v92), and the 61 NO-GO FourHundredGigE classes of the v144 probe fail, and the four ospfv3 multi-area-id-cost classes reject leaf-omitted SR/TE states (v95/v106/v116/v126/v136/v146). Extending the library requires "
            "re-validating all prior verdicts and was NOT done.",
            "VRF_DEF_MUST: static routes under ip/route/vrf "
            "require a full /native/vrf definition subtree to "
            "satisfy a cross-tree must; VRF route variants remain "
            "out of IV/SR/TE scope.",
            "NO_RENDERER: no deterministic CLI renderer exists "
            "for the new families, so PV was skipped for them."]}
    (CORPUS / "manifest_v147_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v147": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "rs_400ospf": gen_rs}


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
