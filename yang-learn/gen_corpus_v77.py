#!/usr/bin/env python3
"""Corpus v77 generator — DEPTH tranche 75 (RS, cef +
device-tracking + vlan profiles).

Plan: yang-learn/CORPUS_V77_PLAN.md. Corpus v1–v76 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v77/*.jsonl,
corpus/holdout_v77.jsonl, corpus/train_v77_additions.jsonl,
corpus/dev_v77_additions.jsonl, corpus/manifest_v77_addendum.json.

RS method is v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44/v46/v62/
v64/v66/v68/v70/v73/v75's, unchanged: hand-authored deployment profiles
(P231–P236 train, P237/P238 holdout) embedded in the prompt; each
rule is a declarative predicate over cef/device-tracking/vlan leaves whose
base facts come ONLY from pyang (wide load, via
gen_corpus_v4.wide_facts). Source modules are resolved through
the transparent→full path index with a src_modules_any fallback
(the v45 _src_for pattern). Profile verdicts are computed by the
in-generator predicates and re-evaluated independently by
verify_v77_rs.py / verify_v77_holdout.py (fresh code that parses
the rule text and tested value(s) back out of each prompt).
Holdout-v77 (P237/P238) is generated BEFORE the train part and
its profile ids never appear in train/dev (asserted). Every
profile targets at least four DISTINCT leaves (the v23 P32
collision lesson). Supply note (plan §1): the v76 GO set carries
46 range classes for 32 rule slots, so the profiles cover 33 of
them (train globally leaf-disjoint; holdout touches 9 further
leaves); the 13 uncovered leaves are disclosed in the plan.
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
PARTS = CORPUS / "parts_v77"
HOLDOUT_FILE = CORPUS / "holdout_v77.jsonl"

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v77_" not in p.name and p.name != "holdout_v77.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v77":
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
    """Holdout profiles P237/P238 never appear in train/dev."""
    for r in records:
        blob = r["prompt"] + r["completion"]
        for pid in ("P237", "P238"):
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


# ------------------------------------------------- cef/device-tracking/vlan paths
# The 46 v76 §1 range classes (plan §1), transparent paths verbatim
# from CORPUS_V76_PLAN.md §1. v77 profiles target 33 of them.
P_A = "/native/cef/table/consistency-check/ipv4/auto-repair/delay"
P_B = "/native/cef/table/consistency-check/ipv4/auto-repair/holddown"
P_C = "/native/cef/table/consistency-check/ipv4/type/scan-ios-rib/scan-opt/count"
P_D = "/native/cef/table/consistency-check/ipv4/type/scan-ios-rib/scan-opt/period"
P_E = "/native/cef/table/consistency-check/ipv6/auto-repair/delay"
P_F = "/native/cef/table/consistency-check/ipv6/auto-repair/holddown"
P_G = "/native/cef/table/consistency-check/ipv6/type/scan-ios-rib/scan-opt/count"
P_H = "/native/cef/table/rate-monitor-period"
P_I = "/native/cef/table/consistency-check/ipv4/type/scan-lc-rp/scan-opt/count"
P_J = "/native/cef/table/consistency-check/ipv4/type/scan-lc-rp/scan-opt/period"
P_K = "/native/cef/table/consistency-check/ipv4/type/scan-rp-lc/scan-opt/count"
P_L = "/native/cef/table/consistency-check/ipv4/type/scan-rp-lc/scan-opt/period"
P_M = "/native/device-tracking/binding/max-entries/entry"
P_N = "/native/device-tracking/binding/max-entries/mac-limit"
P_O = "/native/device-tracking/binding/max-entries/port-limit"
P_P = "/native/device-tracking/binding/max-entries/vlan-limit"
P_Q = "/native/device-tracking/binding/down-lifetime/seconds"
P_R = "/native/device-tracking/binding/reachable-lifetime/seconds"
P_S = "/native/device-tracking/binding/stale-lifetime/seconds"
P_T = "/native/device-tracking/policy/limit/address-count"
P_U = "/native/vlan/access-log/maxflow"
P_V = "/native/vlan/access-log/ratelimit"
P_W = "/native/vlan/configuration/member/evpn-instance/vni"
P_X = "/native/vlan/filter/vlan-lists"
P_Y = "/native/cef/table/consistency-check/ipv4/type/scan-rib-ios/scan-opt/count"
P_Z = "/native/device-tracking/tracking/retry-interval"
P_AA = "/native/vlan/access-log/threshold"
P_AB = "/native/device-tracking/policy/limit/address-count-config/ipv4-per-mac/address-count"
P_AC = "/native/vlan/configuration/member/evpn-instance/evpn-instance"
P_AD = "/native/vlan/configuration/member/vni"
P_AE = "/native/vlan/configuration/vlan-id"
P_AF = "/native/device-tracking/policy/limit/address-count-config/ipv6-per-mac/address-count"
P_AG = "/native/cef/table/consistency-check/ipv6/type/scan-lc-rp/scan-opt/count"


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


A = "The cef ipv4 auto-repair delay"
B = "The cef ipv4 auto-repair holddown"
C = "The cef ipv4 scan-ios-rib count"
D = "The cef ipv4 scan-ios-rib period"
E = "The cef ipv6 auto-repair delay"
F = "The cef ipv6 auto-repair holddown"
G = "The cef ipv6 scan-ios-rib count"
H = "The cef rate-monitor-period"
I = "The cef ipv4 scan-lc-rp count"
J = "The cef ipv4 scan-lc-rp period"
K = "The cef ipv4 scan-rp-lc count"
L = "The cef ipv4 scan-rp-lc period"
M = "The device-tracking max-entries entry limit"
N = "The device-tracking max-entries mac-limit"
O = "The device-tracking max-entries port-limit"
Pp = "The device-tracking max-entries vlan-limit"
Q = "The device-tracking binding down-lifetime seconds"
R = "The device-tracking binding reachable-lifetime seconds"
S = "The device-tracking binding stale-lifetime seconds"
T = "The device-tracking policy address-count"
U = "The vlan access-log maxflow"
V = "The vlan access-log ratelimit"
W = "The vlan evpn-instance vni"
X = "The vlan filter vlan-lists value"
Y = "The cef ipv4 scan-rib-ios count"
Z = "The device-tracking retry-interval"
AA = "The vlan access-log threshold"
AB = "The device-tracking ipv4-per-mac address-count"
AE = "The vlan configuration vlan-id"
AF = "The device-tracking ipv6-per-mac address-count"
AG = "The cef ipv6 scan-lc-rp count"
PA = "vlan configuration member evpn-instance value"
PB = "vlan configuration member vni value"


def _rs_profiles77():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P231", "cef ipv4 standard", [
        _rule("cef ipv4 auto-repair delay must not exceed 120", P_A,
              _capq("P231", 1, A, [10,20,50,100,119,120,121,200,300,120,75,120,121,15,90], 120)),
        _rule("cef ipv4 auto-repair holddown must be at least 600", P_B,
              _floorq("P231", 2, B, [300,400,500,599,600,601,1000,3000,600,600,599,600,1500,301,900], 600)),
        _rule("cef ipv4 scan-ios-rib count must be a multiple of 100", P_C,
              _multq("P231", 3, C, [100,200,500,1000,10000,2,50,99,101,1000,300,7000,150,10000,1000], 100)),
        _rule("cef ipv4 scan-ios-rib period must be exactly 300", P_D,
              _exactq("P231", 4, D, [300,30,300,300,299,300,301,3600,300,100,300,600,300,300,60], 300)),
    ])
    prof("P232", "cef ipv6 and rate standard", [
        _rule("cef ipv6 auto-repair delay must be at least 30", P_E,
              _floorq("P232", 1, E, [10,20,29,30,31,50,100,300,30,30,29,30,150,11,90], 30)),
        _rule("cef ipv6 auto-repair holddown must not exceed 1800", P_F,
              _capq("P232", 2, F, [300,500,1000,1799,1800,1801,2500,3000,1800,900,1800,2000,301,1801,1200], 1800)),
        _rule("cef ipv6 scan-ios-rib count must be a multiple of 50", P_G,
              _multq("P232", 3, G, [50,100,250,500,1000,2,49,51,5000,10000,50,300,75,10000,1000], 50)),
        _rule("cef rate-monitor-period must be exactly 15", P_H,
              _exactq("P232", 4, H, [15,1,15,15,14,15,16,60,15,5,15,30,15,15,2], 15)),
    ])
    prof("P233", "cef scan standard", [
        _rule("cef ipv4 scan-lc-rp count must not exceed 5000", P_I,
              _capq("P233", 1, I, [2,100,1000,4999,5000,5001,7500,10000,5000,2500,5000,6000,3,5001,4000], 5000)),
        _rule("cef ipv4 scan-lc-rp period must be at least 60", P_J,
              _floorq("P233", 2, J, [30,40,59,60,61,100,600,3600,60,60,59,60,900,31,300], 60)),
        _rule("cef ipv4 scan-rp-lc count must be a multiple of 250", P_K,
              _multq("P233", 3, K, [250,500,1000,5000,10000,2,249,251,2500,7500,250,300,125,10000,1000], 250)),
        _rule("cef ipv4 scan-rp-lc period must be exactly 600", P_L,
              _exactq("P233", 4, L, [600,30,600,600,599,600,601,3600,600,300,600,900,600,600,60], 600)),
    ])
    prof("P234", "device-tracking binding standard", [
        _rule("device-tracking max-entries entry must not exceed 500000", P_M,
              _capq("P234", 1, M, [1,100,1000,499999,500000,500001,750000,1000000,500000,250000,500000,600000,2,500001,400000], 500000)),
        _rule("device-tracking max-entries mac-limit must be at least 1000", P_N,
              _floorq("P234", 2, N, [1,100,999,1000,1001,5000,50000,100000,1000,1000,999,1000,10000,2,5000], 1000)),
        _rule("device-tracking max-entries port-limit must be a multiple of 1000", P_O,
              _multq("P234", 3, O, [1000,2000,5000,10000,100000,1,999,1001,50000,90000,1000,3000,1500,100000,1000], 1000)),
        _rule("device-tracking max-entries vlan-limit must be exactly 100000", P_P,
              _exactq("P234", 4, Pp, [100000,1,100000,100000,99999,100000,100001,200000,100000,50000,100000,150000,100000,100000,10], 100000)),
    ])
    prof("P235", "device-tracking lifetime standard", [
        _rule("device-tracking binding down-lifetime seconds must not exceed 3600", P_Q,
              _capq("P235", 1, Q, [1,100,1000,3599,3600,3601,7200,86400,3600,1800,3600,4000,2,3601,2700], 3600)),
        _rule("device-tracking binding reachable-lifetime seconds must be at least 7200", P_R,
              _floorq("P235", 2, R, [1,100,1000,7199,7200,7201,10000,86400,7200,7200,7199,7200,14400,2,10800], 7200)),
        _rule("device-tracking binding stale-lifetime seconds must be a multiple of 3600", P_S,
              _multq("P235", 3, S, [3600,7200,10800,43200,86400,1,3599,3601,1800,14400,3600,25200,100,86400,21600], 3600)),
        _rule("device-tracking policy address-count must be exactly 16000", P_T,
              _exactq("P235", 4, T, [16000,1,16000,16000,15999,16000,16001,32000,16000,8000,16000,24000,16000,16000,100], 16000)),
    ])
    prof("P236", "vlan standard", [
        _rule("vlan access-log maxflow must not exceed 1024", P_U,
              _capq("P236", 1, U, [0,100,1000,1023,1024,1025,1500,2048,1024,512,1024,2000,1,1025,768], 1024)),
        _rule("vlan access-log ratelimit must be at least 100", P_V,
              _floorq("P236", 2, V, [10,50,99,100,101,500,1000,5000,100,100,99,100,2500,11,750], 100)),
        _rule("vlan evpn-instance vni must be a multiple of 4096", P_W,
              _multq("P236", 3, W, [4096,8192,12288,40960,819200,4097,5000,10000,16384,32768,4096,65536,5001,16777215,8192], 4096)),
        _rule("vlan filter vlan-lists must be exactly 100", P_X,
              _exactq("P236", 4, X, [100,1,100,100,99,100,101,4094,100,50,100,200,100,100,10], 100)),
    ])
    return P


def _rs_profiles_holdout():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P237", "cef and device-tracking holdout standard", [
        _rule("cef ipv4 scan-rib-ios count must be at least 100", P_Y,
              _floorq("P237", 1, Y, [2,50,99,100,101,500,1000,10000,100,100,99,100,5000,3,250], 100)),
        _rule("device-tracking retry-interval must not exceed 600", P_Z,
              _capq("P237", 2, Z, [1,100,300,599,600,601,1000,3600,600,300,600,900,2,601,450], 600)),
        _rule("vlan access-log threshold must be a multiple of 1000000", P_AA,
              _multq("P237", 3, AA, [1000000,2000000,5000000,100000000,2000000000,1,999999,1000001,500000000,1500000000,1000000,3000000,123456,2147483647,10000000], 1000000)),
        _rule("device-tracking ipv4-per-mac address-count must be exactly 500", P_AB,
              _exactq("P237", 4, AB, [500,1,500,500,499,500,501,1000,500,250,500,750,500,500,10], 500)),
    ])
    prof("P238", "vlan holdout standard", [
        _rule("the vlan configuration member evpn-instance must be below the vlan configuration member vni", [P_AC, P_AD],
              _pairq("P238", 1, PA, PB,
                     [(100,4096),(4096,4096),(60000,5000),(100,9000),(65535,65535),(1000,5000),(5000,4096),(1,16777215),(2000,5000),(9000,5000),(300,5000),(9000,8000),(250,4350),(60000,10000),(4000,4097)])),
        _rule("vlan configuration vlan-id must not exceed 2000", P_AE,
              _capq("P238", 2, AE, [1,100,1000,1999,2000,2001,3000,4094,2000,1000,2000,2500,2,2001,1500], 2000)),
        _rule("device-tracking ipv6-per-mac address-count must be at least 100", P_AF,
              _floorq("P238", 3, AF, [1,50,99,100,101,500,1000,999,100,100,99,100,250,2,750], 100)),
        _rule("cef ipv6 scan-lc-rp count must be a multiple of 200", P_AG,
              _multq("P238", 4, AG, [200,400,1000,5000,10000,2,199,201,2000,8000,200,600,150,10000,1000], 200)),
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
    if not batch_guard("rs_cefvlan", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = _rs_records(_rs_profiles77(), "V77-RS", "rs77",
                          "template_instance_v77", facts, revs)
    records, n_dedup = dedupe(records, all_prompts(
        exclude=PARTS / "rs_cefvlan.jsonl"))
    assert_train_clean(records, "rs_cefvlan")
    assign_splits(records, quota=24)
    write_part("rs_cefvlan", records)
    return report("rs_cefvlan", {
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
    out = _rs_records(_rs_profiles_holdout(), "V77-HRS", "hrs77",
                      "template_instance_v77_holdout", facts, revs)
    for r in out:
        r["split"] = "held_out_v77"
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
PART_NAMES = ("rs_cefvlan",)


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v77 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v77]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v77 parts")
    train_add = sorted((r for r in all_v77 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v77 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v77_additions.jsonl", train_add),
                        ("dev_v77_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/tmp/v77cov/{out_name}")
        cov_out.parent.mkdir(parents=True, exist_ok=True)
        cmd = [sys.executable, str(HERE / "v3_coverage.py"),
               "--cache", str(V4.COV_CACHE),
               "--files"] + [str(f) for f in files] + \
              ["--out", str(cov_out)]
        subprocess.run(cmd, check=True, capture_output=True,
                       text=True)
        return json.loads(cov_out.read_text())

    base_files = [CORPUS / "train_v3_combined.jsonl"]
    for n in range(4, 77):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before77.json")
    after = coverage(base_files + [CORPUS / "train_v77_additions.jsonl",
                                   CORPUS / "dev_v77_additions.jsonl"],
                     "after77.json")
    addendum = {
        "corpus":  "v77 additions (tranche 75, DEPTH, RS, "
                   "cef + device-tracking + vlan profiles P231-P236 only; "
                   "train/dev only; benchmark v1, corpora v1-v76 "
                   "and holdouts v3-v76 frozen, untouched; no new "
                   "combined file — the v3 combined train remains "
                   "the checkpoint)",
        "generator": "gen_corpus_v77.py",
        "plan": "yang-learn/CORPUS_V77_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V77_LOG.md",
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
        "held_out_v77": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v77.jsonl",
            "overlap":  "zero prompts shared with any v1-v77 "
                        "train/dev file, holdout-v3..v76 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v77_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68248,
            "before_v77_raw": before["covered_strict_count"],
            "before_v77_normalized":
                before["covered_strict_normalized"],
            "with_v77_additions_raw": after["covered_strict_count"],
            "with_v77_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note":  "not computed in this build (same as v4-v76): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "RS verdicts via in-generator declarative "
                      "predicates over pyang facts (v3-v5, v23, "
                      "v25, v27, v29, v31, v33, v44, v46, v62, v64, "
                      "v66, v68, v70, v73, v75 method); every batch independently "
                      "verified by fresh checker code "
                      "(verify_v77_rs.py, verify_v77_holdout.py) "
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
            "(probed 2026-12-04 in v61/v65/v76). Extending the library requires "
            "re-validating all prior verdicts and was NOT done.",
            "VRF_DEF_MUST: static routes under ip/route/vrf "
            "require a full /native/vrf definition subtree to "
            "satisfy a cross-tree must; VRF route variants remain "
            "out of IV/SR/TE scope.",
            "NO_RENDERER: no deterministic CLI renderer exists "
            "for the new families, so PV was skipped for them."]}
    (CORPUS / "manifest_v77_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v77": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "rs_cefvlan": gen_rs}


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
