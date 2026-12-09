#!/usr/bin/env python3
"""Corpus v165 generator — DEPTH tranche 162 (RS, AppGigabitEthernet interface-native profiles).

Plan: yang-learn/CORPUS_V165_PLAN.md. Corpus v1–v164 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v165/*.jsonl,
corpus/holdout_v165.jsonl, corpus/train_v165_additions.jsonl,
corpus/dev_v165_additions.jsonl, corpus/manifest_v165_addendum.json.

RS method is v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44/v46/v62/
v64/v66/v68/v70/v73/v75/v77/v79/v81/v83/v85/v87/v89/v91's, unchanged:
hand-authored deployment profiles (P575–P580 train, P581/P582
holdout) embedded in the prompt; each rule is a declarative
predicate over AppGigabitEthernet leaves whose base facts come ONLY from
pyang (wide load, via gen_corpus_v4.wide_facts). Source modules
are resolved through the transparent-to-full path index with a
src_modules_any fallback (the v45 _src_for pattern). Profile
verdicts are computed by the in-generator predicates and
re-evaluated independently by verify_v165_rs.py /
verify_v165_holdout.py (fresh code that parses the rule text and
tested value(s) back out of each prompt). Holdout-v165 (P581/P582)
is generated BEFORE the train part and its profile ids never
appear in train/dev (asserted). Every profile targets at least
four DISTINCT leaves (the v23 P32 collision lesson). Supply note
(plan §1): the v164 GO set carries 86 range classes, so the 24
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
PARTS = CORPUS / "parts_v165"
HOLDOUT_FILE = CORPUS / "holdout_v165.jsonl"

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v165_" not in p.name and p.name != "holdout_v165.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v165":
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
    """Holdout profiles P581/P582 never appear in train/dev."""
    for r in records:
        blob = r["prompt"] + r["completion"]
        for pid in ("P581", "P582"):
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


# ------------------------------------------------- v164 paths
# The 24 train rule leaves (plan §1), transparent paths verbatim
# from CORPUS_V165_PLAN.md §1 / the v164 classes() table
# (all 24 leaves carried from v155; the cts leaf is present
# under AppGigabitEthernet, per plan §1 — no substitution).
P_A = "/native/interface/AppGigabitEthernet/access-session/limit/max-limit"
P_B = "/native/interface/AppGigabitEthernet/carrier-delay/msec"
P_C = "/native/interface/AppGigabitEthernet/carrier-delay/seconds"
P_D = "/native/interface/AppGigabitEthernet/channel-group/link"
P_E = "/native/interface/AppGigabitEthernet/cts/manual/policy/static/sgt"
P_F = "/native/interface/AppGigabitEthernet/energywise/level/range"
P_G = "/native/interface/AppGigabitEthernet/evpn/ethernet-segment/df-election-new/df-wait-time/msec"
P_H = "/native/interface/AppGigabitEthernet/evpn/ethernet-segment/df-election-new/preempt-time"
P_I = "/native/interface/AppGigabitEthernet/l2protocol-tunnel/drop-threshold/cdp/pps_num"
P_J = "/native/interface/AppGigabitEthernet/l2protocol-tunnel/shutdown-threshold/stp/pps_num"
P_K = "/native/interface/AppGigabitEthernet/lacp/port-priority"
P_L = "/native/interface/AppGigabitEthernet/lisp/mobility/liveness/ttl"
P_M = "/native/interface/AppGigabitEthernet/mpls/ldp/igp/sync/delay"
P_N = "/native/interface/AppGigabitEthernet/pagp/timer"
P_O = "/native/interface/AppGigabitEthernet/plim/qos/input/policer/bandwidth/bandwidth-value"
P_P = "/native/interface/AppGigabitEthernet/plim/qos/input/weight"
P_Q = "/native/interface/AppGigabitEthernet/pnp/startup-vlan"
P_R = "/native/interface/AppGigabitEthernet/srr-queue/bandwidth/share/weight1"
P_S = "/native/interface/AppGigabitEthernet/switchport-config/switchport/port-security-config/port-security/aging/time"
P_T = "/native/interface/AppGigabitEthernet/switchport-config/switchport/port-security-config/port-security/maximum-address-config/maximum/maximum"
P_U = "/native/interface/AppGigabitEthernet/switchport-config/switchport/priority/extend/cos"
P_V = "/native/interface/AppGigabitEthernet/switchport-config/switchport/private-vlan/host-association/primary-range"
P_W = "/native/interface/AppGigabitEthernet/switchport-config/switchport/trunk/native/vlan/vlan-id"
P_X = "/native/interface/AppGigabitEthernet/xconnect/vcid"

A = "The access-session max-limit"
B = "The carrier-delay msec"
C = "The carrier-delay seconds"
D = "The channel-group link"
E = "The cts sgt"
F = "The energywise range"
G = "The evpn df-wait msec"
H = "The evpn preempt-time"
I = "The l2protocol cdp drop-threshold"
J = "The l2protocol stp shutdown-threshold"
K = "The lacp port-priority"
L = "The lisp liveness ttl"
M = "The mpls sync delay"
N = "The pagp timer"
O = "The plim policer bandwidth"
Pp = "The plim weight"
Q = "The pnp startup-vlan"
R = "The srr-queue weight1"
S = "The port-security aging time"
T = "The port-security maximum"
U = "The switchport extend cos"
V = "The private-vlan primary-range"
W = "The trunk native vlan-id"
X = "The xconnect vcid"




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


def _rs_profiles165():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P575", "AppGigabitEthernet access and carrier standard", [
        _rule("access-session max-limit must not exceed 32768", P_A,
              _capq("P575", 1, A, [1,100,1000,32767,32768,32769,40000,65535,32768,16000,32768,32769,10,32769,20000], 32768)),
        _rule("carrier-delay msec must be at least 100", P_B,
              _floorq("P575", 2, B, [0,10,99,100,101,500,1000,100,100,99,100,750,1,101,250], 100)),
        _rule("carrier-delay seconds must be a multiple of 10", P_C,
              _multq("P575", 3, C, [0,10,20,30,60,1,3,15,40,55,0,20,7,25,50], 10)),
        _rule("channel-group link must be exactly 2", P_D,
              _exactq("P575", 4, D, [2,1,2,2,3,2,4,1,2,3,2,4,2,2,1], 2)),
    ])
    prof("P576", "AppGigabitEthernet security and energy standard", [
        _rule("cts sgt must not exceed 32768", P_E,
              _capq("P576", 1, E, [2,100,1000,32760,32768,32769,40000,65521,32768,16000,32768,40000,3,50000,20000], 32768)),
        _rule("energywise range must be at least 3", P_F,
              _floorq("P576", 2, F, [0,1,2,3,4,5,10,3,3,2,3,7,0,4,6], 3)),
        _rule("evpn df-wait msec must be a multiple of 100", P_G,
              _multq("P576", 3, G, [100,200,500,900,100,1,99,150,300,700,100,400,250,999,600], 100)),
        _rule("evpn preempt-time must be exactly 1800", P_H,
              _exactq("P576", 4, H, [1800,1,1800,1800,1799,1800,1801,3600,1800,900,1800,2700,1800,1800,2], 1800)),
    ])
    prof("P577", "AppGigabitEthernet tunnel and aggregation standard", [
        _rule("l2protocol cdp drop-threshold must not exceed 2048", P_I,
              _capq("P577", 1, I, [1,100,1000,2047,2048,2049,3000,4096,2048,1024,2048,2049,10,2049,1500], 2048)),
        _rule("l2protocol stp shutdown-threshold must be at least 1000", P_J,
              _floorq("P577", 2, J, [1,100,999,1000,1001,2000,4096,1000,1000,999,1000,3000,50,1001,1500], 1000)),
        _rule("lacp port-priority must be a multiple of 1000", P_K,
              _multq("P577", 3, K, [0,1000,2000,5000,60000,1,999,1500,10000,12300,0,7000,2500,65000,9000], 1000)),
        _rule("lisp liveness ttl must be exactly 128", P_L,
              _exactq("P577", 4, L, [128,2,128,128,127,128,129,255,128,64,128,200,128,128,3], 128)),
    ])
    prof("P578", "AppGigabitEthernet mpls and pagp standard", [
        _rule("mpls sync delay must not exceed 30", P_M,
              _capq("P578", 1, M, [5,10,20,29,30,31,45,60,30,15,30,31,6,31,25], 30)),
        _rule("pagp timer must be at least 60", P_N,
              _floorq("P578", 2, N, [45,50,59,60,61,75,90,60,60,59,60,80,46,61,70], 60)),
        _rule("plim policer bandwidth must be a multiple of 1000000", P_O,
              _multq("P578", 3, O, [1000000,2000000,5000000,10000000,50000000,150000,999999,1500000,20000000,12300000,1000000,7000000,2500000,99000000,9000000], 1000000)),
        _rule("plim weight must be exactly 5000", P_P,
              _exactq("P578", 4, Pp, [5000,40,5000,5000,4999,5000,5001,10000,5000,1000,5000,7500,5000,5000,41], 5000)),
    ])
    prof("P579", "AppGigabitEthernet pnp and queue standard", [
        _rule("pnp startup-vlan must not exceed 1000", P_Q,
              _capq("P579", 1, Q, [2,100,500,999,1000,1001,2000,4094,1000,750,1000,1001,3,1001,800], 1000)),
        _rule("srr-queue weight1 must be at least 100", P_R,
              _floorq("P579", 2, R, [1,10,99,100,101,200,255,100,100,99,100,150,2,101,135], 100)),
        _rule("port-security aging time must be a multiple of 60", P_S,
              _multq("P579", 3, S, [60,120,300,600,1440,1,59,90,720,660,60,180,61,1000,240], 60)),
        _rule("port-security maximum must be exactly 100", P_T,
              _exactq("P579", 4, T, [100,1,100,100,99,100,101,4096,100,50,100,200,100,100,2], 100)),
    ])
    prof("P580", "AppGigabitEthernet switchport standard", [
        _rule("switchport extend cos must not exceed 5", P_U,
              _capq("P580", 1, U, [0,1,2,4,5,6,7,5,5,6,5,3,0,6,4], 5)),
        _rule("private-vlan primary-range must be at least 500", P_V,
              _floorq("P580", 2, V, [2,100,499,500,501,750,1001,500,500,499,500,900,3,501,600], 500)),
        _rule("trunk native vlan-id must be a multiple of 100", P_W,
              _multq("P580", 3, W, [100,200,500,1000,4000,1,99,150,2000,2500,100,700,250,3900,900], 100)),
        _rule("xconnect vcid must not exceed 1000000", P_X,
              _capq("P580", 4, X, [1,100,1000,999999,1000000,1000001,5000000,4294967295,1000000,500000,1000000,1000001,10,1000001,750000], 1000000)),
    ])
    return P


def _rs_profiles_holdout():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P581", "holdout standard", [
        _rule("access-session max-limit must be at least 1000", P_A,
              _floorq("P581", 1, A, [1,100,999,1000,1001,5000,65535,1000,1000,999,1000,10000,2,1001,2000], 1000)),
        _rule("l2protocol cdp drop-threshold must be exactly 4096", P_I,
              _exactq("P581", 2, I, [4096,1,4096,4096,4095,4096,2048,1000,4096,100,4096,2000,4096,4096,10], 4096)),
        _rule("pnp startup-vlan must be a multiple of 10", P_Q,
              _multq("P581", 3, Q, [10,20,50,100,1000,2,9,15,500,1230,10,70,25,4090,90], 10)),
        _rule("port-security aging time must not exceed 720", P_S,
              _capq("P581", 4, S, [1,100,500,719,720,721,1000,1440,720,360,720,721,2,721,600], 720)),
    ])
    prof("P582", "holdout relation standard", [
        _rule("lacp port-priority must not exceed 32767", P_K,
              _capq("P582", 1, K, [0,100,1000,32766,32767,32768,40000,65535,32767,16000,32767,32768,1,32768,20000], 32767)),
        _rule("mpls sync delay must be at least 20", P_M,
              _floorq("P582", 2, M, [5,10,19,20,21,40,60,20,20,19,20,50,6,21,30], 20)),
        _rule("port-security maximum must be a multiple of 10", P_T,
              _multq("P582", 3, T, [10,20,50,100,1000,1,9,15,500,1230,10,70,25,4090,90], 10)),
        _rule("trunk native vlan-id must not exceed 2000", P_W,
              _capq("P582", 4, W, [1,100,1000,1999,2000,2001,3000,4094,2000,1500,2000,2001,2,2001,1750], 2000)),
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
    if not batch_guard("rs_age", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = _rs_records(_rs_profiles165(), "V165-RS", "rs165",
                          "template_instance_v165", facts, revs)
    records, n_dedup = dedupe(records, all_prompts(
        exclude=PARTS / "rs_age.jsonl"))
    assert_train_clean(records, "rs_age")
    assign_splits(records, quota=24)
    write_part("rs_age", records)
    return report("rs_age", {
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
    out = _rs_records(_rs_profiles_holdout(), "V165-HRS", "hrs165",
                      "template_instance_v165_holdout", facts, revs)
    for r in out:
        r["split"] = "held_out_v165"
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
PART_NAMES = ("rs_age",)


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v165 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v165]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v165 parts")
    train_add = sorted((r for r in all_v165 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v165 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v165_additions.jsonl", train_add),
                        ("dev_v165_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/home/hatch/workspace/goals/small-ai-model-for-networking/hidden_files/v165cov/{out_name}")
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
    # v92 added no files (probe-stopped tranche); v93-v164 follow
    for n in (93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115, 116, 117, 118, 119, 120, 121, 122, 123, 124, 125, 126, 127, 128, 129, 130, 131, 132, 133, 134, 135, 136, 137, 138, 139, 140, 141, 142, 143, 144, 145, 146, 147, 148, 149, 150, 151, 152, 153, 154, 155, 156, 157, 158, 159, 160, 161, 162, 163, 164):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before165.json")
    after = coverage(base_files + [CORPUS / "train_v165_additions.jsonl",
                                   CORPUS / "dev_v165_additions.jsonl"],
                     "after165.json")
    addendum = {
        "corpus":  "v165 additions (tranche 162, DEPTH, RS, "
                   "AppGigabitEthernet profiles P575-P580 only; "
                   "train/dev only; benchmark v1, corpora v1-v164 "
                   "and holdouts v3-v164 frozen, untouched; no new "
                   "combined file — the v3 combined train remains "
                   "the checkpoint)",
        "generator": "gen_corpus_v165.py",
        "plan": "yang-learn/CORPUS_V165_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V165_LOG.md",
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
        "held_out_v165": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v165.jsonl",
            "overlap":  "zero prompts shared with any v1-v165 "
                        "train/dev file, holdout-v3..v164 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v165_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68248,
            "before_v165_raw": before["covered_strict_count"],
            "before_v165_normalized":
                before["covered_strict_normalized"],
            "with_v165_additions_raw": after["covered_strict_count"],
            "with_v165_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note":  "not computed in this build (same as v4-v164): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "RS verdicts via in-generator declarative "
                      "predicates over pyang facts (v3-v5, v23, "
                      "v25, v27, v29, v31, v33, v44, v46, v62, v64, "
                      "v66, v68, v70, v73, v75, v77, v79, v81, v83, "
                      "v85, v87, v89, v91, v94, v96, v99, v101, v103, "
                      "v105, v107, v109, v111, v113, v115, v117, v119, "
                      "v121, v123, v125, v127, v129, v131, v133, v135, v137, v139, v141, v143, v145, v147, v149, v151, v153, v155, v157, v159, v161, v163 method); every batch independently "
                      "verified by fresh checker code "
                      "(verify_v165_rs.py, verify_v165_holdout.py) "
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
            "Cisco-IOS-XE-track (v78), and the three direct radius-server leaves fail as plain members of their own container (v80), and the five snmp pimstdmib period leaves fail on the Cisco-IOS-XE-multicast:pimstdmib member (v84), and all 19 buffers candidates fail (v86), and the four mac classes and two system mmode classes fail (v88), and the 83 smaller-subtree classes fail (v90), and the whole /native/ip + /native/ipv6 trees fail (v92), and the 63 NO-GO AppGigabitEthernet classes of the v164 probe fail. Extending the library requires "
            "re-validating all prior verdicts and was NOT done.",
            "VRF_DEF_MUST: static routes under ip/route/vrf "
            "require a full /native/vrf definition subtree to "
            "satisfy a cross-tree must; VRF route variants remain "
            "out of IV/SR/TE scope.",
            "NO_RENDERER: no deterministic CLI renderer exists "
            "for the new families, so PV was skipped for them."]}
    (CORPUS / "manifest_v165_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v165": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "rs_age": gen_rs}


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
