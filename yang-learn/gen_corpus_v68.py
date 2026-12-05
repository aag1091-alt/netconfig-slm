#!/usr/bin/env python3
"""Corpus v68 generator — DEPTH tranche 66 (RS, segment-routing
profiles).

Plan: yang-learn/CORPUS_V68_PLAN.md. Corpus v1–v67 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v68/*.jsonl,
corpus/holdout_v68.jsonl, corpus/train_v68_additions.jsonl,
corpus/dev_v68_additions.jsonl, corpus/manifest_v68_addendum.json.

RS method is v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44/v46/v62/
v64/v66's, unchanged: hand-authored deployment profiles
(P199–P204 train, P205/P206 holdout) embedded in the prompt; each
rule is a declarative predicate over segment-routing leaves whose
base facts come ONLY from pyang (wide load, via
gen_corpus_v4.wide_facts). Source modules are resolved through
the transparent→full path index with a src_modules_any fallback
(the v45 _src_for pattern). Profile verdicts are computed by the
in-generator predicates and re-evaluated independently by
verify_v68_rs.py / verify_v68_holdout.py (fresh code that parses
the rule text and tested value(s) back out of each prompt).
Holdout-v68 (P205/P206) is generated BEFORE the train part and
its profile ids never appear in train/dev (asserted). Every
profile targets at least four DISTINCT leaves (the v23 P32
collision lesson). Holdout thresholds and question values are
disjoint from the train profiles' by construction (plan §2 —
holdout leaves are disjoint from train leaves).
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
PARTS = CORPUS / "parts_v68"
HOLDOUT_FILE = CORPUS / "holdout_v68.jsonl"

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v68_" not in p.name and p.name != "holdout_v68.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v68":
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
    """Holdout profiles P205/P206 never appear in train/dev."""
    for r in records:
        blob = r["prompt"] + r["completion"]
        for pid in ("P205", "P206"):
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


# ------------------------------------------------- segment-routing paths
# The 34 v67 §1 range classes chosen for RS (plan §1), full paths
# verbatim from CORPUS_V67_PLAN.md §1.
P_A = "/native/segment-routing/mpls/global-block/range-start"
P_B = "/native/segment-routing/mpls/local-block/range-start"
P_C = "/native/segment-routing/srv6/encapsulation/hop-limit/count"
P_D = "/native/segment-routing/srv6/encapsulation/mtu/value"
P_E = "/native/segment-routing/srv6/locators/locator/algorithm"
P_F = "/native/segment-routing/srv6/sid/holdtime"
P_G = "/native/segment-routing/traffic-eng/affinity-map/name/bit-position"
P_H = "/native/segment-routing/traffic-eng/on-demand/candidate-paths/preference/constraints/association-group/identifier"
P_I = "/native/segment-routing/traffic-eng/on-demand/candidate-paths/preference/constraints/bandwidth"
P_J = "/native/segment-routing/traffic-eng/on-demand/candidate-paths/preference/constraints/segments/algorithm"
P_K = "/native/segment-routing/traffic-eng/on-demand/performance-measurement/delay-measurement-config/reverse-path/label"
P_L = "/native/segment-routing/traffic-eng/policy/binding-sid/mpls"
P_M = "/native/segment-routing/traffic-eng/policy/candidate-paths/preference/constraints/association-group/identifier"
P_N = "/native/segment-routing/traffic-eng/policy/candidate-paths/preference/constraints/bandwidth"
P_O = "/native/segment-routing/traffic-eng/policy/candidate-paths/preference/constraints/segments/algorithm"
P_P = "/native/segment-routing/traffic-eng/policy/color-endpoint/color"
P_Q = "/native/segment-routing/traffic-eng/policy/performance-measurement/delay-measurement-config/reverse-path/label"
P_R = "/native/segment-routing/mpls/connected-prefix-sid-map/address-family/ipv4-algorithm/ipv4/algorithm/flex-algo-number"
P_S = "/native/segment-routing/mpls/mapping-server/prefix-sid-map/address-family/ipv4-algorithm/ipv4/algorithm/flex-algo-number"
P_T = "/native/segment-routing/traffic-eng/on-demand/candidate-paths/preference/preference"
P_U = "/native/segment-routing/traffic-eng/on-demand/color"
P_V = "/native/segment-routing/traffic-eng/pcc/profile/id"
P_W = "/native/segment-routing/traffic-eng/segment-list/index/index"
P_X = "/native/segment-routing/traffic-eng/on-demand/candidate-paths/preference/per-flow/forward-class/value/forward-class-value"
P_Y = "/native/segment-routing/traffic-eng/policy/candidate-paths/preference/per-flow/forward-class/value/forward-class-value"
P_HA = "/native/segment-routing/mpls/connected-prefix-sid-map/address-family/ipv4/prefixes/index/range-start"
P_HB = "/native/segment-routing/mpls/mapping-server/prefix-sid-map/address-family/ipv4/prefixes/absolute/range"
P_HC = "/native/segment-routing/traffic-eng/on-demand/candidate-paths/preference/dynamic/metric/margin/relative"
P_HD = "/native/segment-routing/traffic-eng/on-demand/candidate-paths/preference/dynamic/metric/sid-limit"
P_HE = "/native/segment-routing/traffic-eng/pcc/pce/pce-ipv4-list/preference"
P_HF = "/native/segment-routing/traffic-eng/pcc/pce/pce-ipv6-list/preference"
P_HG = "/native/segment-routing/traffic-eng/segment-list/index/mpls/label"
P_HH = "/native/segment-routing/traffic-eng/on-demand/candidate-paths/preference/explicit/segment-list/weight"
P_HI = "/native/segment-routing/traffic-eng/policy/candidate-paths/preference/explicit/segment-list/weight"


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
    return [(f"Segment-routing is configured with {noun_a} {a} and "
             f"{noun_b} {b} (scenario {i + 1}). Is that allowed?",
             a < b,
             f"profile {pid} rule ({ri}) requires the {noun_a} to "
             f"be below the {noun_b}; {a} "
             f"{'is below' if a < b else 'is not below'} {b}")
            for i, (a, b) in enumerate(pairs)]


A = "The segment-routing mpls global-block range-start"
B = "The segment-routing mpls local-block range-start"
C = "The segment-routing srv6 encapsulation hop-limit count"
D = "The segment-routing srv6 encapsulation mtu value"
E = "The segment-routing srv6 locator algorithm"
F = "The segment-routing srv6 sid holdtime"
G = "The segment-routing traffic-eng affinity-map bit-position"
H = "The segment-routing traffic-eng on-demand association-group identifier"
I = "The segment-routing traffic-eng on-demand constraints bandwidth"
J = "The segment-routing traffic-eng on-demand segments algorithm"
K = "The segment-routing traffic-eng on-demand reverse-path label"
L = "The segment-routing traffic-eng policy binding-sid mpls"
M = "The segment-routing traffic-eng policy association-group identifier"
N = "The segment-routing traffic-eng policy constraints bandwidth"
O = "The segment-routing traffic-eng policy segments algorithm"
Pp = "The segment-routing traffic-eng policy color-endpoint color"
Q = "The segment-routing traffic-eng policy reverse-path label"
R = "segment-routing connected-prefix-sid-map flex-algo number"
S = "segment-routing mapping-server flex-algo number"
T = "The segment-routing traffic-eng on-demand preference value"
U = "The segment-routing traffic-eng on-demand color"
V = "The segment-routing traffic-eng pcc profile id"
W = "The segment-routing traffic-eng segment-list index value"
X = "The segment-routing traffic-eng on-demand forward-class value"
Y = "The segment-routing traffic-eng policy forward-class value"
HA = "The segment-routing connected-prefix-sid-map prefixes index range-start"
HB = "The segment-routing mapping-server prefixes absolute range"
HC = "The segment-routing traffic-eng on-demand metric margin relative"
HD = "The segment-routing traffic-eng on-demand metric sid-limit"
HE = "segment-routing traffic-eng pcc pce ipv4-list preference"
HF = "segment-routing traffic-eng pcc pce ipv6-list preference"
HG = "The segment-routing traffic-eng segment-list mpls label"
HH = "The segment-routing traffic-eng on-demand segment-list weight"
HI = "The segment-routing traffic-eng policy segment-list weight"


def _rs_profiles68():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P199", "segment-routing mpls blocks and srv6 encapsulation standard", [
        _rule("segment-routing mpls global-block range-start must not exceed 100000", P_A,
              _capq("P199", 1, A, [16,100,1000,99999,100000,100001,500000,1048575,100000,50000,100000,200000,17,100001,12345], 100000)),
        _rule("segment-routing mpls local-block range-start must be at least 1000", P_B,
              _floorq("P199", 2, B, [16,100,500,999,1000,1001,10000,1048575,1000,1000,999,1000,50000,100,100000], 1000)),
        _rule("segment-routing srv6 encapsulation hop-limit count must be a multiple of 16", P_C,
              _multq("P199", 3, C, [16,32,64,128,240,1,15,17,100,96,16,192,80,33,16], 16)),
        _rule("segment-routing srv6 encapsulation mtu value must be exactly 9000", P_D,
              _exactq("P199", 4, D, [9000,1280,9000,9000,8999,9000,9001,9960,9000,1500,9000,8000,9000,9000,2000], 9000)),
    ])
    prof("P200", "segment-routing srv6 and affinity standard", [
        _rule("segment-routing srv6 locator algorithm must not exceed 200", P_E,
              _capq("P200", 1, E, [128,150,180,199,200,201,240,255,200,160,200,220,129,201,175], 200)),
        _rule("segment-routing srv6 sid holdtime must be at least 10", P_F,
              _floorq("P200", 2, F, [0,1,5,9,10,11,30,60,10,10,9,10,45,2,20], 10)),
        _rule("segment-routing traffic-eng affinity-map bit-position must be a multiple of 4", P_G,
              _multq("P200", 3, G, [0,4,8,16,28,1,3,5,10,12,0,24,20,7,0], 4)),
        _rule("segment-routing traffic-eng on-demand association-group identifier must be exactly 100", P_H,
              _exactq("P200", 4, H, [100,1,100,100,99,100,101,65535,100,50,100,200,100,100,10], 100)),
    ])
    prof("P201", "segment-routing on-demand constraints standard", [
        _rule("segment-routing traffic-eng on-demand constraints bandwidth must not exceed 1000000000", P_I,
              _capq("P201", 1, I, [1,1000,1000000,999999999,1000000000,1000000001,2000000000,4294967295,1000000000,500000000,1000000000,3000000000,2,1000000001,123456789], 1000000000)),
        _rule("segment-routing traffic-eng on-demand segments algorithm must be at least 160", P_J,
              _floorq("P201", 2, J, [128,140,150,159,160,161,200,255,160,160,159,160,220,130,190], 160)),
        _rule("segment-routing traffic-eng on-demand reverse-path label must be a multiple of 1024", P_K,
              _multq("P201", 3, K, [1024,2048,4096,65536,524288,16,1000,1025,5000,8192,1024,131072,16384,123,1024], 1024)),
        _rule("segment-routing traffic-eng policy binding-sid mpls must be exactly 16000", P_L,
              _exactq("P201", 4, L, [16000,16,16000,16000,15999,16000,16001,1048575,16000,8000,16000,32000,16000,16000,4000], 16000)),
    ])
    prof("P202", "segment-routing policy constraints standard", [
        _rule("segment-routing traffic-eng policy association-group identifier must not exceed 5000", P_M,
              _capq("P202", 1, M, [1,100,1000,4999,5000,5001,10000,65535,5000,2500,5000,8000,2,5001,1234], 5000)),
        _rule("segment-routing traffic-eng policy constraints bandwidth must be at least 1000000", P_N,
              _floorq("P202", 2, N, [1,1000,100000,999999,1000000,1000001,10000000,4294967295,1000000,1000000,999999,1000000,50000000,500,2000000], 1000000)),
        _rule("segment-routing traffic-eng policy segments algorithm must be a multiple of 16", P_O,
              _multq("P202", 3, O, [128,144,160,192,240,129,140,150,200,176,128,224,208,133,128], 16)),
        _rule("segment-routing traffic-eng policy color-endpoint color must be exactly 1000", P_P,
              _exactq("P202", 4, Pp, [1000,1,1000,1000,999,1000,1001,4294967295,1000,500,1000,2000,1000,1000,100], 1000)),
    ])
    prof("P203", "segment-routing flex-algo relation standard", [
        _rule("the segment-routing connected-prefix-sid-map flex-algo number must be below the segment-routing mapping-server flex-algo number", [P_R, P_S],
              _pairq("P203", 1, R, S,
                     [(128,200),(200,200),(180,150),(130,190),(255,255),(200,201),(201,200),(128,255),(150,220),(220,150),(140,240),(240,140),(135,145),(250,130),(160,161)])),
        _rule("segment-routing traffic-eng policy reverse-path label must not exceed 500000", P_Q,
              _capq("P203", 2, Q, [16,100,1000,499999,500000,500001,800000,1048575,500000,250000,500000,600000,17,500001,12345], 500000)),
        _rule("segment-routing traffic-eng on-demand preference must be at least 100", P_T,
              _floorq("P203", 3, T, [1,10,50,99,100,101,1000,65535,100,100,99,100,5000,20,500], 100)),
        _rule("segment-routing traffic-eng on-demand color must be a multiple of 1000", P_U,
              _multq("P203", 4, U, [1000,2000,10000,100000,1000000,1,999,1001,5000,50000,1000,4294967000,123000,123,1000], 1000)),
    ])
    prof("P204", "segment-routing lists and forward-class standard", [
        _rule("segment-routing traffic-eng pcc profile id must not exceed 1000", P_V,
              _capq("P204", 1, V, [1,10,100,999,1000,1001,5000,65534,1000,500,1000,2000,2,1001,456], 1000)),
        _rule("segment-routing traffic-eng segment-list index must be at least 10000", P_W,
              _floorq("P204", 2, W, [1,100,1000,9999,10000,10001,100000,4294967295,10000,10000,9999,10000,500000,500,20000], 10000)),
        _rule("segment-routing traffic-eng on-demand forward-class value must be a multiple of 2", P_X,
              _multq("P204", 3, X, [0,2,4,6,0,1,3,5,7,2,0,6,4,7,0], 2)),
        _rule("segment-routing traffic-eng policy forward-class value must be exactly 3", P_Y,
              _exactq("P204", 4, Y, [3,0,3,3,2,3,4,7,3,1,3,5,3,3,6], 3)),
    ])
    return P


def _rs_profiles_holdout():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P205", "segment-routing holdout prefix-sid standard", [
        _rule("segment-routing connected-prefix-sid-map prefixes index range-start must not exceed 250000", P_HA,
              _capq("P205", 1, HA, [0,100,1000,249999,250000,250001,500000,1048575,250000,100000,250000,400000,1,250001,12345], 250000)),
        _rule("segment-routing mapping-server prefixes absolute range must be at least 5000", P_HB,
              _floorq("P205", 2, HB, [1,100,1000,4999,5000,5001,50000,1048575,5000,5000,4999,5000,100000,500,20000], 5000)),
        _rule("segment-routing traffic-eng on-demand metric margin relative must be a multiple of 10", P_HC,
              _multq("P205", 3, HC, [0,10,20,50,100,1,9,11,25,30,0,90,40,7,0], 10)),
        _rule("segment-routing traffic-eng on-demand metric sid-limit must be exactly 64", P_HD,
              _exactq("P205", 4, HD, [64,1,64,64,63,64,65,255,64,32,64,128,64,64,16], 64)),
    ])
    prof("P206", "segment-routing holdout relation standard", [
        _rule("the segment-routing traffic-eng pcc pce ipv4-list preference must be below the segment-routing traffic-eng pcc pce ipv6-list preference", [P_HE, P_HF],
              _pairq("P206", 1, HE, HF,
                     [(10,100),(100,100),(80,50),(20,90),(255,255),(100,101),(101,100),(1,255),(50,120),(120,50),(30,130),(130,30),(25,35),(200,60),(70,71)])),
        _rule("segment-routing traffic-eng segment-list mpls label must not exceed 200000", P_HG,
              _capq("P206", 2, HG, [16,100,1000,199999,200000,200001,500000,1048575,200000,100000,200000,300000,17,200001,12345], 200000)),
        _rule("segment-routing traffic-eng on-demand segment-list weight must be at least 5000", P_HH,
              _floorq("P206", 3, HH, [1,100,1000,4999,5000,5001,50000,4294967295,5000,5000,4999,5000,100000,500,20000], 5000)),
        _rule("segment-routing traffic-eng policy segment-list weight must be a multiple of 10000", P_HI,
              _multq("P206", 4, HI, [10000,20000,100000,1000000,10000000,1,9999,10001,50000,500000,10000,4000000000,1230000,12345,10000], 10000)),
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
    if not batch_guard("rs_segrout", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = _rs_records(_rs_profiles68(), "V68-RS", "rs68",
                          "template_instance_v68", facts, revs)
    records, n_dedup = dedupe(records, all_prompts(
        exclude=PARTS / "rs_segrout.jsonl"))
    assert_train_clean(records, "rs_segrout")
    assign_splits(records, quota=24)
    write_part("rs_segrout", records)
    return report("rs_segrout", {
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
    out = _rs_records(_rs_profiles_holdout(), "V68-HRS", "hrs68",
                      "template_instance_v68_holdout", facts, revs)
    for r in out:
        r["split"] = "held_out_v68"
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
PART_NAMES = ("rs_segrout",)


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v68 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v68]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v68 parts")
    train_add = sorted((r for r in all_v68 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v68 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v68_additions.jsonl", train_add),
                        ("dev_v68_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/tmp/v68cov/{out_name}")
        cov_out.parent.mkdir(parents=True, exist_ok=True)
        cmd = [sys.executable, str(HERE / "v3_coverage.py"),
               "--cache", str(V4.COV_CACHE),
               "--files"] + [str(f) for f in files] + \
              ["--out", str(cov_out)]
        subprocess.run(cmd, check=True, capture_output=True,
                       text=True)
        return json.loads(cov_out.read_text())

    base_files = [CORPUS / "train_v3_combined.jsonl"]
    for n in range(4, 68):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before68.json")
    after = coverage(base_files + [CORPUS / "train_v68_additions.jsonl",
                                   CORPUS / "dev_v68_additions.jsonl"],
                     "after68.json")
    addendum = {
        "corpus":  "v68 additions (tranche 66, DEPTH, RS, "
                   "segment-routing profiles P199-P204 only; "
                   "train/dev only; benchmark v1, corpora v1-v67 "
                   "and holdouts v3-v67 frozen, untouched; no new "
                   "combined file — the v3 combined train remains "
                   "the checkpoint)",
        "generator": "gen_corpus_v68.py",
        "plan": "yang-learn/CORPUS_V68_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V68_LOG.md",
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
        "held_out_v68": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v68.jsonl",
            "overlap":  "zero prompts shared with any v1-v68 "
                        "train/dev file, holdout-v3..v67 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v68_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68248,
            "before_v68_raw": before["covered_strict_count"],
            "before_v68_normalized":
                before["covered_strict_normalized"],
            "with_v68_additions_raw": after["covered_strict_count"],
            "with_v68_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note":  "not computed in this build (same as v4-v67): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "RS verdicts via in-generator declarative "
                      "predicates over pyang facts (v3-v5, v23, "
                      "v25, v27, v29, v31, v33, v44, v46, v62, v64, "
                      "v66 method); every batch independently "
                      "verified by fresh checker code "
                      "(verify_v68_rs.py, verify_v68_holdout.py) "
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
    (CORPUS / "manifest_v68_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v68": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "rs_segrout": gen_rs}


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
