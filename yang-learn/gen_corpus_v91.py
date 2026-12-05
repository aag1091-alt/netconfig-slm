#!/usr/bin/env python3
"""Corpus v91 generator — DEPTH tranche 89 (RS, tail-tree profiles).

Plan: yang-learn/CORPUS_V91_PLAN.md. Corpus v1–v90 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v91/*.jsonl,
corpus/holdout_v91.jsonl, corpus/train_v91_additions.jsonl,
corpus/dev_v91_additions.jsonl, corpus/manifest_v91_addendum.json.

RS method is v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44/v46/v62/
v64/v66/v68/v70/v73/v75/v77/v79/v81/v83/v85/v87/v89's, unchanged:
hand-authored deployment profiles (P287–P292 train, P293/P294
holdout) embedded in the prompt; each rule is a declarative
predicate over tail-tree leaves whose base facts come ONLY from
pyang (wide load, via gen_corpus_v4.wide_facts). Source modules
are resolved through the transparent-to-full path index with a
src_modules_any fallback (the v45 _src_for pattern). Profile
verdicts are computed by the in-generator predicates and
re-evaluated independently by verify_v91_rs.py /
verify_v91_holdout.py (fresh code that parses the rule text and
tested value(s) back out of each prompt). Holdout-v91 (P293/P294)
is generated BEFORE the train part and its profile ids never
appear in train/dev (asserted). Every profile targets at least
four DISTINCT leaves (the v23 P32 collision lesson). Supply note
(plan §1): the v90 GO set carries 40 range classes, so the 24
train rules use 25 distinct leaves with no reuse anywhere in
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
PARTS = CORPUS / "parts_v91"
HOLDOUT_FILE = CORPUS / "holdout_v91.jsonl"

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v91_" not in p.name and p.name != "holdout_v91.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v91":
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
    """Holdout profiles P293/P294 never appear in train/dev."""
    for r in records:
        blob = r["prompt"] + r["completion"]
        for pid in ("P293", "P294"):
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


# ------------------------------------------------- v90 paths
# The 25 train rule leaves (plan §1), transparent paths verbatim
# from CORPUS_V90_PLAN.md §1. v91 profiles target all 25 in train.
P_A = "/native/alarm-contact/name"
P_B = "/native/boot/manual/switch"
P_C = "/native/boot/system/switch/switch-number/range"
P_D = "/native/hw-switch/switch/switch-number/switch-number"
P_E = "/native/sampler/mode/deterministic/out-of"
P_F = "/native/sampler/mode/hash/out-of"
P_G = "/native/stack-mac/persistent/timer"
P_H = "/native/stack-power/switch/switch-id"
P_I = "/native/network-policy-v2/profile-v2/profile-id"
P_J = "/native/network-policy-v2/profile-v2/voice/vlan/vlan-id-parameters/vlan-id"
P_K = "/native/network-policy-v2/profile-v2/voice/vlan/dot1p/cos"
P_L = "/native/network-policy-v2/profile-v2/voice/vlan/dot1p/dscp"
P_M = "/native/l2/vfi/bridge-domain"
P_N = "/native/l2protocol-tunnel/global/drop-threshold"
P_O = "/native/service-group/group-id"
P_P = "/native/rep/admin/vlan/name"
P_Q = "/native/network-clock/input-source/interface/Loopback"
P_R = "/native/subscriber-config/policy/recording/rules-limit/rules/limit"
P_S = "/native/subscriber-config/redundancy/bulk/limit/time"
P_T = "/native/time-range/absolute/start/year"
P_U = "/native/authentication/critical/recovery/delay"
P_V = "/native/device-sensor/tlv/limit"
P_W = "/native/file/privilege"
P_X = "/native/l2protocol-tunnel/cos"
P_Y = "/native/network-policy-v2/profile-v2/voice-signaling/vlan/dot1p/dscp"

A = "The alarm-contact name"
B = "The boot manual switch"
C = "The boot system range"
D = "The hw-switch switch-number"
E = "The sampler deterministic out-of"
F = "The sampler hash out-of"
G = "The stack-mac timer"
H = "The stack-power switch-id"
I = "The network-policy profile-id"
J = "The network-policy voice vlan-id"
K = "The network-policy voice cos"
L = "The network-policy voice dscp"
M = "The l2 bridge-domain"
N = "The l2protocol drop-threshold"
O = "The service-group group-id"
Pp = "The rep vlan"
Q = "The network-clock Loopback"
R = "The subscriber rules limit"
S = "The subscriber bulk time"
T = "The time-range year"
U = "The authentication delay"
V = "The device-sensor limit"
W = "The file privilege"
PA = "l2protocol-tunnel cos value"
PB = "voice-signaling dscp value"
PC = "stack-mac timer value"
PD = "subscriber bulk time value"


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


def _rs_profiles91():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P287", "tail boot and alarm standard", [
        _rule("alarm-contact name must not exceed 3", P_A,
              _capq("P287", 1, A, [1,2,3,4,3,3,4,1,2,3,4,3,1,4,2], 3)),
        _rule("boot manual switch must be at least 5", P_B,
              _floorq("P287", 2, B, [1,4,5,6,9,5,5,4,5,8,2,6,5,5,3], 5)),
        _rule("boot system range must be a multiple of 4", P_C,
              _multq("P287", 3, C, [4,8,12,16,1,2,3,5,6,7,9,10,11,13,14,15][:15], 4)),
        _rule("hw-switch switch-number must be exactly 5", P_D,
              _exactq("P287", 4, D, [5,1,5,5,4,5,6,9,5,3,5,7,5,5,2], 5)),
    ])
    prof("P288", "sampler and stack standard", [
        _rule("sampler deterministic out-of must not exceed 16384", P_E,
              _capq("P288", 1, E, [2,100,1000,16383,16384,16385,20000,32768,16384,8000,16384,16385,10,16385,12000], 16384)),
        _rule("sampler hash out-of must be at least 1000", P_F,
              _floorq("P288", 2, F, [1,100,999,1000,1001,5000,65535,1000,1000,999,1000,10000,50,1001,2000], 1000)),
        _rule("stack-mac timer must be a multiple of 10", P_G,
              _multq("P288", 3, G, [0,10,20,30,60,1,3,15,40,55,0,20,7,25,50], 10)),
        _rule("stack-power switch-id must be exactly 4", P_H,
              _exactq("P288", 4, H, [4,1,4,4,3,4,5,8,4,2,4,6,4,4,7], 4)),
    ])
    prof("P289", "network policy standard", [
        _rule("network-policy profile-id must not exceed 1000000", P_I,
              _capq("P289", 1, I, [1,100,1000,999999,1000000,1000001,5000000,4294967295,1000000,500000,1000000,1000001,10,1000001,750000], 1000000)),
        _rule("network-policy voice vlan-id must be at least 100", P_J,
              _floorq("P289", 2, J, [1,10,99,100,101,1000,4094,100,100,99,100,2000,5,101,500], 100)),
        _rule("network-policy voice cos must be a multiple of 2", P_K,
              _multq("P289", 3, K, [0,2,4,6,1,3,5,7,0,2,4,6,1,5,3], 2)),
        _rule("network-policy voice dscp must be exactly 46", P_L,
              _exactq("P289", 4, L, [46,0,46,46,45,46,47,63,46,10,46,32,46,46,1], 46)),
    ])
    prof("P290", "l2 and service standard", [
        _rule("l2 bridge-domain must not exceed 8192", P_M,
              _capq("P290", 1, M, [1,100,1000,8191,8192,8193,10000,16384,8192,4000,8192,8193,10,8193,6000], 8192)),
        _rule("l2protocol drop-threshold must be at least 1000", P_N,
              _floorq("P290", 2, N, [100,500,999,1000,1001,5000,20000,1000,1000,999,1000,10000,200,1001,2000], 1000)),
        _rule("service-group group-id must be a multiple of 100", P_O,
              _multq("P290", 3, O, [100,200,500,1000,65500,1,99,150,5000,12300,100,700,250,65400,900], 100)),
        _rule("rep vlan must be exactly 100", P_P,
              _exactq("P290", 4, Pp, [100,2,100,100,99,100,101,4094,100,50,100,200,100,100,3], 100)),
    ])
    prof("P291", "clock and subscriber standard", [
        _rule("network-clock Loopback must not exceed 1000000", P_Q,
              _capq("P291", 1, Q, [0,100,1000,999999,1000000,1000001,5000000,2147483647,1000000,500000,1000000,1000001,10,1000001,750000], 1000000)),
        _rule("subscriber rules limit must be at least 10", P_R,
              _floorq("P291", 2, R, [0,1,9,10,11,50,100,10,10,9,10,75,2,11,25], 10)),
        _rule("subscriber bulk time must be a multiple of 100", P_S,
              _multq("P291", 3, S, [100,200,500,1000,3000,1,99,150,2000,2500,100,700,250,2900,900], 100)),
        _rule("time-range year must be exactly 2026", P_T,
              _exactq("P291", 4, T, [2026,1993,2026,2026,2025,2026,2027,2035,2026,2000,2026,2030,2026,2026,1994], 2026)),
    ])
    prof("P292", "mixed tail standard", [
        _rule("the l2protocol-tunnel cos must be below the network-policy voice-signaling dscp", [P_X, P_Y],
              _pairq("P292", 1, PA, PB,
                     [(0,10),(5,5),(7,3),(2,20),(0,63),(7,0),(4,4),(1,8),(6,2),(3,30),(5,40),(6,1),(2,2),(0,5),(7,60)])),
        _rule("authentication delay must be at least 100", P_U,
              _floorq("P292", 2, U, [1,10,99,100,101,1000,10000,100,100,99,100,5000,5,101,500], 100)),
        _rule("device-sensor limit must be a multiple of 64", P_V,
              _multq("P292", 3, V, [64,128,256,512,1024,1,63,100,320,768,64,192,65,1000,960], 64)),
        _rule("file privilege must be exactly 15", P_W,
              _exactq("P292", 4, W, [15,1,15,15,14,15,13,9,15,5,15,10,15,15,2], 15)),
    ])
    return P


def _rs_profiles_holdout():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P293", "holdout standard", [
        _rule("alarm-contact name must be at least 2", P_A,
              _floorq("P293", 1, A, [1,2,3,4,2,2,1,2,4,1,2,3,2,2,1], 2)),
        _rule("sampler deterministic out-of must be at least 1000", P_E,
              _floorq("P293", 2, E, [2,100,999,1000,1001,5000,32768,1000,1000,999,1000,10000,10,1001,2000], 1000)),
        _rule("network-policy profile-id must be a multiple of 1000", P_I,
              _multq("P293", 3, I, [1000,2000,5000,10000,1000000,1,999,1500,500000,123000,1000,7000,2500,999000,9000], 1000)),
        _rule("l2 bridge-domain must be exactly 4094", P_M,
              _exactq("P293", 4, M, [4094,1,4094,4094,4093,4094,4095,16384,4094,100,4094,2000,4094,4094,10], 4094)),
    ])
    prof("P294", "holdout relation standard", [
        _rule("the stack-mac timer must be below the subscriber bulk time", [P_G, P_S],
              _pairq("P294", 1, PC, PD,
                     [(0,100),(30,30),(60,10),(10,1000),(0,3000),(60,1),(20,20),(5,50),(50,5),(15,150),(40,400),(55,10),(25,25),(0,5),(60,3000)])),
        _rule("authentication delay must not exceed 5000", P_U,
              _capq("P294", 2, U, [1,100,1000,4999,5000,5001,8000,10000,5000,2500,5000,5001,10,5001,3000], 5000)),
        _rule("file privilege must be a multiple of 5", P_W,
              _multq("P294", 3, W, [5,10,15,5,1,3,7,9,12,5,10,2,14,15,4], 5)),
        _rule("time-range year must not exceed 2030", P_T,
              _capq("P294", 4, T, [1993,2000,2026,2029,2030,2031,2035,2030,2030,2031,2020,2030,1995,2031,2010], 2030)),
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
    if not batch_guard("rs_tail", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = _rs_records(_rs_profiles91(), "V91-RS", "rs91",
                          "template_instance_v91", facts, revs)
    records, n_dedup = dedupe(records, all_prompts(
        exclude=PARTS / "rs_tail.jsonl"))
    assert_train_clean(records, "rs_tail")
    assign_splits(records, quota=24)
    write_part("rs_tail", records)
    return report("rs_tail", {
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
    out = _rs_records(_rs_profiles_holdout(), "V91-HRS", "hrs91",
                      "template_instance_v91_holdout", facts, revs)
    for r in out:
        r["split"] = "held_out_v91"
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
PART_NAMES = ("rs_tail",)


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v91 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v91]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v91 parts")
    train_add = sorted((r for r in all_v91 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v91 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v91_additions.jsonl", train_add),
                        ("dev_v91_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/home/hatch/workspace/goals/small-ai-model-for-networking/hidden_files/v91cov/{out_name}")
        cov_out.parent.mkdir(parents=True, exist_ok=True)
        cmd = [sys.executable, str(HERE / "v3_coverage.py"),
               "--cache", str(V4.COV_CACHE),
               "--files"] + [str(f) for f in files] + \
              ["--out", str(cov_out)]
        subprocess.run(cmd, check=True, capture_output=True,
                       text=True)
        return json.loads(cov_out.read_text())

    base_files = [CORPUS / "train_v3_combined.jsonl"]
    for n in range(4, 91):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before91.json")
    after = coverage(base_files + [CORPUS / "train_v91_additions.jsonl",
                                   CORPUS / "dev_v91_additions.jsonl"],
                     "after91.json")
    addendum = {
        "corpus":  "v91 additions (tranche 89, DEPTH, RS, "
                   "tail-tree profiles P287-P292 only; "
                   "train/dev only; benchmark v1, corpora v1-v90 "
                   "and holdouts v3-v90 frozen, untouched; no new "
                   "combined file — the v3 combined train remains "
                   "the checkpoint)",
        "generator": "gen_corpus_v91.py",
        "plan": "yang-learn/CORPUS_V91_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V91_LOG.md",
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
        "held_out_v91": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v91.jsonl",
            "overlap":  "zero prompts shared with any v1-v91 "
                        "train/dev file, holdout-v3..v90 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v91_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68248,
            "before_v91_raw": before["covered_strict_count"],
            "before_v91_normalized":
                before["covered_strict_normalized"],
            "with_v91_additions_raw": after["covered_strict_count"],
            "with_v91_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note":  "not computed in this build (same as v4-v90): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "RS verdicts via in-generator declarative "
                      "predicates over pyang facts (v3-v5, v23, "
                      "v25, v27, v29, v31, v33, v44, v46, v62, v64, "
                      "v66, v68, v70, v73, v75, v77, v79, v81, v83, v85, v87, v89 method); every batch independently "
                      "verified by fresh checker code "
                      "(verify_v91_rs.py, verify_v91_holdout.py) "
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
            "Cisco-IOS-XE-track (v78), and the three direct radius-server leaves fail as plain members of their own container (v80), and the five snmp pimstdmib period leaves fail on the Cisco-IOS-XE-multicast:pimstdmib member (v84), and all 19 buffers candidates fail (v86), and the four mac classes and two system mmode classes fail (v88), and the 83 smaller-subtree classes fail (v90). Extending the library requires "
            "re-validating all prior verdicts and was NOT done.",
            "VRF_DEF_MUST: static routes under ip/route/vrf "
            "require a full /native/vrf definition subtree to "
            "satisfy a cross-tree must; VRF route variants remain "
            "out of IV/SR/TE scope.",
            "NO_RENDERER: no deterministic CLI renderer exists "
            "for the new families, so PV was skipped for them."]}
    (CORPUS / "manifest_v91_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v91": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "rs_tail": gen_rs}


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
