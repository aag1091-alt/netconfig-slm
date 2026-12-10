#!/usr/bin/env python3
"""Corpus v187 generator — DEPTH tranche 184 (RS, Port-channel interface-native profiles).

Plan: yang-learn/CORPUS_V187_PLAN.md. Corpus v1–v186 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v187/*.jsonl,
corpus/holdout_v187.jsonl, corpus/train_v187_additions.jsonl,
corpus/dev_v187_additions.jsonl, corpus/manifest_v187_addendum.json.

RS method is v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44/v46/v62/
v64/v66/v68/v70/v73/v75/v77/v79/v81/v83/v85/v87/v89/v91/v94/v96/
v99/v101/v103/v105/v107/v109/v111/v113/v115/v117/v119/v121/v123/v125/v127/v129/v131/v133/v135/v137/v139/v141/v143/v145/v147/v149/v151/v153/v155/v157/v159/v161/v163/v165/v167/v169/v171/v173/v175/v177/v179/v181/v183/v185's, unchanged:
hand-authored deployment profiles (P663–P668 train, P669/P670
holdout) embedded in the prompt; each rule is a declarative
predicate over Port-channel interface-native leaves whose base
facts come ONLY from pyang (wide load, via gen_corpus_v4.wide_facts
/ the v186 classes() table). Source modules
are resolved through the transparent-to-full path index with a
src_modules_any fallback (the v45 _src_for pattern). Profile
verdicts are computed by the in-generator predicates and
re-evaluated independently by verify_v187_rs.py /
verify_v187_holdout.py (fresh code that parses the rule text and
tested value(s) back out of each prompt). Holdout-v187 (P669/P670)
is generated BEFORE the train part and its profile ids never
appear in train/dev (asserted). Every profile targets at least
four DISTINCT leaves (the v23 P32 collision lesson). Supply note
(plan §1): the v186 GO set carries 79 range classes (78 evidenced
in v186; the lisp nbr-proxy-reply class dropped in full), so the
24 train rules touch 25 leaf-slots over 25 distinct leaves with
no cross-profile reuse; disclosed in the plan.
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
PARTS = CORPUS / "parts_v187"
HOLDOUT_FILE = CORPUS / "holdout_v187.jsonl"

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v187_" not in p.name and p.name != "holdout_v187.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v187":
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
    """Holdout profiles P669/P670 never appear in train/dev."""
    for r in records:
        blob = r["prompt"] + r["completion"]
        for pid in ("P669", "P670"):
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



# ------------------------------------------------- v186 paths
# The 25 RS-targeted range leaves (plan §1), transparent paths
# verbatim from the v186 classes() table (re-verified 2026-12-09).
BASE = "/native/interface/Port-channel"
P_A = BASE + "/backup/interface/CEM-ACR"
P_B = BASE + "/backup/interface/Loopback"
P_C = BASE + "/carrier-delay/msec"
P_D = BASE + "/carrier-delay/seconds"
P_E = BASE + "/cts/manual/policy/static/sgt"
P_F = BASE + "/cts/role-based/sgt-map/sgt"
P_G = BASE + "/l2protocol-tunnel/drop-threshold/cdp/pps_num"
P_H = BASE + "/l2protocol-tunnel/shutdown-threshold/stp/pps_num"
P_I = BASE + "/lacp/max-bundle"
P_J = BASE + "/lacp/min-bundle"
P_K = BASE + "/lisp/mobility/liveness/ttl"
P_L = BASE + "/lisp/silent-host/pre-auth/vlan"
P_M = BASE + "/mlacp/interchassis/group"
P_N = BASE + "/mpls/ldp/igp/sync/delay"
P_O = BASE + "/mpls/traffic-eng/administrative-weight"
P_P = BASE + "/plim/qos/input/policer/bandwidth/bandwidth-value"
P_Q = BASE + "/plim/qos/input/weight"
P_R = BASE + "/srr-queue/bandwidth/share/weight1"
P_S = BASE + "/switchport-config/switchport/port-security-config/port-security/aging/time"
P_T = BASE + "/switchport-config/switchport/port-security-config/port-security/maxcount/max-addresses"
P_U = BASE + "/carrier-delay/down/msec"
P_V = BASE + "/carrier-delay/up/msec"
P_W = BASE + "/uplink-extension/interface/CEM-ACR"
P_X = BASE + "/xconnect/vcid"
P_Y = BASE + "/switchport-config/switchport/trunk/native/vlan/vlan-id"

A = "The port-channel backup cem-acr"
B = "The port-channel backup loopback"
C = "The port-channel carrier-delay msec"
D = "The port-channel carrier-delay seconds"
E = "The port-channel cts manual sgt"
F = "The port-channel cts sgt-map sgt"
G = "The port-channel l2protocol-tunnel drop-threshold cdp pps"
H = "The port-channel l2protocol-tunnel shutdown-threshold stp pps"
I = "The port-channel lacp max-bundle"
J = "The port-channel lacp min-bundle"
K = "The port-channel lisp liveness ttl"
L = "The port-channel lisp silent-host vlan"
M = "The port-channel mlacp group"
N = "The port-channel mpls ldp sync delay"
O = "The port-channel mpls traffic-eng administrative-weight"
P_ = "The port-channel plim policer bandwidth"
Q = "The port-channel plim input weight"
R = "The port-channel srr-queue share weight one"
S = "The port-channel port-security aging time"
T = "The port-channel port-security max-addresses"
U = "The port-channel carrier-delay down msec"
V = "The port-channel carrier-delay up msec"
W = "The port-channel uplink cem-acr"
X = "The port-channel xconnect vcid"
Y_ = "The port-channel trunk native vlan"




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


def _rs_profiles187():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P663", "port-channel backup and carrier standard", [
        _rule("port-channel backup cem-acr must not exceed 200", P_A,
              _capq("P663", 1, A, [0, 10, 100, 199, 200, 201, 250, 255, 200, 150, 200, 201, 5, 201, 175], 200)),
        _rule("port-channel backup loopback must be at least 1000", P_B,
              _floorq("P663", 2, B, [0, 100, 999, 1000, 1001, 5000, 2147483647, 1000, 1000, 999, 1000, 10000, 2, 1001, 2000], 1000)),
        _rule("port-channel carrier-delay msec must not exceed 500", P_C,
              _capq("P663", 3, C, [0, 10, 100, 499, 500, 501, 750, 1000, 500, 250, 500, 501, 5, 501, 375], 500)),
        _rule("port-channel carrier-delay seconds must be a multiple of 5", P_D,
              _multq("P663", 4, D, [0, 5, 10, 25, 60, 1, 7, 13, 20, 35, 15, 40, 59, 33, 50], 5)),
    ])
    prof("P664", "port-channel security and tunnel standard", [
        _rule("port-channel cts manual sgt must not exceed 60000", P_E,
              _capq("P664", 1, E, [2, 100, 1000, 59999, 60000, 60001, 65000, 65521, 60000, 30000, 60000, 60001, 10, 60001, 45000], 60000)),
        _rule("port-channel cts sgt-map sgt must be at least 100", P_F,
              _floorq("P664", 2, F, [2, 10, 99, 100, 101, 1000, 65519, 100, 100, 99, 100, 5000, 3, 101, 500], 100)),
        _rule("port-channel l2protocol-tunnel drop-threshold cdp pps must not exceed 2000", P_G,
              _capq("P664", 3, G, [1, 100, 1000, 1999, 2000, 2001, 3000, 4096, 2000, 1500, 2000, 2001, 10, 2001, 1750], 2000)),
        _rule("port-channel l2protocol-tunnel shutdown-threshold stp pps must be a multiple of 10", P_H,
              _multq("P664", 4, H, [10, 100, 1000, 2000, 4090, 1, 99, 123, 1000, 2010, 10, 500, 77, 4095, 900], 10)),
    ])
    prof("P665", "port-channel lacp and lisp standard", [
        _rule("port-channel lacp max-bundle must not exceed 4", P_I,
              _capq("P665", 1, I, [1, 2, 3, 4, 4, 5, 6, 8, 4, 3, 4, 5, 1, 5, 2], 4)),
        _rule("port-channel lacp min-bundle must be at least 2", P_J,
              _floorq("P665", 2, J, [2, 3, 16, 2, 5, 1, 2, 4, 2, 1, 8, 2, 15, 1, 2], 2)),
        _rule("port-channel lisp liveness ttl must be a multiple of 5", P_K,
              _multq("P665", 3, K, [5, 10, 100, 200, 250, 2, 99, 123, 100, 205, 5, 150, 77, 254, 90], 5)),
        _rule("port-channel lisp silent-host vlan must be exactly 100", P_L,
              _exactq("P665", 4, L, [100, 1, 100, 100, 99, 100, 101, 4094, 100, 50, 100, 200, 100, 100, 2], 100)),
    ])
    prof("P666", "port-channel mpls and qos standard", [
        _rule("port-channel mlacp group must be at least 1000", P_M,
              _floorq("P666", 1, M, [1, 100, 999, 1000, 1001, 5000, 4294967295, 1000, 1000, 999, 1000, 10000, 2, 1001, 2000], 1000)),
        _rule("port-channel mpls ldp sync delay must not exceed 30", P_N,
              _capq("P666", 2, N, [5, 10, 20, 29, 30, 31, 45, 60, 30, 25, 30, 31, 6, 31, 15], 30)),
        _rule("port-channel mpls traffic-eng administrative-weight must be a multiple of 1000", P_O,
              _multq("P666", 3, O, [1000, 2000, 5000, 32000, 64000, 0, 999, 1500, 30000, 12300, 1000, 7000, 2500, 63999, 9000], 1000)),
        _rule("port-channel plim policer bandwidth must be at least 1000000", P_P,
              _floorq("P666", 4, P_, [150000, 200000, 999999, 1000000, 1000001, 5000000, 100000000, 1000000, 1000000, 999999, 1000000, 10000000, 150001, 1000001, 2000000], 1000000)),
    ])
    prof("P667", "port-channel queue and switchport standard", [
        _rule("port-channel plim input weight must not exceed 5000", P_Q,
              _capq("P667", 1, Q, [40, 100, 1000, 4999, 5000, 5001, 7500, 10000, 5000, 2500, 5000, 5001, 50, 5001, 3750], 5000)),
        _rule("port-channel srr-queue share weight one must be a multiple of 5", P_R,
              _multq("P667", 2, R, [5, 10, 100, 200, 250, 1, 99, 123, 100, 205, 5, 150, 77, 254, 90], 5)),
        _rule("port-channel port-security aging time must be at least 100", P_S,
              _floorq("P667", 3, S, [1, 10, 99, 100, 101, 1000, 1440, 100, 100, 99, 100, 500, 2, 101, 250], 100)),
        _rule("port-channel port-security max-addresses must not exceed 2000", P_T,
              _capq("P667", 4, T, [1, 100, 1000, 1999, 2000, 2001, 3000, 4097, 2000, 1500, 2000, 2001, 10, 2001, 1750], 2000)),
    ])
    prof("P668", "port-channel relation standard", [
        _rule("port-channel carrier-delay down msec must be below port-channel carrier-delay up msec", [P_U, P_V],
              _pairq("P668", 1, U, V, [(10, 100), (100, 200), (50, 50), (200, 100), (0, 1), (900, 1000), (30, 250), (120, 119), (5, 10), (99, 100), (200, 200), (0, 1000), (150, 151), (80, 79), (2, 255)])),
        _rule("port-channel uplink cem-acr must be exactly 100", P_W,
              _exactq("P668", 2, W, [100, 0, 100, 100, 99, 100, 101, 255, 100, 50, 100, 200, 100, 100, 1], 100)),
        _rule("port-channel xconnect vcid must be at least 1000", P_X,
              _floorq("P668", 3, X, [1, 100, 999, 1000, 1001, 5000, 4294967295, 1000, 1000, 999, 1000, 10000, 2, 1001, 2000], 1000)),
        _rule("port-channel trunk native vlan must be a multiple of 10", P_Y,
              _multq("P668", 4, Y_, [10, 100, 1000, 2000, 4090, 1, 99, 123, 1000, 2010, 10, 500, 77, 4094, 900], 10)),
    ])
    return P


def _rs_profiles_holdout():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P669", "port-channel holdout standard", [
        _rule("port-channel backup cem-acr must be a multiple of 10", P_A,
              _multq("P669", 1, A, [0, 10, 100, 200, 250, 1, 99, 123, 100, 205, 10, 150, 77, 254, 90], 10)),
        _rule("port-channel carrier-delay msec must be at least 100", P_C,
              _floorq("P669", 2, C, [0, 10, 99, 100, 101, 500, 1000, 100, 100, 99, 100, 750, 5, 101, 250], 100)),
        _rule("port-channel cts manual sgt must be at least 500", P_E,
              _floorq("P669", 3, E, [2, 100, 499, 500, 501, 1000, 65521, 500, 500, 499, 500, 5000, 3, 501, 750], 500)),
        _rule("port-channel lacp max-bundle must be exactly 2", P_I,
              _exactq("P669", 4, I, [2, 1, 2, 2, 3, 2, 4, 8, 2, 5, 2, 6, 2, 2, 7], 2)),
    ])
    prof("P670", "port-channel holdout relation standard", [
        _rule("port-channel lacp min-bundle must be below port-channel lacp max-bundle", [P_J, P_I],
              _pairq("P670", 1, J, I, [(1, 2), (2, 4), (4, 4), (6, 3), (1, 8), (3, 5), (8, 8), (5, 6), (2, 3), (7, 8), (4, 5), (9, 8), (3, 3), (1, 4), (6, 7)])),
        _rule("port-channel lisp liveness ttl must not exceed 200", P_K,
              _capq("P670", 2, K, [2, 10, 100, 199, 200, 201, 250, 255, 200, 150, 200, 201, 5, 201, 175], 200)),
        _rule("port-channel plim input weight must be a multiple of 100", P_Q,
              _multq("P670", 3, Q, [100, 200, 1000, 5000, 10000, 40, 99, 150, 2000, 1230, 100, 700, 250, 9999, 900], 100)),
        _rule("port-channel xconnect vcid must be a multiple of 1000", P_X,
              _multq("P670", 4, X, [1000, 2000, 5000, 32000, 64000, 1, 999, 1500, 30000, 12300, 1000, 7000, 2500, 63999, 9000], 1000)),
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
    if not batch_guard("rs_portchannel", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = _rs_records(_rs_profiles187(), "V187-RS", "rs187",
                          "template_instance_v187", facts, revs)
    records, n_dedup = dedupe(records, all_prompts(
        exclude=PARTS / "rs_portchannel.jsonl"))
    assert_train_clean(records, "rs_portchannel")
    assign_splits(records, quota=24)
    write_part("rs_portchannel", records)
    return report("rs_portchannel", {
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
    out = _rs_records(_rs_profiles_holdout(), "V187-HRS", "hrs187",
                      "template_instance_v187_holdout", facts, revs)
    for r in out:
        r["split"] = "held_out_v187"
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
PART_NAMES = ("rs_portchannel",)


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v187 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v187]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v187 parts")
    train_add = sorted((r for r in all_v187 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v187 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v187_additions.jsonl", train_add),
                        ("dev_v187_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/home/hatch/workspace/goals/small-ai-model-for-networking/hidden_files/v187cov/{out_name}")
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
    # v92 added no files (probe-stopped tranche); v93-v186 follow
    for n in range(93, 187):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before187.json")
    after = coverage(base_files + [CORPUS / "train_v187_additions.jsonl",
                                   CORPUS / "dev_v187_additions.jsonl"],
                     "after187.json")
    addendum = {
        "corpus":  "v187 additions (tranche 184, DEPTH, RS, "
                   "Port-channel interface-native profiles P663-P668 only; "
                   "train/dev only; benchmark v1, corpora v1-v186 "
                   "and holdouts v3-v186 frozen, untouched; no new "
                   "combined file — the v3 combined train remains "
                   "the checkpoint)",
        "generator": "gen_corpus_v187.py",
        "plan": "yang-learn/CORPUS_V187_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V187_LOG.md",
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
        "held_out_v187": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v187.jsonl",
            "overlap":  "zero prompts shared with any v1-v187 "
                        "train/dev file, holdout-v3..v186 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v187_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68248,
            "before_v187_raw": before["covered_strict_count"],
            "before_v187_normalized":
                before["covered_strict_normalized"],
            "with_v187_additions_raw": after["covered_strict_count"],
            "with_v187_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note":  "not computed in this build (same as v4-v186): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "RS verdicts via in-generator declarative "
                      "predicates over pyang facts (v3-v5, v23, "
                      "v25, v27, v29, v31, v33, v44, v46, v62, v64, "
                      "v66, v68, v70, v73, v75, v77, v79, v81, v83, v85, v87, v89, v91, v94, v96, v99, v101, v103, v105, v107, v109, v111, v113, v115, v117, v119, v121, v123, v125, v127, v129, v131, v133, v135, v137, v139, v141, v143, v145, v147, v149, v151, v153, v155, v157, v159, v161, v163, v165, v167, v169, v171, v173, v175, v177, v179, v181, v183, v185 method); every batch independently "
                      "verified by fresh checker code "
                      "(verify_v187_rs.py, verify_v187_holdout.py) "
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
            "Cisco-IOS-XE-track (v78), and the three direct radius-server leaves fail as plain members of their own container (v80), and the five snmp pimstdmib period leaves fail on the Cisco-IOS-XE-multicast:pimstdmib member (v84), and all 19 buffers candidates fail (v86), and the four mac classes and two system mmode classes fail (v88), and the 83 smaller-subtree classes fail (v90), and the whole /native/ip + /native/ipv6 trees fail (v92), and the 20 NO-GO Dialer classes of the v178 probe fail, and the four ospfv3 multi-area-id-cost classes reject leaf-omitted SR/TE states (v95/v106/v116/v126/v136/v146/v156/v180/v182/v184), and the 67 NO-GO Port-channel classes of the v186 probe fail. Extending the library requires "
            "re-validating all prior verdicts and was NOT done.",
            "VRF_DEF_MUST: static routes under ip/route/vrf "
            "require a full /native/vrf definition subtree to "
            "satisfy a cross-tree must; VRF route variants remain "
            "out of IV/SR/TE scope.",
            "NO_RENDERER: no deterministic CLI renderer exists "
            "for the new families, so PV was skipped for them."]}
    (CORPUS / "manifest_v187_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v187": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "rs_portchannel": gen_rs}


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
