#!/usr/bin/env python3
"""Corpus v279 generator — DEPTH tranche 276 (RS, ATM-ACRsubinterface profiles).

Plan: yang-learn/CORPUS_V279_PLAN.md. Corpus v1–v278 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v279/*.jsonl,
corpus/holdout_v279.jsonl, corpus/train_v279_additions.jsonl,
corpus/dev_v279_additions.jsonl, corpus/manifest_v279_addendum.json.

RS method is v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44/v46/v48/v50/v54/v56/v58/v60/v62/v64/v66/v68/v70/v73/v75/v77/v79/v81/v83/v85/v87/v89/v91/v94/v96/v99/v101/v103/v105/v107/v109/v111/v113/v115/v117/v119/v121/v123/v125/v127/v129/v131/v133/v135/v137/v139/v141/v143/v145/v147/v149/v151/v153/v155/v157/v159/v161/v163/v165/v167/v169/v171/v173/v175/v177/v179-v277's, unchanged:
hand-authored deployment profiles (P1023–P1028 train, P1029/P1030
holdout) embedded in the prompt; each rule is a declarative
predicate over ATM-ACRsubinterface ATM-ACR leaves whose base facts come ONLY
from pyang (wide load, via gen_corpus_v4.wide_facts / the v278 classes() table). Source modules
are resolved through the transparent-to-full path index with a
src_modules_any fallback (the v45 _src_for pattern). Profile
verdicts are computed by the in-generator predicates and
re-evaluated independently by verify_v279_rs.py /
verify_v279_holdout.py (fresh code that parses the rule text and
tested value(s) back out of each prompt). Holdout-v279 (P1029/P1030)
is generated BEFORE the train part and its profile ids never
appear in train/dev (asserted). Every profile targets four
DISTINCT leaves (the v23 P32 collision lesson). Supply note
(plan §1): the v278 GO set carries 24 classes (21 range /
3 enumeration); this tranche RS-targets all 21 range classes
only (the 3 enumeration classes keep their v278 IV/SR/TE depth);
the 24 rule slots cover the 21 distinct leaves with three
leaves (bridge encap, dialer pool-member, encapsulation
autoppp Virtual-Template) used in exactly 2 train profiles
under two DIFFERENT predicates each, so no leaf is reused
within one profile and no reused leaf repeats a predicate
across its train profiles; the holdout profiles re-predicate
single-use train leaves with different predicates and
thresholds; disclosed in the plan. NOTE: the v278 plan/log
text's "22 range / 2 enumeration" split was a miscount — the
v278 classes() derivation itself (re-run for this tranche)
gives 21 range / 3 enumeration; the class set is unchanged.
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
PARTS = CORPUS / "parts_v279"
HOLDOUT_FILE = CORPUS / "holdout_v279.jsonl"

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v279_" not in p.name and p.name != "holdout_v279.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v279":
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
    """Holdout profiles P1029/P1030 never appear in train/dev."""
    for r in records:
        blob = r["prompt"] + r["completion"]
        for pid in ("P1029", "P1030"):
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


# ------------------------------------------------- v278 paths
# The 21 RS-targeted range leaves (plan §1) — all of the range
# classes of the v278 classes() table, transparent paths
# verbatim from that table (re-derived 2026-12-14: exactly 24
# classes, 21 range / 3 enumeration, matching the v278
# derivation; the 3 enumeration classes are not RS targets in
# this tranche).
BASE = "/native/interface/ATM-ACRsubinterface/ATM-ACR"
P_A = BASE + "/pvc/bridge-dot1q/encap"
P_B = BASE + "/pvc/dialer/pool-member"
P_C = BASE + "/pvc/encapsulation-pvc/aal5autoppp/Virtual-Template"
P_D = BASE + "/pvc/encapsulation-pvc/aal5ciscoppp/Virtual-Template"
P_E = BASE + "/pvc/encapsulation-pvc/aal5mux/ppp/Virtual-Template"
P_F = BASE + "/pvc/oam-pvc/loopback-frequency"
P_G = BASE + "/pvc/oam-pvc/manage/loopback-freq"
P_H = BASE + "/pvc/oam/retry/retry-count-DOWN"
P_I = BASE + "/pvc/oam/retry/retry-count-UP"
P_J = BASE + "/pvc/oam/retry/retry-poll-freq"
P_K = BASE + "/pvc/pvc-encapsulation/aal5autoppp/Virtual-Template"
P_L = BASE + "/pvc/pvc-encapsulation/aal5ciscoppp/Virtual-Template"
P_M = BASE + "/pvc/pvc-encapsulation/aal5mux/ppp/Virtual-Template"
P_N = BASE + "/pvc/vbr-nrt/MCR"
P_O = BASE + "/pvc/vbr-nrt/PCR"
P_P = BASE + "/pvc/vbr-rt/Burst-cell-size"
P_Q = BASE + "/pvc/vbr-rt/PCR"
P_R = BASE + "/pvc/xconnect-pw-class/xconnect/vcid"
P_S = BASE + "/pvc/xconnect/backup/peer/priority"
P_T = BASE + "/pvc/xconnect/backup/peer/vcid"
P_U = BASE + "/pvc/xconnect/vcid"

A = "The ATM-ACRsubinterface ATM-ACR pvc bridge dot-one-q encap"
B = "The ATM-ACRsubinterface ATM-ACR pvc dialer pool-member"
C = "The ATM-ACRsubinterface ATM-ACR pvc encapsulation-pvc aal-five autoppp Virtual-Template"
D = "The ATM-ACRsubinterface ATM-ACR pvc encapsulation-pvc aal-five ciscoppp Virtual-Template"
E = "The ATM-ACRsubinterface ATM-ACR pvc encapsulation-pvc aal-five mux ppp Virtual-Template"
F = "The ATM-ACRsubinterface ATM-ACR pvc oam-pvc loopback-frequency"
G = "The ATM-ACRsubinterface ATM-ACR pvc oam-pvc manage loopback-freq"
H = "The ATM-ACRsubinterface ATM-ACR pvc oam retry retry-count-DOWN"
I = "The ATM-ACRsubinterface ATM-ACR pvc oam retry retry-count-UP"
J = "The ATM-ACRsubinterface ATM-ACR pvc oam retry retry-poll-freq"
K = "The ATM-ACRsubinterface ATM-ACR pvc pvc-encapsulation aal-five autoppp Virtual-Template"
L = "The ATM-ACRsubinterface ATM-ACR pvc pvc-encapsulation aal-five ciscoppp Virtual-Template"
M = "The ATM-ACRsubinterface ATM-ACR pvc pvc-encapsulation aal-five mux ppp Virtual-Template"
N = "The ATM-ACRsubinterface ATM-ACR pvc vbr-nrt MCR"
O = "The ATM-ACRsubinterface ATM-ACR pvc vbr-nrt PCR"
P = "The ATM-ACRsubinterface ATM-ACR pvc vbr-rt Burst-cell-size"
Q = "The ATM-ACRsubinterface ATM-ACR pvc vbr-rt PCR"
R = "The ATM-ACRsubinterface ATM-ACR pvc xconnect-pw-class xconnect vcid"
S = "The ATM-ACRsubinterface ATM-ACR pvc xconnect backup peer priority"
T = "The ATM-ACRsubinterface ATM-ACR pvc xconnect backup peer vcid"
U = "The ATM-ACRsubinterface ATM-ACR pvc xconnect vcid"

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


def _rs_profiles279():
    PROFS = []
    def prof(pid, title, rules):
        PROFS.append({"pid": pid, "title": title, "rules": rules})
    prof("P1023", "ATM-ACRsubinterface pvc standard", [
        _rule("ATM-ACRsubinterface ATM-ACR pvc bridge dot-one-q encap must not exceed 2000", P_A,
              _capq("P1023", 1, A, [1, 2, 1000, 1999, 2000, 2000, 2001, 4094, 2000, 1000, 2000, 2001, 1, 2001, 3047], 2000)),
        _rule("ATM-ACRsubinterface ATM-ACR pvc dialer pool-member must be at least 10", P_B,
              _floorq("P1023", 2, B, [1, 2, 9, 10, 10, 11, 255, 10, 10, 9, 10, 255, 1, 11, 132], 10)),
        _rule("ATM-ACRsubinterface ATM-ACR pvc encapsulation-pvc aal-five autoppp Virtual-Template must be a multiple of 5", P_C,
              _multq("P1023", 3, C, [0, 5, 10, 15, 20, 1, 2, 3, 25, 30, 4, 35, 6, 40, 45], 5)),
        _rule("ATM-ACRsubinterface ATM-ACR pvc encapsulation-pvc aal-five ciscoppp Virtual-Template must be exactly 100", P_D,
              _exactq("P1023", 4, D, [100, 0, 100, 100, 99, 100, 101, 4095, 100, 50, 100, 4095, 100, 100, 1], 100)),
    ])
    prof("P1024", "ATM-ACRsubinterface template standard", [
        _rule("ATM-ACRsubinterface ATM-ACR pvc encapsulation-pvc aal-five mux ppp Virtual-Template must not exceed 2000", P_E,
              _capq("P1024", 1, E, [0, 1, 1000, 1999, 2000, 2000, 2001, 4095, 2000, 1000, 2000, 2001, 0, 2001, 3047], 2000)),
        _rule("ATM-ACRsubinterface ATM-ACR pvc oam-pvc loopback-frequency must be at least 100", P_F,
              _floorq("P1024", 2, F, [0, 1, 99, 100, 100, 101, 600, 100, 100, 99, 100, 600, 0, 101, 350], 100)),
        _rule("ATM-ACRsubinterface ATM-ACR pvc oam-pvc manage loopback-freq must be a multiple of 5", P_G,
              _multq("P1024", 3, G, [0, 5, 10, 15, 20, 1, 2, 3, 25, 30, 4, 35, 6, 40, 45], 5)),
        _rule("ATM-ACRsubinterface ATM-ACR pvc oam retry retry-count-DOWN must be exactly 100", P_H,
              _exactq("P1024", 4, H, [100, 1, 100, 100, 99, 100, 101, 600, 100, 50, 100, 600, 100, 100, 2], 100)),
    ])
    prof("P1025", "ATM-ACRsubinterface oam standard", [
        _rule("ATM-ACRsubinterface ATM-ACR pvc oam retry retry-count-UP must not exceed 300", P_I,
              _capq("P1025", 1, I, [1, 2, 150, 299, 300, 300, 301, 600, 300, 150, 300, 301, 1, 301, 450], 300)),
        _rule("ATM-ACRsubinterface ATM-ACR pvc oam retry retry-poll-freq must be at least 100", P_J,
              _floorq("P1025", 2, J, [1, 2, 99, 100, 100, 101, 1000, 100, 100, 99, 100, 1000, 1, 101, 550], 100)),
        _rule("ATM-ACRsubinterface ATM-ACR pvc pvc-encapsulation aal-five autoppp Virtual-Template must be a multiple of 10", P_K,
              _multq("P1025", 3, K, [0, 10, 20, 30, 40, 1, 2, 3, 50, 60, 4, 70, 5, 80, 90], 10)),
        _rule("ATM-ACRsubinterface ATM-ACR pvc pvc-encapsulation aal-five ciscoppp Virtual-Template must be exactly 100", P_L,
              _exactq("P1025", 4, L, [100, 0, 100, 100, 99, 100, 101, 4095, 100, 50, 100, 4095, 100, 100, 1], 100)),
    ])
    prof("P1026", "ATM-ACRsubinterface rate standard", [
        _rule("ATM-ACRsubinterface ATM-ACR pvc pvc-encapsulation aal-five mux ppp Virtual-Template must not exceed 2000", P_M,
              _capq("P1026", 1, M, [0, 1, 1000, 1999, 2000, 2000, 2001, 4095, 2000, 1000, 2000, 2001, 0, 2001, 3047], 2000)),
        _rule("ATM-ACRsubinterface ATM-ACR pvc vbr-nrt MCR must be at least 1000", P_N,
              _floorq("P1026", 2, N, [1, 2, 999, 1000, 1000, 1001, 65535, 1000, 1000, 999, 1000, 65535, 1, 1001, 33267], 1000)),
        _rule("ATM-ACRsubinterface ATM-ACR pvc vbr-nrt PCR must be a multiple of 10", P_O,
              _multq("P1026", 3, O, [50, 60, 70, 80, 90, 48, 49, 51, 100, 110, 52, 120, 53, 130, 140], 10)),
        _rule("ATM-ACRsubinterface ATM-ACR pvc vbr-rt Burst-cell-size must be exactly 5000", P_P,
              _exactq("P1026", 4, P, [5000, 1, 5000, 5000, 4999, 5000, 5001, 65535, 5000, 2500, 5000, 65535, 5000, 5000, 2], 5000)),
    ])
    prof("P1027", "ATM-ACRsubinterface xconnect standard", [
        _rule("ATM-ACRsubinterface ATM-ACR pvc vbr-rt PCR must not exceed 10000", P_Q,
              _capq("P1027", 1, Q, [48, 49, 5024, 9999, 10000, 10000, 10001, 25000, 10000, 5024, 10000, 10001, 48, 10001, 17500], 10000)),
        _rule("ATM-ACRsubinterface ATM-ACR pvc xconnect-pw-class xconnect vcid must be at least 1000", P_R,
              _floorq("P1027", 2, R, [1, 2, 999, 1000, 1000, 1001, 4294967295, 1000, 1000, 999, 1000, 4294967295, 1, 1001, 2147484147], 1000)),
        _rule("ATM-ACRsubinterface ATM-ACR pvc xconnect backup peer priority must be a multiple of 5", P_S,
              _multq("P1027", 3, S, [5, 10, 5, 10, 5, 1, 2, 3, 10, 5, 4, 10, 6, 5, 10], 5)),
        _rule("ATM-ACRsubinterface ATM-ACR pvc xconnect backup peer vcid must be exactly 100000", P_T,
              _exactq("P1027", 4, T, [100000, 1, 100000, 100000, 99999, 100000, 100001, 4294967295, 100000, 50000, 100000, 4294967295, 100000, 100000, 2], 100000)),
    ])
    prof("P1028", "ATM-ACRsubinterface reuse standard", [
        _rule("ATM-ACRsubinterface ATM-ACR pvc xconnect vcid must not exceed 1000000", P_U,
              _capq("P1028", 1, U, [1, 2, 500000, 999999, 1000000, 1000000, 1000001, 4294967295, 1000000, 500000, 1000000, 1000001, 1, 1000001, 2147983647], 1000000)),
        _rule("ATM-ACRsubinterface ATM-ACR pvc bridge dot-one-q encap must be at least 100", P_A,
              _floorq("P1028", 2, A, [1, 2, 99, 100, 100, 101, 4094, 100, 100, 99, 100, 4094, 1, 101, 2097], 100)),
        _rule("ATM-ACRsubinterface ATM-ACR pvc dialer pool-member must be a multiple of 5", P_B,
              _multq("P1028", 3, B, [5, 10, 15, 20, 25, 1, 2, 3, 30, 35, 4, 40, 6, 45, 50], 5)),
        _rule("ATM-ACRsubinterface ATM-ACR pvc encapsulation-pvc aal-five autoppp Virtual-Template must be exactly 500", P_C,
              _exactq("P1028", 4, C, [500, 0, 500, 500, 499, 500, 501, 4095, 500, 250, 500, 4095, 500, 500, 1], 500)),
    ])
    return PROFS


def _rs_profiles_holdout279():
    PROFS = []
    def prof(pid, title, rules):
        PROFS.append({"pid": pid, "title": title, "rules": rules})
    prof("P1029", "ATM-ACRsubinterface holdout standard", [
        _rule("ATM-ACRsubinterface ATM-ACR pvc encapsulation-pvc aal-five ciscoppp Virtual-Template must not exceed 2000", P_D,
              _capq("P1029", 1, D, [0, 1, 1000, 1999, 2000, 2000, 2001, 4095, 2000, 1000, 2000, 2001, 0, 2001, 3047], 2000)),
        _rule("ATM-ACRsubinterface ATM-ACR pvc oam-pvc loopback-frequency must not exceed 300", P_F,
              _capq("P1029", 2, F, [0, 1, 150, 299, 300, 300, 301, 600, 300, 150, 300, 301, 0, 301, 450], 300)),
        _rule("ATM-ACRsubinterface ATM-ACR pvc oam retry retry-count-DOWN must not exceed 300", P_H,
              _capq("P1029", 3, H, [1, 2, 150, 299, 300, 300, 301, 600, 300, 150, 300, 301, 1, 301, 450], 300)),
        _rule("ATM-ACRsubinterface ATM-ACR pvc xconnect backup peer priority must not exceed 8", P_S,
              _capq("P1029", 4, S, [1, 2, 4, 7, 8, 8, 9, 10, 8, 4, 8, 9, 1, 9, 9], 8)),
    ])
    prof("P1030", "ATM-ACRsubinterface holdout second standard", [
        _rule("ATM-ACRsubinterface ATM-ACR pvc oam retry retry-poll-freq must not exceed 500", P_J,
              _capq("P1030", 1, J, [1, 2, 250, 499, 500, 500, 501, 1000, 500, 250, 500, 501, 1, 501, 750], 500)),
        _rule("ATM-ACRsubinterface ATM-ACR pvc vbr-nrt PCR must be exactly 5000", P_O,
              _exactq("P1030", 2, O, [5000, 48, 5000, 5000, 4999, 5000, 5001, 25000, 5000, 2524, 5000, 25000, 5000, 5000, 49], 5000)),
        _rule("ATM-ACRsubinterface ATM-ACR pvc vbr-rt PCR must be at least 1000", P_Q,
              _floorq("P1030", 3, Q, [48, 49, 999, 1000, 1000, 1001, 25000, 1000, 1000, 999, 1000, 25000, 48, 1001, 13000], 1000)),
        _rule("ATM-ACRsubinterface ATM-ACR pvc pvc-encapsulation aal-five ciscoppp Virtual-Template must not exceed 2000", P_L,
              _capq("P1030", 4, L, [0, 1, 1000, 1999, 2000, 2000, 2001, 4095, 2000, 1000, 2000, 2001, 0, 2001, 3047], 2000)),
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
    if not batch_guard("rs_atmacrsub", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = _rs_records(_rs_profiles279(), "V279-RS", "rs279",
                          "template_instance_v279", facts, revs)
    records, n_dedup = dedupe(records, all_prompts(
        exclude=PARTS / "rs_atmacrsub.jsonl"))
    assert_train_clean(records, "rs_atmacrsub")
    assign_splits(records, quota=24)
    write_part("rs_atmacrsub", records)
    return report("rs_atmacrsub", {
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
    out = _rs_records(_rs_profiles_holdout279(), "V279-HRS", "hrs279",
                      "template_instance_v279_holdout", facts, revs)
    for r in out:
        r["split"] = "held_out_v279"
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
PART_NAMES = ("rs_atmacrsub",)


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v279 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v279]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v279 parts")
    train_add = sorted((r for r in all_v279 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v279 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v279_additions.jsonl", train_add),
                        ("dev_v279_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/home/hatch/workspace/goals/small-ai-model-for-networking/hidden_files/v279cov/{out_name}")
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
    # v235 added no files (probe-stopped tranche); v236-v278 follow
    for n in range(93, 235):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    for n in range(236, 279):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before279.json")
    after = coverage(base_files + [CORPUS / "train_v279_additions.jsonl",
                                   CORPUS / "dev_v279_additions.jsonl"],
                     "after279.json")
    addendum = {
        "corpus":  "v279 additions (tranche 276, DEPTH, RS, "
                   "ATM-ACRsubinterface profiles P1023-P1028 only; "
                   "train/dev only; benchmark v1, corpora v1-v278 "
                   "and holdouts v3-v278 frozen, untouched; no new "
                   "combined file — the v3 combined train remains "
                   "the checkpoint)",
        "generator": "gen_corpus_v279.py",
        "plan": "yang-learn/CORPUS_V279_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V279_LOG.md",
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
        "held_out_v279": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v279.jsonl",
            "overlap":  "zero prompts shared with any v1-v279 "
                        "train/dev file, holdout-v3..v278 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v279_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68250,
            "before_v279_raw": before["covered_strict_count"],
            "before_v279_normalized":
                before["covered_strict_normalized"],
            "with_v279_additions_raw": after["covered_strict_count"],
            "with_v279_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note":  "not computed in this build (same as v4-v278): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "RS verdicts via in-generator declarative "
                      "predicates over pyang facts (v3-v5, v23, "
                      "v25, v27, v29, v31, v33, v44, v46, v62, v64, "
                      "v66, v68, v70, v73, v75, v77, v79, v81, v83, v85, v87, v89, v91, v94, v96, v99, v101, v103, v105, v107, v109, v111, v113, v115, v117, v119, v121, v123, v125, v127, v129, v131, v133, v135, v137, v139, v141, v143, v145, v147, v149, v151, v153, v155, v157, v159, v161, v163, v165, v167, v169, v171, v173, v175, v177, v179-v277, v279 method); every batch independently "
                      "verified by fresh checker code "
                      "(verify_v279_rs.py, verify_v279_holdout.py) "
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
            "ATM-ACRsubinterface classes of the v272 probe were "
            "excluded at plan time and all 21 range classes are in scope for RS in v279 (the 24 GO classes were built for IV/SR/TE in v278; the 3 enumeration classes keep that depth and are not RS targets here). Extending the library requires "
            "re-validating all prior verdicts and was NOT done.",
            "VRF_DEF_MUST: static routes under ip/route/vrf "
            "require a full /native/vrf definition subtree to "
            "satisfy a cross-tree must; VRF route variants remain "
            "out of IV/SR/TE scope.",
            "PCS_PARENT_MUST: Port-channel-subinterface ground "
            "stays blocked under the chain-only method (v235).",
            "NO_RENDERER: no deterministic CLI renderer exists "
            "for the new families, so PV was skipped for them."]}
    (CORPUS / "manifest_v279_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v279": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "rs_atmacrsub": gen_rs}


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
