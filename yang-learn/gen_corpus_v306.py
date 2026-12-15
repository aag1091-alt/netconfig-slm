#!/usr/bin/env python3
"""Corpus v306 generator — DEPTH tranche 303 (RS, FortyGigabitEthernet interface-native profiles, third/final pass).

Plan: yang-learn/CORPUS_V306_PLAN.md. Corpus v1–v305 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v306/*.jsonl,
corpus/holdout_v306.jsonl, corpus/train_v306_additions.jsonl,
corpus/dev_v306_additions.jsonl, corpus/manifest_v306_addendum.json.

RS method is v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44/v46/v62/
v64/v66/v68/v70/v73/v75/v77/v79/v81/v83/v85/v87/v89/v91/v94/v96/
v99/v101/v103/v105/v107/v109/v111/v113/v115/v117/v119/v121/
v123/v125/v127/v129/v131/v133/v135/v137/v139/v141/v143/v145/
v147/v149/v151/v153/v155/v157/v159/v161/v163/v165/v167/v169/
v171/v173/v175/v177/v179-v305's, unchanged:
hand-authored deployment profiles (P1207–P1211 train, P1212/P1213
holdout) embedded in the prompt; each rule is a declarative
predicate over FortyGigabitEthernet interface-native leaves whose base facts come ONLY
from pyang (wide load, via gen_corpus_v4.wide_facts / the v114
classes() table). Source modules are resolved through the
transparent-to-full path index with a src_modules_any fallback
(the v45 _src_for pattern). Profile verdicts are computed by the
in-generator predicates and re-evaluated independently by
verify_v306_rs.py / verify_v306_holdout.py (fresh code that
parses the rule text and tested value(s) back out of each
prompt). Holdout-v306 (P1212/P1213) are generated BEFORE the
train part and its profile ids never appear in train/dev
(asserted). Every profile targets DISTINCT leaves within itself
(the v23 P32 collision lesson). Supply note (plan §1): the v114 GO
set carries 112 classes (85 range / 27 enumeration); this
tranche is the THIRD and FINAL RS pass over that supply (the
v282–v306 multi-pass precedent): it RS-targets ALL 20
eligible range classes remaining after the v115 + v305 passes,
disjoint from the 48 v115+v305 leaves (no eligible classes
remain after this pass; the 17 range classes excluded under the
selection rule and all enumeration classes keep their
v114 IV/SR/TE depth); the 20 rule slots cover 20 distinct leaves,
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
PARTS = CORPUS / "parts_v306"
HOLDOUT_FILE = CORPUS / "holdout_v306.jsonl"

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v306_" not in p.name and p.name != "holdout_v306.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v306":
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
    """Holdout profiles P1212/P1213 never appear in train/dev."""
    for r in records:
        blob = r["prompt"] + r["completion"]
        for pid in ("P1212", "P1213"):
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


# ------------------------------------------------- v114 paths (third/final RS pass)
# The 20 RS-targeted range leaves (plan §1) — ALL the
# eligible range classes of the v114 classes() table
# remaining after the v115 + v306 passes, in table order,
# transparent paths verbatim from that table (re-derived
# 2026-12-15: exactly 112 classes, 85 range / 27 enumeration,
# matching the v114 derivation; 17 further range classes are
# excluded under the selection rule (1 width<6, 16
# multi-range/typedef) and no eligible classes remain after
# this pass).
P_A = "/native/interface/FortyGigabitEthernet/mpls/traffic-eng/backup-path/Tunnel/name"
P_B = "/native/interface/FortyGigabitEthernet/pagp/port-priority"
P_C = "/native/interface/FortyGigabitEthernet/plim/qos/input/map/ip/precedence/precedence-value1"
P_D = "/native/interface/FortyGigabitEthernet/plim/qos/input/map/ip/precedence/precedence-value2"
P_E = "/native/interface/FortyGigabitEthernet/plim/qos/input/map/ip/precedence/precedence-value3"
P_F = "/native/interface/FortyGigabitEthernet/plim/qos/input/map/ip/precedence/precedence-value4"
P_G = "/native/interface/FortyGigabitEthernet/plim/qos/input/map/ip/precedence/precedence-value5"
P_H = "/native/interface/FortyGigabitEthernet/plim/qos/input/map/ip/precedence/precedence-value6"
P_I = "/native/interface/FortyGigabitEthernet/plim/qos/input/map/ip/precedence/precedence-value7"
P_J = "/native/interface/FortyGigabitEthernet/plim/qos/input/map/ip/precedence/precedence-value8"
P_K = "/native/interface/FortyGigabitEthernet/plim/qos/input/queue_new/strict-priority/pause/threshold"
P_L = "/native/interface/FortyGigabitEthernet/plim/qos/input/queue_new/zero/pause/threshold"
P_M = "/native/interface/FortyGigabitEthernet/srr-queue/bandwidth/share/weight2"
P_N = "/native/interface/FortyGigabitEthernet/srr-queue/bandwidth/share/weight3"
P_O = "/native/interface/FortyGigabitEthernet/srr-queue/bandwidth/share/weight4"
P_P = "/native/interface/FortyGigabitEthernet/switchport-config/switchport/port-security-config/port-security/maxcount/max-addresses"
P_Q = "/native/interface/FortyGigabitEthernet/switchport-config/switchport/private-vlan/trunk/native/vlan/vlans"
P_R = "/native/interface/FortyGigabitEthernet/uplink-extension/interface/CEM-ACR"
P_S = "/native/interface/FortyGigabitEthernet/uplink-extension/interface/Loopback"
P_T = "/native/interface/FortyGigabitEthernet/uplink-extension/interface/MFR"

A = "The mpls backup-path Tunnel name"
B = "The pagp port-priority"
C = "The plim precedence-value1"
D = "The plim precedence-value2"
E = "The plim precedence-value3"
F = "The plim precedence-value4"
G = "The plim precedence-value5"
H = "The plim precedence-value6"
I = "The plim precedence-value7"
J = "The plim precedence-value8"
K = "The plim strict-priority pause threshold"
L = "The plim zero pause threshold"
M = "The srr-queue share weight2"
N = "The srr-queue share weight3"
O = "The srr-queue share weight4"
Pp = "The switchport port-security max-addresses"
Q = "The switchport private-vlan trunk native vlans"
R = "The uplink-extension interface CEM-ACR"
S = "The uplink-extension interface Loopback"
T = "The uplink-extension interface MFR"

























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


def _rs_profiles306():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P1207", "fortygig mpls pagp precedence third pass standard", [
        _rule("mpls backup-path Tunnel name must be at least 1000000", P_A,
              _floorq("P1207", 1, A, [0, 1, 999999, 1000000, 1000000, 1000001, 2147483647, 1000000, 1000000, 999999, 1000000, 2147483647, 0, 1000001, 1074241823], 1000000)),
        _rule("pagp port-priority must be a multiple of 10", P_B,
              _multq("P1207", 2, B, [10, 20, 30, 40, 50, 11, 12, 13, 60, 70, 14, 80, 15, 90, 100], 10)),
        _rule("plim precedence-value1 must be exactly 3", P_C,
              _exactq("P1207", 3, C, [3, 0, 3, 3, 2, 3, 4, 7, 3, 1, 3, 7, 3, 3, 1], 3)),
        _rule("plim precedence-value2 must not exceed 5", P_D,
              _capq("P1207", 4, D, [0, 1, 2, 4, 5, 5, 6, 7, 5, 2, 5, 6, 0, 6, 6], 5)),
    ])
    prof("P1208", "fortygig plim precedence third pass standard", [
        _rule("plim precedence-value3 must be at least 2", P_E,
              _floorq("P1208", 1, E, [0, 1, 1, 2, 2, 3, 7, 2, 2, 1, 2, 7, 0, 3, 4], 2)),
        _rule("plim precedence-value4 must be exactly 4", P_F,
              _exactq("P1208", 2, F, [4, 0, 4, 4, 3, 4, 5, 7, 4, 2, 4, 7, 4, 4, 1], 4)),
        _rule("plim precedence-value5 must not exceed 6", P_G,
              _capq("P1208", 3, G, [0, 1, 3, 5, 6, 6, 7, 7, 6, 3, 6, 7, 0, 7, 7], 6)),
        _rule("plim precedence-value6 must be at least 1", P_H,
              _floorq("P1208", 4, H, [0, 1, 0, 1, 1, 2, 7, 1, 1, 0, 1, 7, 0, 2, 4], 1)),
    ])
    prof("P1209", "fortygig plim precedence queue third pass standard", [
        _rule("plim precedence-value7 must be exactly 6", P_I,
              _exactq("P1209", 1, I, [6, 0, 6, 6, 5, 6, 7, 7, 6, 3, 6, 7, 6, 6, 1], 6)),
        _rule("plim precedence-value8 must not exceed 4", P_J,
              _capq("P1209", 2, J, [0, 1, 2, 3, 4, 4, 5, 7, 4, 2, 4, 5, 0, 5, 6], 4)),
        _rule("plim strict-priority pause threshold must be a multiple of 9", P_K,
              _multq("P1209", 3, K, [9, 18, 27, 36, 45, 10, 11, 12, 54, 63, 13, 72, 14, 81, 90], 9)),
        _rule("plim zero pause threshold must not exceed 50", P_L,
              _capq("P1209", 4, L, [0, 1, 25, 49, 50, 50, 51, 99, 50, 25, 50, 51, 0, 51, 75], 50)),
    ])
    prof("P1210", "fortygig plim queue srr-queue third pass standard", [
        _rule("srr-queue share weight2 must be at least 50", P_M,
              _floorq("P1210", 1, M, [1, 2, 49, 50, 50, 51, 255, 50, 50, 49, 50, 255, 1, 51, 152], 50)),
        _rule("srr-queue share weight3 must be a multiple of 10", P_N,
              _multq("P1210", 2, N, [10, 20, 30, 40, 50, 11, 12, 13, 60, 70, 14, 80, 15, 90, 100], 10)),
        _rule("srr-queue share weight4 must be exactly 100", P_O,
              _exactq("P1210", 3, O, [100, 1, 100, 100, 99, 100, 101, 255, 100, 50, 100, 255, 100, 100, 2], 100)),
        _rule("switchport port-security max-addresses must not exceed 2048", P_P,
              _capq("P1210", 4, Pp, [1, 2, 1024, 2047, 2048, 2048, 2049, 4097, 2048, 1024, 2048, 2049, 1, 2049, 3073], 2048)),
    ])
    prof("P1211", "fortygig switchport uplink third pass standard", [
        _rule("switchport private-vlan trunk native vlans must be at least 1000", P_Q,
              _floorq("P1211", 1, Q, [1, 2, 999, 1000, 1000, 1001, 4094, 1000, 1000, 999, 1000, 4094, 1, 1001, 2547], 1000)),
        _rule("uplink-extension interface CEM-ACR must be a multiple of 10", P_R,
              _multq("P1211", 2, R, [10, 20, 30, 40, 50, 11, 12, 13, 60, 70, 14, 80, 15, 90, 100], 10)),
        _rule("uplink-extension interface Loopback must be exactly 1000000", P_S,
              _exactq("P1211", 3, S, [1000000, 0, 1000000, 1000000, 999999, 1000000, 1000001, 2147483647, 1000000, 500000, 1000000, 2147483647, 1000000, 1000000, 1], 1000000)),
        _rule("uplink-extension interface MFR must not exceed 1000000", P_T,
              _capq("P1211", 4, T, [0, 1, 500000, 999999, 1000000, 1000000, 1000001, 2147483647, 1000000, 500000, 1000000, 1000001, 0, 1000001, 1074241824], 1000000)),
    ])
    return P


def _rs_profiles_holdout306():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P1212", "fortygig holdout third pass standard", [
        _rule("mpls backup-path Tunnel name must not exceed 1500000000", P_A,
              _capq("P1212", 1, A, [0, 1, 750000000, 1499999999, 1500000000, 1500000000, 1500000001, 2147483647, 1500000000, 750000000, 1500000000, 1500000001, 0, 1500000001, 1823741824], 1500000000)),
        _rule("plim precedence-value1 must not exceed 5", P_C,
              _capq("P1212", 2, C, [0, 1, 2, 4, 5, 5, 6, 7, 5, 2, 5, 6, 0, 6, 6], 5)),
        _rule("plim strict-priority pause threshold must be at least 20", P_K,
              _floorq("P1212", 3, K, [0, 1, 19, 20, 20, 21, 99, 20, 20, 19, 20, 99, 0, 21, 59], 20)),
        _rule("srr-queue share weight2 must not exceed 200", P_M,
              _capq("P1212", 4, M, [1, 2, 100, 199, 200, 200, 201, 255, 200, 100, 200, 201, 1, 201, 228], 200)),
    ])
    prof("P1213", "fortygig holdout third pass relation standard", [
        _rule("switchport port-security max-addresses must be a multiple of 100", P_P,
              _multq("P1213", 1, Pp, [100, 200, 300, 400, 500, 101, 102, 103, 600, 700, 104, 800, 105, 900, 1000], 100)),
        _rule("uplink-extension interface CEM-ACR must be at least 100", P_R,
              _floorq("P1213", 2, R, [0, 1, 99, 100, 100, 101, 255, 100, 100, 99, 100, 255, 0, 101, 177], 100)),
        _rule("uplink-extension interface MFR must be a multiple of 1000000", P_T,
              _multq("P1213", 3, T, [1000000, 2000000, 3000000, 4000000, 5000000, 1000001, 1000002, 1000003, 6000000, 7000000, 1000004, 8000000, 1000005, 9000000, 10000000], 1000000)),
        _rule("plim precedence-value8 must be at least 2", P_J,
              _floorq("P1213", 4, J, [0, 1, 1, 2, 2, 3, 7, 2, 2, 1, 2, 7, 0, 3, 4], 2)),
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
    if not batch_guard("rs_fgi", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = _rs_records(_rs_profiles306(), "V306-RS", "rs306",
                          "template_instance_v306", facts, revs)
    records, n_dedup = dedupe(records, all_prompts(
        exclude=PARTS / "rs_fgi.jsonl"))
    assert_train_clean(records, "rs_fgi")
    assign_splits(records, quota=20)
    write_part("rs_fgi", records)
    return report("rs_fgi", {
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
    out = _rs_records(_rs_profiles_holdout306(), "V306-HRS", "hrs306",
                      "template_instance_v306_holdout", facts, revs)
    for r in out:
        r["split"] = "held_out_v306"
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
PART_NAMES = ("rs_fgi",)


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v306 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v306]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v306 parts")
    train_add = sorted((r for r in all_v306 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v306 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v306_additions.jsonl", train_add),
                        ("dev_v306_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/home/hatch/workspace/goals/small-ai-model-for-networking/hidden_files/v306cov/{out_name}")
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
    # v235 added no files (probe-stopped tranche); v236-v305 follow
    for n in range(93, 235):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    for n in range(236, 306):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before305.json")
    after = coverage(base_files + [CORPUS / "train_v306_additions.jsonl",
                                   CORPUS / "dev_v306_additions.jsonl"],
                     "after305.json")
    addendum = {
        "corpus":  "v306 additions (tranche 303, DEPTH, RS, "
                   "FortyGigabitEthernet interface-native profiles P1207-P1211 only (third/final RS pass); "
                   "train/dev only; benchmark v1, corpora v1-v305 "
                   "and holdouts v3-v305 frozen, untouched; no new "
                   "combined file — the v3 combined train remains "
                   "the checkpoint)",
        "generator": "gen_corpus_v306.py",
        "plan": "yang-learn/CORPUS_V306_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V306_LOG.md",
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
        "held_out_v306": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v306.jsonl",
            "overlap":  "zero prompts shared with any v1-v306 "
                        "train/dev file, holdout-v3..v305 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v306_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68248,
            "before_v306_raw": before["covered_strict_count"],
            "before_v306_normalized":
                before["covered_strict_normalized"],
            "with_v306_additions_raw": after["covered_strict_count"],
            "with_v306_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note":  "not computed in this build (same as v4-v305): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "RS verdicts via in-generator declarative "
                      "predicates over pyang facts (v3-v5, v23, "
                      "v25, v27, v29, v31, v33, v44, v46, v62, v64, "
                      "v66, v68, v70, v73, v75, v77, v79, v81, v83, v85, v87, v89, v91, v94, v96, v99, v101, v103, v105, v107, v281-v305 method); every batch independently "
                      "verified by fresh checker code "
                      "(verify_v306_rs.py, verify_v306_holdout.py) "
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
            "Cisco-IOS-XE-track (v78), and the three direct radius-server leaves fail as plain members of their own container (v80), and the five snmp pimstdmib period leaves fail on the Cisco-IOS-XE-multicast:pimstdmib member (v84), and all 19 buffers candidates fail (v86), and the four mac classes and two system mmode classes fail (v88), and the 83 smaller-subtree classes fail (v90), and the whole /native/ip + /native/ipv6 trees fail (v92), and the 63 NO-GO TenGigabitEthernet classes of the v104 probe fail, and the four ospfv3 multi-area-id-cost classes reject leaf-omitted SR/TE states (v95/v106), and all 20 remaining selected range classes of the v114 FortyGigabitEthernet interface-native supply are in scope for RS in v306 (third/final RS pass; v115 covered the first 24 and v305 the next 24, the 112 GO classes were built for IV/SR/TE in v114; no eligible classes remain after this pass, and the 17 range classes excluded under the selection rule (1 width<6, 16 multi-range/typedef) and all 27 enumeration classes keep that depth and are not RS targets here). Extending the library requires "
            "re-validating all prior verdicts and was NOT done.",
            "VRF_DEF_MUST: static routes under ip/route/vrf "
            "require a full /native/vrf definition subtree to "
            "satisfy a cross-tree must; VRF route variants remain "
            "out of IV/SR/TE scope.",
            "NO_RENDERER: no deterministic CLI renderer exists "
            "for the new families, so PV was skipped for them."]}
    (CORPUS / "manifest_v306_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v306": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "rs_fgi": gen_rs}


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
