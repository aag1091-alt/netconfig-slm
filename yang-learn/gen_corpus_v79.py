#!/usr/bin/env python3
"""Corpus v79 generator — DEPTH tranche 77 (RS, domain +
hw-module + redundancy profiles).

Plan: yang-learn/CORPUS_V79_PLAN.md. Corpus v1–v78 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v79/*.jsonl,
corpus/holdout_v79.jsonl, corpus/train_v79_additions.jsonl,
corpus/dev_v79_additions.jsonl, corpus/manifest_v79_addendum.json.

RS method is v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44/v46/v62/
v64/v66/v68/v70/v73/v75/v77's, unchanged: hand-authored deployment profiles
(P239–P244 train, P245/P246 holdout) embedded in the prompt; each
rule is a declarative predicate over domain/hw-module/redundancy leaves whose
base facts come ONLY from pyang (wide load, via
gen_corpus_v4.wide_facts). Source modules are resolved through
the transparent→full path index with a src_modules_any fallback
(the v45 _src_for pattern). Profile verdicts are computed by the
in-generator predicates and re-evaluated independently by
verify_v79_rs.py / verify_v79_holdout.py (fresh code that parses
the rule text and tested value(s) back out of each prompt).
Holdout-v79 (P245/P246) is generated BEFORE the train part and
its profile ids never appear in train/dev (asserted). Every
profile targets at least four DISTINCT leaves (the v23 P32
collision lesson). Supply note (plan §1): the v78 GO set carries
38 range classes for 32 rule slots, so the profiles cover 33 of
them (train globally leaf-disjoint; holdout touches 9 further
leaves); the 5 uncovered leaves are disclosed in the plan.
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
PARTS = CORPUS / "parts_v79"
HOLDOUT_FILE = CORPUS / "holdout_v79.jsonl"

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v79_" not in p.name and p.name != "holdout_v79.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v79":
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
    """Holdout profiles P245/P246 never appear in train/dev."""
    for r in records:
        blob = r["prompt"] + r["completion"]
        for pid in ("P245", "P246"):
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


# ------------------------------------------------- domain/hw-module/redundancy paths
# The 38 v78 §1 range classes (plan §1), transparent paths verbatim
# from CORPUS_V78_PLAN.md §1. v79 profiles target 33 of them.
P_A = "/native/domain/vrf/border/advanced/monitor-cache-percent"
P_B = "/native/domain/vrf/master/advanced/byte-loss-threshold"
P_C = "/native/domain/vrf/master/advanced/packet-loss-threshold"
P_D = "/native/domain/vrf/master/advanced/minimum-mask-length"
P_E = "/native/domain/vrf/master/advanced/smart-probes/destination-port"
P_F = "/native/domain/vrf/master/advanced/smart-probes/source-port"
P_G = "/native/domain/vrf/master/advanced/tcp/mc-port"
P_H = "/native/domain/vrf/master/advanced/syslog/tca-time-min"
P_I = "/native/hw-module/breakout-cnfg/module/module-number"
P_J = "/native/hw-module/breakout-cnfg/module/port/port-number"
P_K = "/native/hw-module/breakout/port-number"
P_L = "/native/hw-module/slot/port-group/single-port-group/port-group-value"
P_M = "/native/hw-module/switch/switch-number"
P_N = "/native/hw-module/breakout-cnfg/module/port/switch/switch-number"
P_O = "/native/hw-module/switch/breakout/port"
P_P = "/native/hw-module/switch/slot/port-group/single-port-group/port-group-value"
P_Q = "/native/redundancy/application/redundancy/dampening"
P_R = "/native/redundancy/application/redundancy/group/priority/value"
P_S = "/native/redundancy/application/redundancy/group/track-enable"
P_T = "/native/redundancy/notification-timer"
P_U = "/native/redundancy/application/redundancy/group/timers/delay"
P_V = "/native/redundancy/application/redundancy/protocol/timers/hellotime/hellotime-config/hellotime-value"
P_W = "/native/redundancy/application/redundancy/protocol/timers/hellotime/msec/msec-value"
P_X = "/native/redundancy/timer/rpso"
P_Y = "/native/domain/vrf/master/advanced/channel-unreachable-timer"
P_Z = "/native/domain/vrf/master/advanced/threshold-variance"
P_AA = "/native/hw-module/breakout-cnfg/range/start-endport/start-port"
P_AB = "/native/hw-module/breakout-cnfg/range/start-endport/end-port"
P_AC = "/native/domain/vrf/master/transit"
P_AD = "/native/redundancy/application/redundancy/group/vpn"
P_AE = "/native/redundancy/main-cpu/standby/initialization/delay/second"
P_AF = "/native/redundancy/application/redundancy/group/tloc-change/increase-preference"
P_AG = "/native/redundancy/application/redundancy/protocol/id"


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


A = "The domain monitor-cache-percent"
B = "The domain byte-loss-threshold"
C = "The domain packet-loss-threshold"
D = "The domain minimum-mask-length"
E = "The domain smart-probes destination-port"
F = "The domain smart-probes source-port"
G = "The domain tcp mc-port"
H = "The domain syslog tca-time-min"
I = "The hw-module breakout module-number"
J = "The hw-module breakout module port-number"
K = "The hw-module breakout port-number"
L = "The hw-module slot port-group-value"
M = "The hw-module switch-number"
N = "The hw-module breakout module switch-number"
O = "The hw-module switch breakout port"
Pp = "The hw-module switch slot port-group-value"
Q = "The redundancy dampening"
R = "The redundancy group priority value"
S = "The redundancy group track-enable"
T = "The redundancy notification-timer"
U = "The redundancy group timers delay"
V = "The redundancy protocol hellotime value"
W = "The redundancy protocol hellotime msec value"
X = "The redundancy rpso timer"
Y = "The domain channel-unreachable-timer"
Z = "The domain threshold-variance"
AC = "The domain transit"
AD = "The redundancy group vpn"
AE = "The redundancy standby initialization delay seconds"
AF = "The redundancy group tloc-change increase-preference"
AG = "The redundancy protocol id"
PA = "hw-module breakout range start-port value"
PB = "hw-module breakout range end-port value"


def _rs_profiles79():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P239", "domain standard", [
        _rule("domain monitor-cache-percent must not exceed 80", P_A,
              _capq("P239", 1, A, [1,10,50,79,80,81,90,100,80,40,80,95,2,81,60], 80)),
        _rule("domain byte-loss-threshold must be at least 100", P_B,
              _floorq("P239", 2, B, [0,50,99,100,101,500,1000,5600,100,100,99,100,2500,1,750], 100)),
        _rule("domain packet-loss-threshold must be a multiple of 5", P_C,
              _multq("P239", 3, C, [5,10,25,50,100,1,3,7,95,55,5,20,13,100,40], 5)),
        _rule("domain minimum-mask-length must be exactly 24", P_D,
              _exactq("P239", 4, D, [24,1,24,24,23,24,25,32,24,12,24,16,24,24,2], 24)),
    ])
    prof("P240", "domain ports standard", [
        _rule("domain smart-probes destination-port must not exceed 50000", P_E,
              _capq("P240", 1, E, [1,100,1024,49999,50000,50001,60000,65535,50000,25000,50000,55000,2,50001,40000], 50000)),
        _rule("domain smart-probes source-port must be at least 1024", P_F,
              _floorq("P240", 2, F, [1,100,1023,1024,1025,5000,10000,65535,1024,1024,1023,1024,50000,2,8000], 1024)),
        _rule("domain tcp mc-port must be a multiple of 100", P_G,
              _multq("P240", 3, G, [100,200,500,1000,65000,1,99,101,5000,10000,100,300,150,65500,1000], 100)),
        _rule("domain syslog tca-time-min must be exactly 3600", P_H,
              _exactq("P240", 4, H, [3600,30,3600,3600,3599,3600,3601,36000,3600,1800,3600,7200,3600,3600,60], 3600)),
    ])
    prof("P241", "hw-module breakout standard", [
        _rule("hw-module breakout module-number must not exceed 16", P_I,
              _capq("P241", 1, I, [1,2,8,15,16,17,24,31,16,10,16,20,3,17,12], 16)),
        _rule("hw-module breakout module port-number must be at least 8", P_J,
              _floorq("P241", 2, J, [1,2,7,8,9,16,24,32,8,8,7,8,20,3,12], 8)),
        _rule("hw-module breakout port-number must be a multiple of 4", P_K,
              _multq("P241", 3, K, [4,8,12,16,32,1,3,5,20,28,4,24,6,32,16], 4)),
        _rule("hw-module slot port-group-value must be exactly 16", P_L,
              _exactq("P241", 4, L, [16,1,16,16,15,16,17,32,16,8,16,24,16,16,2], 16)),
    ])
    prof("P242", "hw-module switch standard", [
        _rule("hw-module switch-number must not exceed 4", P_M,
              _capq("P242", 1, M, [1,2,3,4,4,5,6,8,4,2,4,7,1,5,3], 4)),
        _rule("hw-module breakout module switch-number must be at least 16", P_N,
              _floorq("P242", 2, N, [1,8,15,16,17,24,32,30,16,16,15,16,20,2,28], 16)),
        _rule("hw-module switch breakout port must be a multiple of 8", P_O,
              _multq("P242", 3, O, [8,16,24,32,64,1,7,9,40,56,8,48,12,64,32], 8)),
        _rule("hw-module switch slot port-group-value must be exactly 8", P_P,
              _exactq("P242", 4, Pp, [8,1,8,8,7,8,9,32,8,4,8,16,8,8,2], 8)),
    ])
    prof("P243", "redundancy standard", [
        _rule("redundancy dampening must not exceed 5000", P_Q,
              _capq("P243", 1, Q, [100,500,1000,4999,5000,5001,7500,10000,5000,2500,5000,6000,200,5001,4000], 5000)),
        _rule("redundancy group priority value must be at least 100", P_R,
              _floorq("P243", 2, R, [1,50,99,100,101,150,200,255,100,100,99,100,175,2,125], 100)),
        _rule("redundancy group track-enable must be a multiple of 100", P_S,
              _multq("P243", 3, S, [100,200,500,1000,32700,1,99,101,5000,10000,100,300,150,32000,1000], 100)),
        _rule("redundancy notification-timer must be exactly 15000", P_T,
              _exactq("P243", 4, T, [15000,8000,15000,15000,14999,15000,15001,30000,15000,10000,15000,20000,15000,15000,9000], 15000)),
    ])
    prof("P244", "redundancy timers standard", [
        _rule("redundancy group timers delay must not exceed 5000", P_U,
              _capq("P244", 1, U, [0,100,1000,4999,5000,5001,7500,10000,5000,2500,5000,6000,1,5001,4000], 5000)),
        _rule("redundancy protocol hellotime value must be at least 100", P_V,
              _floorq("P244", 2, V, [1,50,99,100,101,150,200,254,100,100,99,100,175,2,125], 100)),
        _rule("redundancy protocol hellotime msec value must be a multiple of 50", P_W,
              _multq("P244", 3, W, [250,300,500,750,1000,251,275,999,400,600,250,800,333,1000,500], 50)),
        _rule("redundancy rpso timer must be exactly 600", P_X,
              _exactq("P244", 4, X, [600,120,600,600,599,600,601,1200,600,300,600,900,600,600,150], 600)),
    ])
    return P


def _rs_profiles_holdout():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P245", "domain and hw-module holdout standard", [
        _rule("domain channel-unreachable-timer must be at least 1000", P_Y,
              _floorq("P245", 1, Y, [1,100,999,1000,1001,5000,10000,65535,1000,1000,999,1000,50000,2,8000], 1000)),
        _rule("domain threshold-variance must not exceed 50", P_Z,
              _capq("P245", 2, Z, [0,10,25,49,50,51,75,100,50,25,50,60,1,51,40], 50)),
        _rule("the hw-module breakout range start-port must be below the hw-module breakout range end-port", [P_AA, P_AB],
              _pairq("P245", 3, PA, PB,
                     [(1,64),(64,64),(32,16),(10,20),(1,2),(63,64),(64,1),(5,50),(20,20),(15,30),(60,30),(25,40),(40,25),(2,63),(33,34)])),
        _rule("domain transit must be exactly 32", P_AC,
              _exactq("P245", 4, AC, [32,1,32,32,31,32,33,64,32,16,32,48,32,32,2], 32)),
    ])
    prof("P246", "redundancy holdout standard", [
        _rule("redundancy group vpn must not exceed 32768", P_AD,
              _capq("P246", 1, AD, [0,100,1000,32767,32768,32769,50000,65535,32768,16384,32768,40000,1,32769,20000], 32768)),
        _rule("redundancy standby initialization delay seconds must be at least 300", P_AE,
              _floorq("P246", 2, AE, [30,100,299,300,301,600,900,1800,300,300,299,300,1200,31,450], 300)),
        _rule("redundancy group tloc-change increase-preference must be a multiple of 1000000", P_AF,
              _multq("P246", 3, AF, [1000000,2000000,5000000,100000000,4000000000,1,999999,1000001,500000000,3000000000,1000000,3000000,123456,4294967295,10000000], 1000000)),
        _rule("redundancy protocol id must be exactly 4", P_AG,
              _exactq("P246", 4, AG, [4,1,4,4,3,4,5,8,4,2,4,6,4,4,7], 4)),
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
    if not batch_guard("rs_dhr", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = _rs_records(_rs_profiles79(), "V79-RS", "rs79",
                          "template_instance_v79", facts, revs)
    records, n_dedup = dedupe(records, all_prompts(
        exclude=PARTS / "rs_dhr.jsonl"))
    assert_train_clean(records, "rs_dhr")
    assign_splits(records, quota=24)
    write_part("rs_dhr", records)
    return report("rs_dhr", {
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
    out = _rs_records(_rs_profiles_holdout(), "V79-HRS", "hrs79",
                      "template_instance_v79_holdout", facts, revs)
    for r in out:
        r["split"] = "held_out_v79"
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
PART_NAMES = ("rs_dhr",)


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v79 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v79]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v79 parts")
    train_add = sorted((r for r in all_v79 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v79 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v79_additions.jsonl", train_add),
                        ("dev_v79_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/tmp/v79cov/{out_name}")
        cov_out.parent.mkdir(parents=True, exist_ok=True)
        cmd = [sys.executable, str(HERE / "v3_coverage.py"),
               "--cache", str(V4.COV_CACHE),
               "--files"] + [str(f) for f in files] + \
              ["--out", str(cov_out)]
        subprocess.run(cmd, check=True, capture_output=True,
                       text=True)
        return json.loads(cov_out.read_text())

    base_files = [CORPUS / "train_v3_combined.jsonl"]
    for n in range(4, 79):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before79.json")
    after = coverage(base_files + [CORPUS / "train_v79_additions.jsonl",
                                   CORPUS / "dev_v79_additions.jsonl"],
                     "after79.json")
    addendum = {
        "corpus":  "v79 additions (tranche 77, DEPTH, RS, "
                   "domain + hw-module + redundancy profiles P239-P244 only; "
                   "train/dev only; benchmark v1, corpora v1-v78 "
                   "and holdouts v3-v78 frozen, untouched; no new "
                   "combined file — the v3 combined train remains "
                   "the checkpoint)",
        "generator": "gen_corpus_v79.py",
        "plan": "yang-learn/CORPUS_V79_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V79_LOG.md",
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
        "held_out_v79": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v79.jsonl",
            "overlap":  "zero prompts shared with any v1-v79 "
                        "train/dev file, holdout-v3..v78 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v79_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68248,
            "before_v79_raw": before["covered_strict_count"],
            "before_v79_normalized":
                before["covered_strict_normalized"],
            "with_v79_additions_raw": after["covered_strict_count"],
            "with_v79_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note":  "not computed in this build (same as v4-v78): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "RS verdicts via in-generator declarative "
                      "predicates over pyang facts (v3-v5, v23, "
                      "v25, v27, v29, v31, v33, v44, v46, v62, v64, "
                      "v66, v68, v70, v73, v75, v77 method); every batch independently "
                      "verified by fresh checker code "
                      "(verify_v79_rs.py, verify_v79_holdout.py) "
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
            "Cisco-IOS-XE-track (v78). Extending the library requires "
            "re-validating all prior verdicts and was NOT done.",
            "VRF_DEF_MUST: static routes under ip/route/vrf "
            "require a full /native/vrf definition subtree to "
            "satisfy a cross-tree must; VRF route variants remain "
            "out of IV/SR/TE scope.",
            "NO_RENDERER: no deterministic CLI renderer exists "
            "for the new families, so PV was skipped for them."]}
    (CORPUS / "manifest_v79_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v79": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "rs_dhr": gen_rs}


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
