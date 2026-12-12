#!/usr/bin/env python3
"""Corpus v243 generator — DEPTH tranche 240 (RS, ucse interface-native profiles).

Plan: yang-learn/CORPUS_V243_PLAN.md. Corpus v1–v242 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v243/*.jsonl,
corpus/holdout_v243.jsonl, corpus/train_v243_additions.jsonl,
corpus/dev_v243_additions.jsonl, corpus/manifest_v243_addendum.json.

RS method is v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44/v46/v48/v50/v54/v56/v58/v60/v62/v64/v66/v68/v70/v73/v75/v77/v79/v81/v83/v85/v87/v89/v91/v94/v96/v99/v101/v103/v105/v107/v109/v111/v113/v115/v117/v119/v121/v123/v125/v127/v129/v131/v133/v135/v137/v139/v141/v143/v145/v147/v149/v151/v153/v155/v157/v159/v161/v163/v165/v167/v169/v171/v173/v175/v177/v179/v181/v183/v185/v187/v189/v191/v195/v197/v199/v201/v203/v205/v207/v209/v211/v213/v215/v217/v219/v221/v223/v225/v227/v229/v232/v234/v237/v239/v241's, unchanged:
hand-authored deployment profiles (P879–P884 train, P885/P886
holdout) embedded in the prompt; each rule is a declarative
predicate over ucse interface-native leaves whose base facts come ONLY
from pyang (wide load, via gen_corpus_v4.wide_facts / the v242 classes() table). Source modules
are resolved through the transparent-to-full path index with a
src_modules_any fallback (the v45 _src_for pattern). Profile
verdicts are computed by the in-generator predicates and
re-evaluated independently by verify_v243_rs.py /
verify_v243_holdout.py (fresh code that parses the rule text and
tested value(s) back out of each prompt). Holdout-v243 (P885/P886)
is generated BEFORE the train part and its profile ids never
appear in train/dev (asserted). Every profile targets at least
four DISTINCT leaves (the v23 P32 collision lesson). Supply note
(plan §1): the v242 GO set carries 47 range classes, so the 24
train rules use 24 distinct leaves (of 47) with no reuse
anywhere in train; the other 23 range leaves keep their
v242 IV/SR/TE depth only; disclosed in the plan.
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
PARTS = CORPUS / "parts_v243"
HOLDOUT_FILE = CORPUS / "holdout_v243.jsonl"

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v243_" not in p.name and p.name != "holdout_v243.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v243":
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
    """Holdout profiles P885/P886 never appear in train/dev."""
    for r in records:
        blob = r["prompt"] + r["completion"]
        for pid in ("P885", "P886"):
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


# ------------------------------------------------- v242 paths
# The 24 RS-targeted train rule leaves (plan §1), transparent paths
# verbatim from the v242 classes() table (re-derived 2026-12-12:
# 68 interface-native classes, 47 range / 21 enumeration, matching
# the v242 probe counts; the other 23 range leaves keep their
# v242 IV/SR/TE depth only, disclosed in the plan).
BASE = "/native/interface/ucse"
P_A = BASE + "/backup/interface/CEM-ACR"
P_B = BASE + "/backup/interface/Loopback"
P_C = BASE + "/backup/interface/MFR"
P_D = BASE + "/carrier-delay/msec"
P_E = BASE + "/carrier-delay/seconds"
P_F = BASE + "/carrier-delay/up/msec"
P_G = BASE + "/carrier-delay/down/seconds"
P_H = BASE + "/switchport-config/switchport/port-security-config/port-security/aging/time"
P_I = BASE + "/switchport-config/switchport/port-security-config/port-security/maxcount/max-addresses"
P_J = BASE + "/switchport-config/switchport/port-security-config/port-security/maximum-address-config/maximum/maximum"
P_K = BASE + "/switchport-config/switchport/priority/extend/cos"
P_L = BASE + "/plim/qos/input/policer/bandwidth/bandwidth-value"
P_M = BASE + "/plim/qos/input/weight"
P_N = BASE + "/plim/qos/input/queue_new/strict-priority/pause/threshold"
P_O = BASE + "/plim/qos/input/queue_new/zero/pause/threshold"
P_P = BASE + "/plim/qos/input/map/cos/cos-list/cos-value1"
P_Q = BASE + "/plim/qos/input/map/cos/cos-range/start-range-val"
P_R = BASE + "/plim/qos/input/map/cos/cos-range/end-range-val"
P_S = BASE + "/plim/qos/input/map/ip/precedence/precedence-value1"
P_T = BASE + "/plim/qos/input/map/mpls/exp/exp"
P_U = BASE + "/switchport-config/switchport/trunk/native/vlan/vlan-id"
P_V = BASE + "/uplink-extension/interface/CEM-ACR"
P_W = BASE + "/uplink-extension/interface/Loopback"
P_X = BASE + "/uplink-extension/interface/MFR"

A = "The backup interface CEM-ACR"
B = "The backup interface Loopback"
C = "The backup interface MFR"
D = "The carrier-delay msec"
E = "The carrier-delay seconds"
F = "The carrier-delay up msec"
G = "The carrier-delay down seconds"
H = "The port-security aging time"
I = "The port-security max-addresses"
J = "The maximum-address-config maximum"
K = "The priority extend cos"
L = "The plim policer bandwidth"
M = "The plim weight"
N = "The strict-priority pause threshold"
O = "The zero pause threshold"
Pp = "The plim cos-value1"
Q = "The plim cos-range start-range-val"
R = "The plim cos-range end-range-val"
S = "The plim precedence-value1"
T = "The plim mpls exp"
U = "The trunk native vlan-id"
V = "The uplink-extension interface CEM-ACR"
W = "The uplink-extension interface Loopback"
X = "The uplink-extension interface MFR"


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


def _rs_profiles243():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P879", "backup and carrier-delay standard", [
        _rule("backup interface CEM-ACR must not exceed 200", P_A,
              _capq("P879", 1, A, [0,199,200,201,255,200,100,254,201,1,200,202,255,227,199], 200)),
        _rule("backup interface Loopback must be at least 1000", P_B,
              _floorq("P879", 2, B, [0,999,1000,1001,2147483647,1000,500,999,1002,1,1000,2147483646,999,1073742323,1000], 1000)),
        _rule("carrier-delay msec must be a multiple of 100", P_D,
              _multq("P879", 3, D, [0,1,100,99,200,999,300,2,400,998,500,101,600,1,700], 100)),
        _rule("carrier-delay seconds must be exactly 30", P_E,
              _exactq("P879", 4, E, [30,0,30,60,29,30,31,1,30,59,32,30,0,30,28], 30)),
    ])
    prof("P880", "carrier-delay up and port-security standard", [
        _rule("carrier-delay up msec must not exceed 500", P_F,
              _capq("P880", 1, F, [0,499,500,501,1000,500,250,999,501,1,500,502,1000,750,499], 500)),
        _rule("carrier-delay down seconds must be at least 10", P_G,
              _floorq("P880", 2, G, [0,9,10,11,60,10,5,9,12,1,10,59,9,35,10], 10)),
        _rule("port-security aging time must be a multiple of 60", P_H,
              _multq("P880", 3, H, [60,1,120,59,180,61,240,119,300,1440,360,1439,420,62,480], 60)),
        _rule("port-security max-addresses must be exactly 100", P_I,
              _exactq("P880", 4, I, [100,1,100,4097,99,100,101,2,100,4096,102,100,1,100,98], 100)),
    ])
    prof("P881", "maximum-address and policer standard", [
        _rule("maximum-address-config maximum must not exceed 2000", P_J,
              _capq("P881", 1, J, [1,1999,2000,2001,4096,2000,1000,4095,2001,2,2000,2002,4096,3000,1999], 2000)),
        _rule("plim policer bandwidth must be a multiple of 1000000", P_L,
              _multq("P881", 2, L, [1000000,150000,2000000,150001,3000000,1000001,4000000,1999999,5000000,99999999,6000000,999999,7000000,150002,8000000], 1000000)),
        _rule("plim weight must be exactly 1000", P_M,
              _exactq("P881", 3, M, [1000,40,1000,10000,999,1000,1001,41,1000,9999,1002,1000,40,1000,998], 1000)),
        _rule("priority extend cos must be a multiple of 2", P_K,
              _multq("P881", 4, K, [0,1,2,7,4,5,6,3,1,7,5,3,1,7,5], 2)),
    ])
    prof("P882", "queue pause and cos standard", [
        _rule("strict-priority pause threshold must not exceed 90", P_N,
              _capq("P882", 1, N, [0,89,90,91,99,90,45,98,91,1,90,92,99,94,89], 90)),
        _rule("zero pause threshold must be at least 10", P_O,
              _floorq("P882", 2, O, [0,9,10,11,99,10,5,9,12,1,10,98,9,54,10], 10)),
        _rule("plim cos-value1 must be a multiple of 2", P_P,
              _multq("P882", 3, Pp, [0,1,2,7,4,5,6,3,1,7,5,3,1,7,5], 2)),
        _rule("plim cos-range start-range-val must be exactly 3", P_Q,
              _exactq("P882", 4, Q, [3,0,3,7,2,3,4,1,3,6,5,3,0,3,1], 3)),
    ])
    prof("P883", "cos range and trunk standard", [
        _rule("plim cos-range end-range-val must not exceed 5", P_R,
              _capq("P883", 1, R, [0,4,5,6,7,5,2,6,6,1,5,7,7,6,4], 5)),
        _rule("plim precedence-value1 must be at least 2", P_S,
              _floorq("P883", 2, S, [0,1,2,3,7,2,1,1,4,1,2,6,1,4,2], 2)),
        _rule("plim mpls exp must be a multiple of 2", P_T,
              _multq("P883", 3, T, [0,1,2,7,4,5,6,3,1,7,5,3,1,7,5], 2)),
        _rule("trunk native vlan-id must be exactly 100", P_U,
              _exactq("P883", 4, U, [100,1,100,4094,99,100,101,2,100,4093,102,100,1,100,98], 100)),
    ])
    prof("P884", "uplink-extension standard", [
        _rule("uplink-extension interface CEM-ACR must be exactly 100", P_V,
              _exactq("P884", 1, V, [100,0,100,255,99,100,101,1,100,254,102,100,0,100,98], 100)),
        _rule("uplink-extension interface Loopback must not exceed 1000000", P_W,
              _capq("P884", 2, W, [0,999999,1000000,1000001,2147483647,1000000,500000,2147483646,1000001,1,1000000,1000002,2147483647,1074241823,999999], 1000000)),
        _rule("uplink-extension interface MFR must be at least 5000", P_X,
              _floorq("P884", 3, X, [0,4999,5000,5001,2147483647,5000,2500,4999,5002,1,5000,2147483646,4999,1073744323,5000], 5000)),
        _rule("backup interface MFR must be exactly 12345", P_C,
              _exactq("P884", 4, C, [12345,0,12345,2147483647,12344,12345,12346,1,12345,2147483646,12347,12345,0,12345,12343], 12345)),
    ])
    return P


def _rs_profiles_holdout():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P885", "holdout standard", [
        _rule("backup interface CEM-ACR must be at least 50", P_A,
              _floorq("P885", 1, A, [0,49,50,51,255,50,25,49,52,1,50,254,49,152,50], 50)),
        _rule("carrier-delay msec must not exceed 800", P_D,
              _capq("P885", 2, D, [0,799,800,801,1000,800,400,999,801,1,800,802,1000,900,799], 800)),
        _rule("port-security aging time must be a multiple of 30", P_H,
              _multq("P885", 3, H, [30,1,60,29,90,1440,120,1439,150,2,180,1438,210,31,240], 30)),
        _rule("trunk native vlan-id must be exactly 1000", P_U,
              _exactq("P885", 4, U, [1000,1,1000,4094,999,1000,1001,2,1000,4093,1002,1000,1,1000,998], 1000)),
    ])
    prof("P886", "holdout standard", [
        _rule("plim policer bandwidth must not exceed 50000000", P_L,
              _capq("P886", 1, L, [150000,49999999,50000000,50000001,100000000,50000000,25075000,99999999,50000001,150001,50000000,50000002,100000000,75000000,49999999], 50000000)),
        _rule("plim weight must be at least 100", P_M,
              _floorq("P886", 2, M, [40,99,100,101,10000,100,70,99,102,41,100,9999,99,5050,100], 100)),
        _rule("port-security max-addresses must be exactly 500", P_I,
              _exactq("P886", 3, I, [500,1,500,4097,499,500,501,2,500,4096,502,500,1,500,498], 500)),
        _rule("uplink-extension interface Loopback must be at least 100000", P_W,
              _floorq("P886", 4, W, [0,99999,100000,100001,2147483647,100000,50000,99999,100002,1,100000,2147483646,99999,1073791823,100000], 100000)),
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
    if not batch_guard("rs_ucse", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = _rs_records(_rs_profiles243(), "V243-RS", "rs243",
                          "template_instance_v243", facts, revs)
    records, n_dedup = dedupe(records, all_prompts(
        exclude=PARTS / "rs_ucse.jsonl"))
    assert_train_clean(records, "rs_ucse")
    assign_splits(records, quota=24)
    write_part("rs_ucse", records)
    return report("rs_ucse", {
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
    out = _rs_records(_rs_profiles_holdout(), "V243-HRS", "hrs243",
                      "template_instance_v243_holdout", facts, revs)
    for r in out:
        r["split"] = "held_out_v243"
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
PART_NAMES = ("rs_ucse",)


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v243 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v243]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v243 parts")
    train_add = sorted((r for r in all_v243 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v243 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v243_additions.jsonl", train_add),
                        ("dev_v243_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/home/hatch/workspace/goals/small-ai-model-for-networking/hidden_files/v243cov/{out_name}")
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
    # v235 added no files (probe-stopped tranche); v236-v242 follow
    for n in range(93, 235):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    for n in range(236, 243):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before243.json")
    after = coverage(base_files + [CORPUS / "train_v243_additions.jsonl",
                                   CORPUS / "dev_v243_additions.jsonl"],
                     "after243.json")
    addendum = {
        "corpus":  "v243 additions (tranche 240, DEPTH, RS, "
                   "ucse interface-native profiles P879-P884 only; "
                   "train/dev only; benchmark v1, corpora v1-v242 "
                   "and holdouts v3-v242 frozen, untouched; no new "
                   "combined file — the v3 combined train remains "
                   "the checkpoint)",
        "generator": "gen_corpus_v243.py",
        "plan": "yang-learn/CORPUS_V243_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V243_LOG.md",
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
        "held_out_v243": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v243.jsonl",
            "overlap":  "zero prompts shared with any v1-v243 "
                        "train/dev file, holdout-v3..v242 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v243_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68248,
            "before_v243_raw": before["covered_strict_count"],
            "before_v243_normalized":
                before["covered_strict_normalized"],
            "with_v243_additions_raw": after["covered_strict_count"],
            "with_v243_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note":  "not computed in this build (same as v4-v242): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "RS verdicts via in-generator declarative "
                      "predicates over pyang facts (v3-v5, v23, v25, v27, v29, v31, v33, v44, v46, v62, v64, v66, v68, v70, v73, v75, v77, v79, v81, v83, v85, v87, v89, v91, v94, v96, v99, v101, v103, v105, v107, v109, v111, v113, v115, v117, v119, v121, v123, v125, v127, v129, v131, v133, v135, v137, v139, v141, v143, v145, v147, v149, v151, v153, v155, v157, v159, v161, v163, v165, v167, v169, v171, v173, v175, v177, v179, v181, v183, v185, v187, v189, v195, v197, v199, v201, v203, v205, v207, v209, v211, v213, v215, v217, v219, v221, v223, v225, v227, v229, v232, v234, v237, v239, v241, v243 method); every batch independently "
                      "verified by fresh checker code "
                      "(verify_v243_rs.py, verify_v243_holdout.py) "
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
            "Cisco-IOS-XE-ip and Cisco-IOS-XE-umbrella and for "
            "Cisco-IOS-XE-mdns-gateway (v76) and for "
            "Cisco-IOS-XE-track (v78), and the three direct radius-server leaves fail as plain members of their own container (v80), and the five snmp pimstdmib period leaves fail on the Cisco-IOS-XE-multicast:pimstdmib member (v84), and all 19 buffers candidates fail (v86), and the four mac classes and two system mmode classes fail (v88), and the 83 smaller-subtree classes fail (v90), and the v92 probe found "
            "the whole /native/ip + /native/ipv6 trees NO-GO "
            "(195 classes, RawMemberError), and the four ospfv3 "
            "multi-area-id-cost classes reject leaf-omitted "
            "SR/TE states (v95/v106/v116/v126/v136/v146/v156/v166), and the isis authentication-lan "
            "mode/options class rejects SR/TE after-states "
            "(v97; repeated in v108/v118/v128/v138/v148/v158/v168/v178/v190), and the 11 NO-GO "
            "ucse classes of the v242 probe were "
            "excluded at plan time (via NO_GO in v242); the 3 deferred protocol-subtree GO classes of the v242 probe stay deferred. Extending the library requires "
            "re-validating all prior verdicts and was NOT done.",
            "VRF_DEF_MUST: static routes under ip/route/vrf "
            "require a full /native/vrf definition subtree to "
            "satisfy a cross-tree must; VRF route variants remain "
            "out of IV/SR/TE scope.",
            "NO_RENDERER: no deterministic CLI renderer exists "
            "for the new families, so PV was skipped for them."]}
    (CORPUS / "manifest_v243_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v243": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "rs_ucse": gen_rs}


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
