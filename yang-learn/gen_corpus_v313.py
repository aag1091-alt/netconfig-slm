#!/usr/bin/env python3
"""Corpus v313 generator — DEPTH tranche 310 (RS, FiftyGigabitEthernet interface-native profiles, third/final pass).

Plan: yang-learn/CORPUS_V313_PLAN.md. Corpus v1–v312 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v313/*.jsonl,
corpus/holdout_v313.jsonl, corpus/train_v313_additions.jsonl,
corpus/dev_v313_additions.jsonl, corpus/manifest_v313_addendum.json.

RS method is v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44/v46/v62/
v64/v66/v68/v70/v73/v75/v77/v79/v81/v83/v85/v87/v89/v91/v94/v96/
v99/v101/v103/v105/v107/v109/v111/v113/v115/v117/v119/v121/
v123/v125/v127/v129/v131/v133/v135/v137/v139/v141/v143/v145/
v147/v149/v151/v153/v155/v157/v159/v161/v163/v165/v167/v169/
v171/v173/v175/v177/v179-v312's, unchanged:
hand-authored deployment profiles (P1253–P1258 train, P1259/P1260
holdout) embedded in the prompt; each rule is a declarative
predicate over FiftyGigabitEthernet interface-native leaves whose base facts come ONLY
from pyang (wide load, via gen_corpus_v4.wide_facts / the v124
classes() table). Source modules are resolved through the
transparent-to-full path index with a src_modules_any fallback
(the v45 _src_for pattern). Profile verdicts are computed by the
in-generator predicates and re-evaluated independently by
verify_v313_rs.py / verify_v313_holdout.py (fresh code that
parses the rule text and tested value(s) back out of each
prompt). Holdout-v313 (P1259/P1260) are generated BEFORE the
train part and its profile ids never appear in train/dev
(asserted). Every profile targets DISTINCT leaves within itself
(the v23 P32 collision lesson). Supply note (plan §1): the v124 GO
set carries 113 classes (86 range / 27 enumeration); this
tranche is the THIRD and FINAL RS pass over that supply (the
v282–v312 multi-pass precedent): it RS-targets ALL 21
eligible range classes remaining after the v125 first pass
and the v312 second pass, disjoint from the 48 v125+v312
leaves (the eligible supply is exhausted after this tranche;
the 17 range classes excluded under the selection rule and
all enumeration classes keep their v124 IV/SR/TE depth); the
21 rule slots cover 21 distinct leaves,
every leaf in exactly 1 train profile, so no leaf is reused
within or across train profiles; the holdout profiles
re-predicate 8 of the train leaves with different predicates
and thresholds; disclosed in the plan.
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
PARTS = CORPUS / "parts_v313"
HOLDOUT_FILE = CORPUS / "holdout_v313.jsonl"

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v313_" not in p.name and p.name != "holdout_v313.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v313":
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
    """Holdout profiles P1259/P1260 never appear in train/dev."""
    for r in records:
        blob = r["prompt"] + r["completion"]
        for pid in ("P1259", "P1260"):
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


# ------------------------------------------------- v124 paths (third/final RS pass)
# The 21 RS-targeted range leaves (plan §1) — all the eligible
# range classes of the v124 classes() table remaining after the v125
# first pass and the v312 second pass, in table order, transparent
# paths verbatim from that table (re-derived 2026-12-15:
# exactly 113 classes, 86 range / 27 enumeration, matching
# the v124 derivation; the other 17 range classes are excluded
# under the selection rule (1 width<6, 16 multi-range/typedef)
# and all 27 enumeration classes are not RS targets here).
P_A = "/native/interface/FiftyGigabitEthernet/mpls/traffic-eng/administrative-weight"
P_B = "/native/interface/FiftyGigabitEthernet/mpls/traffic-eng/backup-path/Tunnel/name"
P_C = "/native/interface/FiftyGigabitEthernet/pagp/port-priority"
P_D = "/native/interface/FiftyGigabitEthernet/plim/qos/input/map/ip/precedence/precedence-value1"
P_E = "/native/interface/FiftyGigabitEthernet/plim/qos/input/map/ip/precedence/precedence-value2"
P_F = "/native/interface/FiftyGigabitEthernet/plim/qos/input/map/ip/precedence/precedence-value3"
P_G = "/native/interface/FiftyGigabitEthernet/plim/qos/input/map/ip/precedence/precedence-value4"
P_H = "/native/interface/FiftyGigabitEthernet/plim/qos/input/map/ip/precedence/precedence-value5"
P_I = "/native/interface/FiftyGigabitEthernet/plim/qos/input/map/ip/precedence/precedence-value6"
P_J = "/native/interface/FiftyGigabitEthernet/plim/qos/input/map/ip/precedence/precedence-value7"
P_K = "/native/interface/FiftyGigabitEthernet/plim/qos/input/map/ip/precedence/precedence-value8"
P_L = "/native/interface/FiftyGigabitEthernet/plim/qos/input/queue_new/strict-priority/pause/threshold"
P_M = "/native/interface/FiftyGigabitEthernet/plim/qos/input/queue_new/zero/pause/threshold"
P_N = "/native/interface/FiftyGigabitEthernet/srr-queue/bandwidth/share/weight2"
P_O = "/native/interface/FiftyGigabitEthernet/srr-queue/bandwidth/share/weight3"
P_P = "/native/interface/FiftyGigabitEthernet/srr-queue/bandwidth/share/weight4"
P_Q = "/native/interface/FiftyGigabitEthernet/switchport-config/switchport/port-security-config/port-security/maxcount/max-addresses"
P_R = "/native/interface/FiftyGigabitEthernet/switchport-config/switchport/private-vlan/trunk/native/vlan/vlans"
P_S = "/native/interface/FiftyGigabitEthernet/uplink-extension/interface/CEM-ACR"
P_T = "/native/interface/FiftyGigabitEthernet/uplink-extension/interface/Loopback"
P_U = "/native/interface/FiftyGigabitEthernet/uplink-extension/interface/MFR"

A = "The mpls administrative-weight"
B = "The mpls backup-path Tunnel name"
C = "The pagp port-priority"
D = "The plim precedence-value1"
E = "The plim precedence-value2"
F = "The plim precedence-value3"
G = "The plim precedence-value4"
H = "The plim precedence-value5"
I = "The plim precedence-value6"
J = "The plim precedence-value7"
K = "The plim precedence-value8"
L = "The plim strict-priority pause threshold"
M = "The plim zero pause threshold"
N = "The srr-queue share weight2"
O = "The srr-queue share weight3"
Pp = "The srr-queue share weight4"
Q = "The switchport port-security max-addresses"
R = "The switchport private-vlan trunk native vlans"
S = "The uplink-extension interface CEM-ACR"
T = "The uplink-extension interface Loopback"
U = "The uplink-extension interface MFR"



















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


def _rs_profiles313():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P1253", "fiftygig mpls pagp precedence third pass standard", [
        _rule("mpls administrative-weight must not exceed 2000000000", P_A,
              _capq("P1253", 1, A, [0, 1, 1000000000, 1999999999, 2000000000, 2000000000, 2000000001, 4294967295, 2000000000, 1000000000, 2000000000, 2000000001, 0, 2000000001, 3147483648], 2000000000)),
        _rule("mpls backup-path Tunnel name must be at least 1000000", P_B,
              _floorq("P1253", 2, B, [0, 1, 999999, 1000000, 1000000, 1000001, 2147483647, 1000000, 1000000, 999999, 1000000, 2147483647, 0, 1000001, 1074241823], 1000000)),
        _rule("pagp port-priority must be a multiple of 10", P_C,
              _multq("P1253", 3, C, [10, 20, 30, 40, 50, 11, 12, 13, 60, 70, 14, 80, 15, 90, 100], 10)),
        _rule("plim precedence-value1 must be exactly 3", P_D,
              _exactq("P1253", 4, D, [3, 0, 3, 3, 2, 3, 4, 7, 3, 1, 3, 7, 3, 3, 1], 3)),
    ])
    prof("P1254", "fiftygig plim precedence third pass standard", [
        _rule("plim precedence-value2 must not exceed 5", P_E,
              _capq("P1254", 1, E, [0, 1, 2, 4, 5, 5, 6, 7, 5, 2, 5, 6, 0, 6, 6], 5)),
        _rule("plim precedence-value3 must be at least 2", P_F,
              _floorq("P1254", 2, F, [0, 1, 1, 2, 2, 3, 7, 2, 2, 1, 2, 7, 0, 3, 4], 2)),
        _rule("plim precedence-value4 must be exactly 4", P_G,
              _exactq("P1254", 3, G, [4, 0, 4, 4, 3, 4, 5, 7, 4, 2, 4, 7, 4, 4, 1], 4)),
        _rule("plim precedence-value5 must not exceed 6", P_H,
              _capq("P1254", 4, H, [0, 1, 3, 5, 6, 6, 7, 7, 6, 3, 6, 7, 0, 7, 7], 6)),
    ])
    prof("P1255", "fiftygig plim precedence queue third pass standard", [
        _rule("plim precedence-value6 must be at least 1", P_I,
              _floorq("P1255", 1, I, [0, 1, 0, 1, 1, 2, 7, 1, 1, 0, 1, 7, 0, 2, 4], 1)),
        _rule("plim precedence-value7 must be exactly 6", P_J,
              _exactq("P1255", 2, J, [6, 0, 6, 6, 5, 6, 7, 7, 6, 3, 6, 7, 6, 6, 1], 6)),
        _rule("plim precedence-value8 must not exceed 4", P_K,
              _capq("P1255", 3, K, [0, 1, 2, 3, 4, 4, 5, 7, 4, 2, 4, 5, 0, 5, 6], 4)),
        _rule("plim strict-priority pause threshold must be a multiple of 9", P_L,
              _multq("P1255", 4, L, [9, 18, 27, 36, 45, 10, 11, 12, 54, 63, 13, 72, 14, 81, 90], 9)),
    ])
    prof("P1256", "fiftygig plim queue srr-queue third pass standard", [
        _rule("plim zero pause threshold must not exceed 50", P_M,
              _capq("P1256", 1, M, [0, 1, 25, 49, 50, 50, 51, 99, 50, 25, 50, 51, 0, 51, 75], 50)),
        _rule("srr-queue share weight2 must be at least 50", P_N,
              _floorq("P1256", 2, N, [1, 2, 49, 50, 50, 51, 255, 50, 50, 49, 50, 255, 1, 51, 152], 50)),
        _rule("srr-queue share weight3 must be a multiple of 10", P_O,
              _multq("P1256", 3, O, [10, 20, 30, 40, 50, 11, 12, 13, 60, 70, 14, 80, 15, 90, 100], 10)),
        _rule("srr-queue share weight4 must be exactly 100", P_P,
              _exactq("P1256", 4, Pp, [100, 1, 100, 100, 99, 100, 101, 255, 100, 50, 100, 255, 100, 100, 2], 100)),
    ])
    prof("P1257", "fiftygig switchport uplink third pass standard", [
        _rule("switchport port-security max-addresses must not exceed 2048", P_Q,
              _capq("P1257", 1, Q, [1, 2, 1024, 2047, 2048, 2048, 2049, 4097, 2048, 1024, 2048, 2049, 1, 2049, 3073], 2048)),
        _rule("switchport private-vlan trunk native vlans must be at least 1000", P_R,
              _floorq("P1257", 2, R, [1, 2, 999, 1000, 1000, 1001, 4094, 1000, 1000, 999, 1000, 4094, 1, 1001, 2547], 1000)),
        _rule("uplink-extension interface CEM-ACR must be a multiple of 10", P_S,
              _multq("P1257", 3, S, [10, 20, 30, 40, 50, 11, 12, 13, 60, 70, 14, 80, 15, 90, 100], 10)),
        _rule("uplink-extension interface Loopback must be exactly 1000000", P_T,
              _exactq("P1257", 4, T, [1000000, 0, 1000000, 1000000, 999999, 1000000, 1000001, 2147483647, 1000000, 500000, 1000000, 2147483647, 1000000, 1000000, 1], 1000000)),
    ])
    prof("P1258", "fiftygig uplink final third pass standard", [
        _rule("uplink-extension interface MFR must not exceed 1000000", P_U,
              _capq("P1258", 1, U, [0, 1, 500000, 999999, 1000000, 1000000, 1000001, 2147483647, 1000000, 500000, 1000000, 1000001, 0, 1000001, 1074241824], 1000000)),
    ])
    return P


def _rs_profiles_holdout313():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P1259", "fiftygig holdout third pass standard", [
        _rule("mpls administrative-weight must be at least 1000000000", P_A,
              _floorq("P1259", 1, A, [0, 1, 999999999, 1000000000, 1000000000, 1000000001, 4294967295, 1000000000, 1000000000, 999999999, 1000000000, 4294967295, 0, 1000000001, 2647483647], 1000000000)),
        _rule("mpls backup-path Tunnel name must not exceed 1500000000", P_B,
              _capq("P1259", 2, B, [0, 1, 750000000, 1499999999, 1500000000, 1500000000, 1500000001, 2147483647, 1500000000, 750000000, 1500000000, 1500000001, 0, 1500000001, 1823741824], 1500000000)),
        _rule("plim precedence-value1 must not exceed 5", P_D,
              _capq("P1259", 3, D, [0, 1, 2, 4, 5, 5, 6, 7, 5, 2, 5, 6, 0, 6, 6], 5)),
        _rule("plim strict-priority pause threshold must be at least 20", P_L,
              _floorq("P1259", 4, L, [0, 1, 19, 20, 20, 21, 99, 20, 20, 19, 20, 99, 0, 21, 59], 20)),
    ])
    prof("P1260", "fiftygig holdout third pass relation standard", [
        _rule("srr-queue share weight2 must not exceed 200", P_N,
              _capq("P1260", 1, N, [1, 2, 100, 199, 200, 200, 201, 255, 200, 100, 200, 201, 1, 201, 228], 200)),
        _rule("switchport port-security max-addresses must be a multiple of 100", P_Q,
              _multq("P1260", 2, Q, [100, 200, 300, 400, 500, 101, 102, 103, 600, 700, 104, 800, 105, 900, 1000], 100)),
        _rule("uplink-extension interface CEM-ACR must be at least 100", P_S,
              _floorq("P1260", 3, S, [0, 1, 99, 100, 100, 101, 255, 100, 100, 99, 100, 255, 0, 101, 177], 100)),
        _rule("uplink-extension interface MFR must be a multiple of 1000000", P_U,
              _multq("P1260", 4, U, [1000000, 2000000, 3000000, 4000000, 5000000, 1000001, 1000002, 1000003, 6000000, 7000000, 1000004, 8000000, 1000005, 9000000, 10000000], 1000000)),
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
    if not batch_guard("rs_50gi", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = _rs_records(_rs_profiles313(), "V313-RS", "rs313",
                          "template_instance_v313", facts, revs)
    records, n_dedup = dedupe(records, all_prompts(
        exclude=PARTS / "rs_50gi.jsonl"))
    assert_train_clean(records, "rs_50gi")
    assign_splits(records, quota=21)
    write_part("rs_50gi", records)
    return report("rs_50gi", {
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
    out = _rs_records(_rs_profiles_holdout313(), "V313-HRS", "hrs313",
                      "template_instance_v313_holdout", facts, revs)
    for r in out:
        r["split"] = "held_out_v313"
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
PART_NAMES = ("rs_50gi",)


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v313 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v313]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v313 parts")
    train_add = sorted((r for r in all_v313 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v313 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v313_additions.jsonl", train_add),
                        ("dev_v313_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/home/hatch/workspace/goals/small-ai-model-for-networking/hidden_files/v313cov/{out_name}")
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
    # v92 added no files (probe-stopped tranche); v93-v234 follow;
    # v235 added no files (probe-stopped tranche); v236-v312 follow
    for n in range(93, 235):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    for n in range(236, 313):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before313.json")
    after = coverage(base_files + [CORPUS / "train_v313_additions.jsonl",
                                   CORPUS / "dev_v313_additions.jsonl"],
                     "after313.json")
    addendum = {
        "corpus":  "v313 additions (tranche 310, DEPTH, RS, "
                   "FiftyGigabitEthernet interface-native profiles P1253-P1258 only (third/final RS pass); "
                   "train/dev only; benchmark v1, corpora v1-v312 "
                   "and holdouts v3-v312 frozen, untouched; no new "
                   "combined file — the v3 combined train remains "
                   "the checkpoint)",
        "generator": "gen_corpus_v313.py",
        "plan": "yang-learn/CORPUS_V313_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V313_LOG.md",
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
        "held_out_v313": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v313.jsonl",
            "overlap":  "zero prompts shared with any v1-v313 "
                        "train/dev file, holdout-v3..v312 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v313_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68248,
            "before_v313_raw": before["covered_strict_count"],
            "before_v313_normalized":
                before["covered_strict_normalized"],
            "with_v313_additions_raw": after["covered_strict_count"],
            "with_v313_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note":  "not computed in this build (same as v4-v312): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "RS verdicts via in-generator declarative "
                      "predicates over pyang facts (v3-v5, v23, "
                      "v25, v27, v29, v31, v33, v44, v46, v62, v64, "
                      "v66, v68, v70, v73, v75, v77, v79, v81, v83, v85, v87, v89, v91, v94, v96, v99, v101, v103, v105, v107, v109, v111, v113, v115, v117, v281-v312 method); every batch independently "
                      "verified by fresh checker code "
                      "(verify_v313_rs.py, verify_v313_holdout.py) "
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
            "Cisco-IOS-XE-track (v78), and the three direct radius-server leaves fail as plain members of their own container (v80), and the five snmp pimstdmib period leaves fail on the Cisco-IOS-XE-multicast:pimstdmib member (v84), and all 19 buffers candidates fail (v86), and the four mac classes and two system mmode classes fail (v88), and the 83 smaller-subtree classes fail (v90), and the whole /native/ip + /native/ipv6 trees fail (v92), and the 63 NO-GO FortyGigabitEthernet classes of the v114 probe fail, and the four ospfv3 multi-area-id-cost classes reject leaf-omitted SR/TE states (v95/v106/v116), and all 21 remaining selected range classes of the v124 FiftyGigabitEthernet interface-native supply are in scope for RS in v313 (third/final RS pass; v125 covered the first 24 and v312 the next 24, the 113 GO classes were built for IV/SR/TE in v124; the eligible supply is exhausted after this tranche, and the 17 range classes excluded under the selection rule (1 width<6, 16 multi-range/typedef) and all 27 enumeration classes keep that depth and are not RS targets here). Extending the library requires "
            "re-validating all prior verdicts and was NOT done.",
            "VRF_DEF_MUST: static routes under ip/route/vrf "
            "require a full /native/vrf definition subtree to "
            "satisfy a cross-tree must; VRF route variants remain "
            "out of IV/SR/TE scope.",
            "NO_RENDERER: no deterministic CLI renderer exists "
            "for the new families, so PV was skipped for them."]}
    (CORPUS / "manifest_v313_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v313": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "rs_50gi": gen_rs}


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
