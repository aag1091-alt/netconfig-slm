#!/usr/bin/env python3
"""Corpus v89 generator — DEPTH tranche 87 (RS, errdisable + pnp + system + mac + service-template + mac-address-table + username profiles).

Plan: yang-learn/CORPUS_V89_PLAN.md. Corpus v1–v88 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v89/*.jsonl,
corpus/holdout_v89.jsonl, corpus/train_v89_additions.jsonl,
corpus/dev_v89_additions.jsonl, corpus/manifest_v89_addendum.json.

RS method is v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44/v46/v62/
v64/v66/v68/v70/v73/v75/v77/v79/v81/v83/v85/v87's, unchanged: hand-authored
deployment profiles (P279–P284 train, P285/P286 holdout) embedded
in the prompt; each rule is a declarative predicate over
errdisable/pnp/system/mac/service-template/mac-address-table/username leaves whose base facts come ONLY
from pyang (wide load, via
gen_corpus_v4.wide_facts). Source modules are resolved through
the transparent-to-full path index with a src_modules_any
fallback (the v45 _src_for pattern). Profile verdicts are
computed by the in-generator predicates and re-evaluated
independently by verify_v89_rs.py / verify_v89_holdout.py (fresh
code that parses the rule text and tested value(s) back out of
each prompt). Holdout-v89 (P285/P286) is generated BEFORE the
train part and its profile ids never appear in train/dev
(asserted). Every profile targets at least four DISTINCT leaves
(the v23 P32 collision lesson). Supply note (plan §1): the v88
GO set carries 36 range classes, so the 24 train rules use 25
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
PARTS = CORPUS / "parts_v89"
HOLDOUT_FILE = CORPUS / "holdout_v89.jsonl"

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v89_" not in p.name and p.name != "holdout_v89.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v89":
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
    """Holdout profiles P285/P286 never appear in train/dev."""
    for r in records:
        blob = r["prompt"] + r["completion"]
        for pid in ("P285", "P286"):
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



# ------------------------------------------------- v88 paths
# The 25 train rule leaves (plan §1), transparent paths verbatim
# from CORPUS_V88_PLAN.md §1. v89 profiles target all 25 in train.
P_A = "/native/errdisable/flap-setting/cause/dtp-flap/max-flaps"
P_B = "/native/errdisable/flap-setting/cause/dtp-flap/time"
P_C = "/native/errdisable/flap-setting/cause/link-flap/max-flaps"
P_D = "/native/errdisable/flap-setting/cause/link-flap/time"
P_E = "/native/errdisable/recovery/interval"
P_F = "/native/pnp/profile/transport/http/host/port"
P_G = "/native/pnp/profile/transport/http/ipv4/port"
P_H = "/native/pnp/profile/transport/http/ipv6/port"
P_I = "/native/pnp/startup-vlan"
P_J = "/native/system/mtu/jumbo"
P_K = "/native/system/mtu/size"
P_L = "/native/system/environment/temperature/threshold/yellow/delta-value"
P_M = "/native/system/security/mode/warning/periodicity"
P_N = "/native/mac/address-table/learning/vlan"
P_O = "/native/mac/address-table/notification/change/history-size"
P_P = "/native/mac/address-table/notification/change/interval"
P_Q = "/native/mac/address-table/notification/threshold/limit/percentage"
P_R = "/native/service-template/absolute-timer"
P_S = "/native/service-template/inactivity-timer/value"
P_T = "/native/service-template/sgt"
P_U = "/native/mac-address-table/limit/bdomain/maximum"
P_V = "/native/mac/address-table/notification/threshold/interval"
P_W = "/native/mac/address-table/notification/threshold/limit/interval"
P_X = "/native/username/privilege"
P_Y = "/native/service-template/vlan"


A = "The errdisable dtp max-flaps"
B = "The errdisable dtp time"
C = "The errdisable link max-flaps"
D = "The errdisable link time"
E = "The errdisable recovery interval"
F = "The pnp http host port"
G = "The pnp http ipv4 port"
H = "The pnp http ipv6 port"
I = "The pnp startup-vlan"
J = "The system mtu jumbo"
K = "The system mtu size"
L = "The system temperature delta"
M = "The system warning periodicity"
N = "The mac learning vlan"
O = "The mac change history-size"
Pp = "The mac change interval"
Q = "The mac threshold limit percentage"
R = "The service-template absolute-timer"
S = "The service-template inactivity-timer"
T = "The service-template sgt"
U = "The mac-address-table limit maximum"
X = "The username privilege"
Y = "The service-template vlan"
PA = "mac notification threshold interval value"
PB = "mac notification threshold limit interval value"
PC = "service-template vlan value"
PD = "mac learning vlan value"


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


A = "The archive logging size"
B = "The archive maximum"
C = "The archive time-period"
D = "The exception crashinfo buffersize"
E = "The exception crashinfo files"
F = "The memory chunk threshold"
G = "The memory low-watermark IO"
H = "The memory low-watermark processor"
I = "The memory reserve memory-range"
J = "The memory history table"
K = "The process cpu history"
L = "The process entry-range"
M = "The process entry size"
N = "The scheduler interrupt-time"
O = "The scheduler process-time"
Pp = "The scheduler interval"
Q = "The scheduler netinput"
R = "The service counters age"
S = "The service heartbeat fatal-count"
T = "The service heartbeat interrupt-interval"
V = "The service heartbeat transmit-interval"
W = "The service heartbeat warning-timeout"
X = "The process interrupt rising cpu-range"
Y = "The process total falling interval"
PA = "service heartbeat interrupt-max value"
PB = "service heartbeat warning-timeout value"
PC = "memory low-watermark IO value"
PD = "memory low-watermark processor value"


def _rs_profiles89():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P279", "errdisable standard", [
        _rule("errdisable dtp max-flaps must not exceed 50", P_A,
              _capq("P279", 1, A, [1,10,25,49,50,51,75,100,50,30,50,51,5,51,40], 50)),
        _rule("errdisable dtp time must be at least 10", P_B,
              _floorq("P279", 2, B, [1,2,9,10,11,60,120,10,10,9,10,90,3,11,30], 10)),
        _rule("errdisable link max-flaps must be a multiple of 10", P_C,
              _multq("P279", 3, C, [10,20,50,100,90,1,3,15,40,70,10,30,25,99,60], 10)),
        _rule("errdisable link time must be exactly 60", P_D,
              _exactq("P279", 4, D, [60,1,60,60,59,60,61,120,60,30,60,90,60,60,2], 60)),
    ])
    prof("P280", "pnp standard", [
        _rule("pnp http host port must not exceed 10000", P_F,
              _capq("P280", 1, F, [1,80,443,9999,10000,10001,20000,65535,10000,8080,10000,10001,22,10001,5000], 10000)),
        _rule("pnp http ipv4 port must be at least 1024", P_G,
              _floorq("P280", 2, G, [1,80,1023,1024,1025,8080,65535,1024,1024,1023,1024,10000,100,1025,5000], 1024)),
        _rule("pnp http ipv6 port must be a multiple of 100", P_H,
              _multq("P280", 3, H, [100,200,500,1000,65500,1,99,150,5000,12300,100,700,250,65535,900], 100)),
        _rule("pnp startup-vlan must be exactly 100", P_I,
              _exactq("P280", 4, I, [100,2,100,100,99,100,101,4094,100,50,100,200,100,100,3], 100)),
    ])
    prof("P281", "system standard", [
        _rule("system mtu jumbo must not exceed 8000", P_J,
              _capq("P281", 1, J, [1500,2000,4000,7999,8000,8001,8500,9000,8000,6000,8000,8001,1600,8001,7000], 8000)),
        _rule("system mtu size must be at least 2000", P_K,
              _floorq("P281", 2, K, [1500,1600,1999,2000,2001,5000,9216,2000,2000,1999,2000,8000,1700,2001,3000], 2000)),
        _rule("system temperature delta must be a multiple of 5", P_L,
              _multq("P281", 3, L, [5,10,15,20,25,6,7,9,11,13,5,20,8,24,15], 5)),
        _rule("system warning periodicity must be exactly 168", P_M,
              _exactq("P281", 4, M, [168,24,168,168,167,168,169,720,168,100,168,336,168,168,25], 168)),
    ])
    prof("P282", "mac standard", [
        _rule("mac learning vlan must not exceed 2000", P_N,
              _capq("P282", 1, N, [1,10,100,1999,2000,2001,3000,4094,2000,1000,2000,2001,5,2001,1500], 2000)),
        _rule("mac change history-size must be at least 100", P_O,
              _floorq("P282", 2, O, [0,1,99,100,101,250,500,100,100,99,100,300,10,101,200], 100)),
        _rule("mac change interval must be a multiple of 1000", P_P,
              _multq("P282", 3, Pp, [0,1000,2000,5000,100000,1,999,1500,50000,123000,0,7000,2500,2147483000,9000], 1000)),
        _rule("mac threshold limit percentage must be exactly 50", P_Q,
              _exactq("P282", 4, Q, [50,0,50,50,49,50,51,100,50,25,50,75,50,50,1], 50)),
    ])
    prof("P283", "service-template standard", [
        _rule("service-template absolute-timer must not exceed 1000000", P_R,
              _capq("P283", 1, R, [1,100,1000,999999,1000000,1000001,5000000,1073741823,1000000,500000,1000000,1000001,10,1000001,750000], 1000000)),
        _rule("service-template inactivity-timer must be at least 1000", P_S,
              _floorq("P283", 2, S, [1,100,999,1000,1001,5000,65535,1000,1000,999,1000,10000,50,1001,2000], 1000)),
        _rule("service-template sgt must be a multiple of 100", P_T,
              _multq("P283", 3, T, [100,200,500,1000,65500,2,99,150,5000,12300,100,700,250,65519,900], 100)),
        _rule("mac-address-table limit maximum must be exactly 8000", P_U,
              _exactq("P283", 4, U, [8000,0,8000,8000,7999,8000,8001,16000,8000,4000,8000,12000,8000,8000,100], 8000)),
    ])
    prof("P284", "mixed relation standard", [
        _rule("the mac notification threshold interval must be below the mac notification threshold limit interval", [P_V, P_W],
              _pairq("P284", 1, PA, PB,
                     [(120,1000),(5000,5000),(10000,5000),(3000,20000),(120,1000000),(1000000,120),(15000,15000),(7000,28000),(28000,7000),(2000,3000),(100000,200000),(200000,100000),(4000,4000),(1000,15000),(20000,45000)])),
        _rule("username privilege must be at least 10", P_X,
              _floorq("P284", 2, X, [0,1,9,10,11,14,15,10,10,9,10,12,2,11,13], 10)),
        _rule("service-template vlan must be a multiple of 10", P_Y,
              _multq("P284", 3, Y, [10,20,50,100,4090,1,3,15,40,70,10,30,25,4094,60], 10)),
        _rule("errdisable recovery interval must be exactly 3600", P_E,
              _exactq("P284", 4, E, [3600,30,3600,3600,3599,3600,3601,86400,3600,1800,3600,7200,3600,3600,60], 3600)),
    ])
    return P


def _rs_profiles_holdout():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P285", "holdout standard", [
        _rule("errdisable dtp max-flaps must be at least 20", P_A,
              _floorq("P285", 1, A, [1,5,19,20,21,50,100,20,20,19,20,75,2,21,30], 20)),
        _rule("pnp http host port must be at least 5000", P_F,
              _floorq("P285", 2, F, [1,80,4999,5000,5001,8080,65535,5000,5000,4999,5000,10000,443,5001,6000], 5000)),
        _rule("system mtu jumbo must be a multiple of 500", P_J,
              _multq("P285", 3, J, [1500,2000,2500,3000,9000,1501,1600,1750,4000,4500,1500,5500,1999,8750,6000], 500)),
        _rule("mac change history-size must be exactly 250", P_O,
              _exactq("P285", 4, O, [250,0,250,250,249,250,251,500,250,125,250,300,250,250,10], 250)),
    ])
    prof("P286", "holdout relation standard", [
        _rule("the service-template vlan must be below the mac learning vlan", [P_Y, P_N],
              _pairq("P286", 1, PC, PD,
                     [(1,2000),(500,500),(1000,500),(300,2000),(1,4094),(4094,1),(1500,1500),(700,2800),(2800,700),(200,300),(1000,2000),(2000,1000),(400,400),(100,1500),(2000,3000)])),
        _rule("errdisable recovery interval must not exceed 43200", P_E,
              _capq("P286", 2, E, [30,100,3600,43199,43200,43201,60000,86400,43200,21600,43200,43201,50,43201,20000], 43200)),
        _rule("username privilege must be a multiple of 5", P_X,
              _multq("P286", 3, X, [0,5,10,15,5,1,3,7,9,12,0,10,2,14,15], 5)),
        _rule("mac-address-table limit maximum must not exceed 12000", P_U,
              _capq("P286", 4, U, [0,100,4000,11999,12000,12001,14000,16000,12000,8000,12000,12001,10,12001,10000], 12000)),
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
    if not batch_guard("rs_sys", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = _rs_records(_rs_profiles89(), "V89-RS", "rs89",
                          "template_instance_v89", facts, revs)
    records, n_dedup = dedupe(records, all_prompts(
        exclude=PARTS / "rs_sys.jsonl"))
    assert_train_clean(records, "rs_sys")
    assign_splits(records, quota=24)
    write_part("rs_sys", records)
    return report("rs_sys", {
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
    out = _rs_records(_rs_profiles_holdout(), "V89-HRS", "hrs89",
                      "template_instance_v89_holdout", facts, revs)
    for r in out:
        r["split"] = "held_out_v89"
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
PART_NAMES = ("rs_sys",)


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v89 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v89]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v89 parts")
    train_add = sorted((r for r in all_v89 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v89 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v89_additions.jsonl", train_add),
                        ("dev_v89_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/home/hatch/workspace/goals/small-ai-model-for-networking/hidden_files/v89cov/{out_name}")
        cov_out.parent.mkdir(parents=True, exist_ok=True)
        cmd = [sys.executable, str(HERE / "v3_coverage.py"),
               "--cache", str(V4.COV_CACHE),
               "--files"] + [str(f) for f in files] + \
              ["--out", str(cov_out)]
        subprocess.run(cmd, check=True, capture_output=True,
                       text=True)
        return json.loads(cov_out.read_text())

    base_files = [CORPUS / "train_v3_combined.jsonl"]
    for n in range(4, 89):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before89.json")
    after = coverage(base_files + [CORPUS / "train_v89_additions.jsonl",
                                   CORPUS / "dev_v89_additions.jsonl"],
                     "after89.json")
    addendum = {
        "corpus":  "v89 additions (tranche 87, DEPTH, RS, "
                   "errdisable + pnp + system + mac + service-template + mac-address-table + username profiles P279-P284 only; "
                   "train/dev only; benchmark v1, corpora v1-v88 "
                   "and holdouts v3-v88 frozen, untouched; no new "
                   "combined file — the v3 combined train remains "
                   "the checkpoint)",
        "generator": "gen_corpus_v89.py",
        "plan": "yang-learn/CORPUS_V89_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V89_LOG.md",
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
        "held_out_v89": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v89.jsonl",
            "overlap":  "zero prompts shared with any v1-v89 "
                        "train/dev file, holdout-v3..v88 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v89_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68248,
            "before_v89_raw": before["covered_strict_count"],
            "before_v89_normalized":
                before["covered_strict_normalized"],
            "with_v89_additions_raw": after["covered_strict_count"],
            "with_v89_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note":  "not computed in this build (same as v4-v88): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "RS verdicts via in-generator declarative "
                      "predicates over pyang facts (v3-v5, v23, "
                      "v25, v27, v29, v31, v33, v44, v46, v62, v64, "
                      "v66, v68, v70, v73, v75, v77, v79, v81, v83, v85, v87 method); every batch independently "
                      "verified by fresh checker code "
                      "(verify_v89_rs.py, verify_v89_holdout.py) "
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
            "Cisco-IOS-XE-track (v78), and the three direct radius-server leaves fail as plain members of their own container (v80), and the five snmp pimstdmib period leaves fail on the Cisco-IOS-XE-multicast:pimstdmib member (v84), and all 19 buffers candidates fail (v86), and the four mac classes and two system mmode classes fail (v88). Extending the library requires "
            "re-validating all prior verdicts and was NOT done.",
            "VRF_DEF_MUST: static routes under ip/route/vrf "
            "require a full /native/vrf definition subtree to "
            "satisfy a cross-tree must; VRF route variants remain "
            "out of IV/SR/TE scope.",
            "NO_RENDERER: no deterministic CLI renderer exists "
            "for the new families, so PV was skipped for them."]}
    (CORPUS / "manifest_v89_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v89": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "rs_sys": gen_rs}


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
