#!/usr/bin/env python3
"""Corpus v271 generator — DEPTH tranche 268 (RS, CEM-ACR profiles).

Plan: yang-learn/CORPUS_V271_PLAN.md. Corpus v1–v270 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v271/*.jsonl,
corpus/holdout_v271.jsonl, corpus/train_v271_additions.jsonl,
corpus/dev_v271_additions.jsonl, corpus/manifest_v271_addendum.json.

RS method is v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44/v46/v48/v50/v54/v56/v58/v60/v62/v64/v66/v68/v70/v73/v75/v77/v79/v81/v83/v85/v87/v89/v91/v94/v96/v99/v101/v103/v105/v107/v109/v111/v113/v115/v117/v119/v121/v123/v125/v127/v129/v131/v133/v135/v137/v139/v141/v143/v145/v147/v149/v151/v153/v155/v157/v159/v161/v163/v165/v167/v169/v171/v173/v175/v177/v179-v269's, unchanged:
hand-authored deployment profiles (P991–P996 train, P997/P998
holdout) embedded in the prompt; each rule is a declarative
predicate over CEM-ACR pvc leaves whose base facts come ONLY
from pyang (wide load, via gen_corpus_v4.wide_facts / the v270 classes() table). Source modules
are resolved through the transparent-to-full path index with a
src_modules_any fallback (the v45 _src_for pattern). Profile
verdicts are computed by the in-generator predicates and
re-evaluated independently by verify_v271_rs.py /
verify_v271_holdout.py (fresh code that parses the rule text and
tested value(s) back out of each prompt). Holdout-v271 (P997/P998)
is generated BEFORE the train part and its profile ids never
appear in train/dev (asserted). Every profile targets four
DISTINCT leaves (the v23 P32 collision lesson). Supply note
(plan §1): the v270 GO set carries 24 classes (21 range /
3 enumeration); this tranche RS-targets the 21 range classes
only (the 3 enumeration classes keep their v270 IV/SR/TE depth);
with 24 rule slots over 21 leaves, 3 leaves are reused ACROSS
profiles — each time with a DIFFERENT predicate, never within
one profile; disclosed in the plan.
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
PARTS = CORPUS / "parts_v271"
HOLDOUT_FILE = CORPUS / "holdout_v271.jsonl"

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v271_" not in p.name and p.name != "holdout_v271.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v271":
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
    """Holdout profiles P997/P998 never appear in train/dev."""
    for r in records:
        blob = r["prompt"] + r["completion"]
        for pid in ("P997", "P998"):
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


# ------------------------------------------------- v270 paths
# The 21 RS-targeted range leaves (plan §1) — the range classes
# of the v270 classes() table, transparent paths verbatim from
# that table (re-derived 2026-12-13: exactly 24 classes, 21
# range / 3 enumeration, matching the v270 derivation; the 3
# enumeration classes are not RS targets in this tranche).
BASE = "/native/interface/CEM-ACR/pvc"
P_A = BASE + "/bridge-dot1q/encap"
P_B = BASE + "/dialer/pool-member"
P_C = BASE + "/encapsulation-pvc/aal5autoppp/Virtual-Template"
P_D = BASE + "/encapsulation-pvc/aal5ciscoppp/Virtual-Template"
P_E = BASE + "/encapsulation-pvc/aal5mux/ppp/Virtual-Template"
P_F = BASE + "/oam-pvc/loopback-frequency"
P_G = BASE + "/oam-pvc/manage/loopback-freq"
P_H = BASE + "/oam/retry/retry-count-DOWN"
P_I = BASE + "/oam/retry/retry-count-UP"
P_J = BASE + "/oam/retry/retry-poll-freq"
P_K = BASE + "/pvc-encapsulation/aal5autoppp/Virtual-Template"
P_L = BASE + "/pvc-encapsulation/aal5ciscoppp/Virtual-Template"
P_M = BASE + "/pvc-encapsulation/aal5mux/ppp/Virtual-Template"
P_N = BASE + "/vbr-nrt/MCR"
P_O = BASE + "/vbr-nrt/PCR"
P_P = BASE + "/vbr-rt/Burst-cell-size"
P_Q = BASE + "/vbr-rt/PCR"
P_R = BASE + "/xconnect-pw-class/xconnect/vcid"
P_S = BASE + "/xconnect/backup/peer/priority"
P_T = BASE + "/xconnect/backup/peer/vcid"
P_U = BASE + "/xconnect/vcid"

A = "The CEM-ACR pvc bridge dot-one-q encap"
B = "The CEM-ACR pvc dialer pool-member"
C = "The CEM-ACR pvc encapsulation aal-five autoppp Virtual-Template"
D = "The CEM-ACR pvc encapsulation aal-five ciscoppp Virtual-Template"
E = "The CEM-ACR pvc encapsulation aal-five mux ppp Virtual-Template"
F = "The CEM-ACR pvc oam loopback-frequency"
G = "The CEM-ACR pvc oam manage loopback-freq"
H = "The CEM-ACR pvc oam retry-count-DOWN"
I = "The CEM-ACR pvc oam retry-count-UP"
J = "The CEM-ACR pvc oam retry-poll-freq"
K = "The CEM-ACR pvc pvc-encapsulation aal-five autoppp Virtual-Template"
L = "The CEM-ACR pvc pvc-encapsulation aal-five ciscoppp Virtual-Template"
M = "The CEM-ACR pvc pvc-encapsulation aal-five mux ppp Virtual-Template"
N = "The CEM-ACR pvc vbr-nrt MCR"
O = "The CEM-ACR pvc vbr-nrt PCR"
P = "The CEM-ACR pvc vbr-rt Burst-cell-size"
Q = "The CEM-ACR pvc vbr-rt PCR"
R = "The CEM-ACR pvc xconnect-pw-class vcid"
S = "The CEM-ACR pvc xconnect backup peer priority"
T = "The CEM-ACR pvc xconnect backup peer vcid"
U = "The CEM-ACR pvc xconnect vcid"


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


def _rs_profiles271():
    PROFS = []
    def prof(pid, title, rules):
        PROFS.append({"pid": pid, "title": title, "rules": rules})
    prof("P991", "CEM-ACR pvc encap standard", [
        _rule("CEM-ACR pvc bridge dot-one-q encap must not exceed 2000", P_A,
              _capq("P991", 1, A, [1,100,1000,1999,2000,2001,3000,4094,2000,1500,2000,2001,2,2001,1750], 2000)),
        _rule("CEM-ACR pvc dialer pool-member must be at least 10", P_B,
              _floorq("P991", 2, B, [1,2,9,10,11,100,255,10,10,9,10,200,3,11,50], 10)),
        _rule("CEM-ACR pvc encapsulation aal-five autoppp Virtual-Template must be a multiple of 5", P_C,
              _multq("P991", 3, C, [0,5,100,1000,2000,1,99,123,1000,2005,5,500,77,4095,900], 5)),
        _rule("CEM-ACR pvc encapsulation aal-five ciscoppp Virtual-Template must be exactly 100", P_D,
              _exactq("P991", 4, D, [100,0,100,100,99,100,101,4095,100,50,100,200,100,100,1], 100)),
    ])
    prof("P992", "CEM-ACR pvc template standard", [
        _rule("CEM-ACR pvc encapsulation aal-five mux ppp Virtual-Template must not exceed 2000", P_E,
              _capq("P992", 1, E, [0,100,1000,1999,2000,2001,3000,4095,2000,1500,2000,2001,1,2001,1750], 2000)),
        _rule("CEM-ACR pvc oam loopback-frequency must be at least 10", P_F,
              _floorq("P992", 2, F, [0,1,9,10,11,100,600,10,10,9,10,500,2,11,50], 10)),
        _rule("CEM-ACR pvc oam manage loopback-freq must be a multiple of 5", P_G,
              _multq("P992", 3, G, [0,5,100,200,500,1,99,123,200,205,5,150,77,595,90], 5)),
        _rule("CEM-ACR pvc oam retry-count-DOWN must be exactly 100", P_H,
              _exactq("P992", 4, H, [100,1,100,100,99,100,101,600,100,50,100,200,100,100,2], 100)),
    ])
    prof("P993", "CEM-ACR pvc oam standard", [
        _rule("CEM-ACR pvc oam retry-count-UP must not exceed 300", P_I,
              _capq("P993", 1, I, [1,10,100,299,300,301,500,600,300,150,300,301,2,301,250], 300)),
        _rule("CEM-ACR pvc oam retry-poll-freq must be at least 100", P_J,
              _floorq("P993", 2, J, [1,10,99,100,101,500,1000,100,100,99,100,900,2,101,200], 100)),
        _rule("CEM-ACR pvc pvc-encapsulation aal-five autoppp Virtual-Template must be a multiple of 5", P_K,
              _multq("P993", 3, K, [0,5,100,1000,2000,1,99,123,1000,2005,5,500,77,4095,900], 5)),
        _rule("CEM-ACR pvc pvc-encapsulation aal-five ciscoppp Virtual-Template must be exactly 100", P_L,
              _exactq("P993", 4, L, [100,0,100,100,99,100,101,4095,100,50,100,200,100,100,1], 100)),
    ])
    prof("P994", "CEM-ACR pvc vbr standard", [
        _rule("CEM-ACR pvc pvc-encapsulation aal-five mux ppp Virtual-Template must not exceed 2000", P_M,
              _capq("P994", 1, M, [0,100,1000,1999,2000,2001,3000,4095,2000,1500,2000,2001,1,2001,1750], 2000)),
        _rule("CEM-ACR pvc vbr-nrt MCR must be at least 1000", P_N,
              _floorq("P994", 2, N, [1,100,999,1000,1001,5000,65535,1000,1000,999,1000,10000,2,1001,2000], 1000)),
        _rule("CEM-ACR pvc vbr-nrt PCR must be a multiple of 10", P_O,
              _multq("P994", 3, O, [50,100,1000,10000,20000,55,99,123,1000,1005,50,500,77,24990,90], 10)),
        _rule("CEM-ACR pvc vbr-rt Burst-cell-size must be exactly 1000", P_P,
              _exactq("P994", 4, P, [1000,1,1000,1000,999,1000,1001,65535,1000,500,1000,2000,1000,1000,2], 1000)),
    ])
    prof("P995", "CEM-ACR pvc rate standard", [
        _rule("CEM-ACR pvc vbr-rt PCR must not exceed 10000", P_Q,
              _capq("P995", 1, Q, [48,100,1000,9999,10000,10001,20000,25000,10000,5000,10000,10001,49,10001,7500], 10000)),
        _rule("CEM-ACR pvc xconnect-pw-class vcid must be at least 1000", P_R,
              _floorq("P995", 2, R, [1,100,999,1000,1001,5000,4294967295,1000,1000,999,1000,10000,2,1001,2000], 1000)),
        _rule("CEM-ACR pvc xconnect backup peer priority must be a multiple of 2", P_S,
              _multq("P995", 3, S, [2,4,6,8,10,1,3,5,6,9,2,8,7,10,4], 2)),
        _rule("CEM-ACR pvc xconnect backup peer vcid must be exactly 5000", P_T,
              _exactq("P995", 4, T, [5000,1,5000,5000,4999,5000,5001,100000,5000,2500,5000,10000,5000,5000,2], 5000)),
    ])
    prof("P996", "CEM-ACR pvc xconnect standard", [
        _rule("CEM-ACR pvc xconnect vcid must not exceed 1000000", P_U,
              _capq("P996", 1, U, [1,100,1000,999999,1000000,1000001,2000000,4294967295,1000000,500000,1000000,1000001,2,1000001,750000], 1000000)),
        _rule("CEM-ACR pvc bridge dot-one-q encap must be at least 100", P_A,
              _floorq("P996", 2, A, [1,10,99,100,101,1000,4094,100,100,99,100,2000,2,101,500], 100)),
        _rule("CEM-ACR pvc oam loopback-frequency must be a multiple of 10", P_F,
              _multq("P996", 3, F, [0,10,100,200,500,1,99,123,200,205,10,150,77,590,90], 10)),
        _rule("CEM-ACR pvc vbr-nrt MCR must be exactly 5000", P_N,
              _exactq("P996", 4, N, [5000,1,5000,5000,4999,5000,5001,65535,5000,2500,5000,10000,5000,5000,2], 5000)),
    ])
    return PROFS


def _rs_profiles_holdout271():
    PROFS = []
    def prof(pid, title, rules):
        PROFS.append({"pid": pid, "title": title, "rules": rules})
    prof("P997", "CEM-ACR pvc holdout standard", [
        _rule("CEM-ACR pvc dialer pool-member must not exceed 200", P_B,
              _capq("P997", 1, B, [1,10,100,199,200,201,250,255,200,150,200,201,2,201,175], 200)),
        _rule("CEM-ACR pvc oam retry-count-DOWN must be at least 50", P_H,
              _floorq("P997", 2, H, [1,10,49,50,51,100,600,50,50,49,50,500,2,51,75], 50)),
        _rule("CEM-ACR pvc vbr-nrt PCR must be exactly 5000", P_O,
              _exactq("P997", 3, O, [5000,48,5000,5000,4999,5000,5001,25000,5000,2500,5000,10000,5000,5000,49], 5000)),
        _rule("CEM-ACR pvc xconnect backup peer priority must not exceed 8", P_S,
              _capq("P997", 4, S, [1,2,5,7,8,9,10,8,8,7,8,9,1,9,6], 8)),
    ])
    prof("P998", "CEM-ACR pvc holdout second standard", [
        _rule("CEM-ACR pvc oam retry-poll-freq must not exceed 500", P_J,
              _capq("P998", 1, J, [1,10,100,499,500,501,900,1000,500,250,500,501,2,501,400], 500)),
        _rule("CEM-ACR pvc vbr-rt PCR must be at least 1000", P_Q,
              _floorq("P998", 2, Q, [48,100,999,1000,1001,5000,25000,1000,1000,999,1000,10000,49,1001,2000], 1000)),
        _rule("CEM-ACR pvc xconnect vcid must be a multiple of 1000", P_U,
              _multq("P998", 3, U, [1000,2000,5000,32000,64000,1,999,1500,30000,12300,1000,7000,2500,63999,9000], 1000)),
        _rule("CEM-ACR pvc oam manage loopback-freq must be exactly 300", P_G,
              _exactq("P998", 4, G, [300,0,300,300,299,300,301,600,300,150,300,450,300,300,1], 300)),
    ])
    return PROFS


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
    if not batch_guard("rs_cemacr", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = _rs_records(_rs_profiles271(), "V271-RS", "rs271",
                          "template_instance_v271", facts, revs)
    records, n_dedup = dedupe(records, all_prompts(
        exclude=PARTS / "rs_cemacr.jsonl"))
    assert_train_clean(records, "rs_cemacr")
    assign_splits(records, quota=24)
    write_part("rs_cemacr", records)
    return report("rs_cemacr", {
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
    out = _rs_records(_rs_profiles_holdout271(), "V271-HRS", "hrs271",
                      "template_instance_v271_holdout", facts, revs)
    for r in out:
        r["split"] = "held_out_v271"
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
PART_NAMES = ("rs_cemacr",)


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v271 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v271]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v271 parts")
    train_add = sorted((r for r in all_v271 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v271 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v271_additions.jsonl", train_add),
                        ("dev_v271_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/home/hatch/workspace/goals/small-ai-model-for-networking/hidden_files/v271cov/{out_name}")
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
    # v235 added no files (probe-stopped tranche); v236-v270 follow
    for n in range(93, 235):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    for n in range(236, 271):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before271.json")
    after = coverage(base_files + [CORPUS / "train_v271_additions.jsonl",
                                   CORPUS / "dev_v271_additions.jsonl"],
                     "after271.json")
    addendum = {
        "corpus":  "v271 additions (tranche 268, DEPTH, RS, "
                   "CEM-ACR profiles P991-P996 only; "
                   "train/dev only; benchmark v1, corpora v1-v270 "
                   "and holdouts v3-v270 frozen, untouched; no new "
                   "combined file — the v3 combined train remains "
                   "the checkpoint)",
        "generator": "gen_corpus_v271.py",
        "plan": "yang-learn/CORPUS_V271_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V271_LOG.md",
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
        "held_out_v271": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v271.jsonl",
            "overlap":  "zero prompts shared with any v1-v271 "
                        "train/dev file, holdout-v3..v270 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v271_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68250,
            "before_v271_raw": before["covered_strict_count"],
            "before_v271_normalized":
                before["covered_strict_normalized"],
            "with_v271_additions_raw": after["covered_strict_count"],
            "with_v271_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note":  "not computed in this build (same as v4-v270): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "RS verdicts via in-generator declarative "
                      "predicates over pyang facts (v3-v5, v23, "
                      "v25, v27, v29, v31, v33, v44, v46, v62, v64, "
                      "v66, v68, v70, v73, v75, v77, v79, v81, v83, v85, v87, v89, v91, v94, v96, v99, v101, v103, v105, v107, v109, v111, v113, v115, v117, v119, v121, v123, v125, v127, v129, v131, v133, v135, v137, v139, v141, v143, v145, v147, v149, v151, v153, v155, v157, v159, v161, v163, v165, v167, v169, v171, v173, v175, v177, v179-v269, v271 method); every batch independently "
                      "verified by fresh checker code "
                      "(verify_v271_rs.py, verify_v271_holdout.py) "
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
            "Cisco-IOS-XE-track (v78), and the v92 probe found "
            "the whole /native/ip + /native/ipv6 trees NO-GO "
            "(195 classes, RawMemberError), and the four ospfv3 "
            "multi-area-id-cost classes reject leaf-omitted "
            "SR/TE states (v95/v106/v116/v126/v136/v146), and the isis authentication-lan "
            "mode/options class rejects SR/TE after-states "
            "(v97; repeated in v108/v118/v128/v138/v148/v158/v168), and the 21 NO-GO "
            "CEM-ACR classes of the v270 probe were "
            "excluded at plan time and the 21 range classes are in scope for RS in v271 (the 24 GO classes were built for IV/SR/TE in v270; the 3 enumeration classes keep that depth and are not RS targets here). Extending the library requires "
            "re-validating all prior verdicts and was NOT done.",
            "VRF_DEF_MUST: static routes under ip/route/vrf "
            "require a full /native/vrf definition subtree to "
            "satisfy a cross-tree must; VRF route variants remain "
            "out of IV/SR/TE scope.",
            "PCS_PARENT_MUST: Port-channel-subinterface ground "
            "stays blocked under the chain-only method (v235).",
            "NO_RENDERER: no deterministic CLI renderer exists "
            "for the new families, so PV was skipped for them."]}
    (CORPUS / "manifest_v271_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v271": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "rs_cemacr": gen_rs}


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
