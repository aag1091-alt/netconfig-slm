#!/usr/bin/env python3
"""Corpus v282 generator — DEPTH tranche 279 (RS, Port-channel-subinterface profiles).

Plan: yang-learn/CORPUS_V282_PLAN.md. Corpus v1–v281 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v282/*.jsonl,
corpus/holdout_v282.jsonl, corpus/train_v282_additions.jsonl,
corpus/dev_v282_additions.jsonl, corpus/manifest_v282_addendum.json.

RS method is v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44/v46/v48/v50/v54/v56/v58/v60/v62/v64/v66/v68/v70/v73/v75/v77/v79/v81/v83/v85/v87/v89/v91/v94/v96/v99/v101/v103/v105/v107/v109/v111/v113/v115/v117/v119/v121/v123/v125/v127/v129/v131/v133/v135/v137/v139/v141/v143/v145/v147/v149/v151/v153/v155/v157/v159/v161/v163/v165/v167/v169/v171/v173/v175/v177/v179-v279's, unchanged:
hand-authored deployment profiles (P1039–P1044 train, P1045/P1046
holdout) embedded in the prompt; each rule is a declarative
predicate over Port-channel-subinterface Port-channel leaves whose base facts come ONLY
from pyang (wide load, via gen_corpus_v4.wide_facts / the v280 classes() table). Source modules
are resolved through the transparent-to-full path index with a
src_modules_any fallback (the v45 _src_for pattern). Profile
verdicts are computed by the in-generator predicates and
re-evaluated independently by verify_v282_rs.py /
verify_v282_holdout.py (fresh code that parses the rule text and
tested value(s) back out of each prompt). Holdout-v282 (P1045/P1046)
is generated BEFORE the train part and its profile ids never
appear in train/dev (asserted). Every profile targets four
DISTINCT leaves (the v23 P32 collision lesson). Supply note
(plan §1): the v280 GO set carries 285 classes (238 range /
47 enumeration); this tranche RS-targets 24 selected range
classes only (the other 190 range classes and the 47
enumeration classes keep their v280 IV/SR/TE depth); the 24
rule slots cover the 24 distinct leaves, every leaf in exactly
1 train profile, so no leaf is reused within or across train
profiles; the holdout profiles re-predicate single-use train
leaves with different predicates and thresholds; disclosed
in the plan.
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
PARTS = CORPUS / "parts_v282"
HOLDOUT_FILE = CORPUS / "holdout_v282.jsonl"

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v282_" not in p.name and p.name != "holdout_v282.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v282":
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
    """Holdout profiles P1045/P1046 never appear in train/dev."""
    for r in records:
        blob = r["prompt"] + r["completion"]
        for pid in ("P1045", "P1046"):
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


# ------------------------------------------------- v280 paths (second RS pass)
# The 24 RS-targeted range leaves (plan §1) — 24 further selected of the
# range classes of the v280 classes() table, transparent paths
# verbatim from that table (re-derived 2026-12-14: exactly 285
# classes, 238 range / 47 enumeration, matching the v280
# derivation; the other 190 range and 47 enumeration classes are
# not RS targets in this tranche).
BASE = "/native/interface/Port-channel-subinterface/Port-channel"
P_A = BASE + "/backup/interface/Loopback"
P_B = BASE + "/backup/interface/MFR"
P_C = BASE + "/carrier-delay/down/seconds"
P_D = BASE + "/carrier-delay/up/msec"
P_E = BASE + "/ip/igmp/helper-address/udl/CEM-ACR"
P_F = BASE + "/ip/igmp/helper-address/udl/Loopback"
P_G = BASE + "/ip/igmp/helper-address/udl/MFR"
P_H = BASE + "/ip/igmp/mroute-proxy/CEM-ACR"
P_I = BASE + "/ip/igmp/mroute-proxy/Loopback"
P_J = BASE + "/ip/igmp/mroute-proxy/MFR"
P_K = BASE + "/ip/igmp/tcn/query/interval"
P_L = BASE + "/ip/router-ospf/ospf/delay/normalize/interval"
P_M = BASE + "/ip/router-ospf/ospf/delay/normalize/offset"
P_N = BASE + "/ip/router-ospf/ospf/multi-area/multi-area-id-cost/cost"
P_O = BASE + "/ip/router-ospf/ospf/multi-area/multi-area-id-delay/delay/normalize/interval"
P_P = BASE + "/ip/router-ospf/ospf/multi-area/multi-area-id-delay/delay/normalize/offset"
P_Q = BASE + "/ip/router-ospf/ospf/resync-timeout"
P_R = BASE + "/ip/router-ospf/ospf/retransmit-interval"
P_S = BASE + "/ip/router-ospf/ospf/transmit-delay"
P_T = BASE + "/ip/router-ospf/ospf/ttl-security/hops"
P_U = BASE + "/isis/delay/normalize/interval"
P_V = BASE + "/isis/delay/normalize/offset"
P_W = BASE + "/isis/fast-reroute/ti-lfa/protection/fast-reroute-tilfa-list/maximum-metric"
P_X = BASE + "/isis/fast-reroute/ti-lfa/protection/fast-reroute-tilfa-list/ti-lfa-maximum-metric"

A = "The Port-channel-subinterface Port-channel backup interface Loopback"
B = "The Port-channel-subinterface Port-channel backup interface MFR"
C = "The Port-channel-subinterface Port-channel carrier-delay down seconds"
D = "The Port-channel-subinterface Port-channel carrier-delay up msec"
E = "The Port-channel-subinterface Port-channel ip igmp helper-address udl CEM-ACR"
F = "The Port-channel-subinterface Port-channel ip igmp helper-address udl Loopback"
G = "The Port-channel-subinterface Port-channel ip igmp helper-address udl MFR"
H = "The Port-channel-subinterface Port-channel ip igmp mroute-proxy CEM-ACR"
I = "The Port-channel-subinterface Port-channel ip igmp mroute-proxy Loopback"
J = "The Port-channel-subinterface Port-channel ip igmp mroute-proxy MFR"
K = "The Port-channel-subinterface Port-channel ip igmp tcn query interval"
L = "The Port-channel-subinterface Port-channel ip router-ospf ospf delay normalize interval"
M = "The Port-channel-subinterface Port-channel ip router-ospf ospf delay normalize offset"
N = "The Port-channel-subinterface Port-channel ip router-ospf ospf multi-area multi-area-id-cost cost"
O = "The Port-channel-subinterface Port-channel ip router-ospf ospf multi-area multi-area-id-delay delay normalize interval"
P = "The Port-channel-subinterface Port-channel ip router-ospf ospf multi-area multi-area-id-delay delay normalize offset"
Q = "The Port-channel-subinterface Port-channel ip router-ospf ospf resync-timeout"
R = "The Port-channel-subinterface Port-channel ip router-ospf ospf retransmit-interval"
S = "The Port-channel-subinterface Port-channel ip router-ospf ospf transmit-delay"
T = "The Port-channel-subinterface Port-channel ip router-ospf ospf ttl-security hops"
U = "The Port-channel-subinterface Port-channel isis delay normalize interval"
V = "The Port-channel-subinterface Port-channel isis delay normalize offset"
W = "The Port-channel-subinterface Port-channel isis fast-reroute ti-lfa protection fast-reroute-tilfa-list maximum-metric"
X = "The Port-channel-subinterface Port-channel isis fast-reroute ti-lfa protection fast-reroute-tilfa-list ti-lfa-maximum-metric"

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


def _rs_profiles282():
    PROFS = []
    def prof(pid, title, rules):
        PROFS.append({"pid": pid, "title": title, "rules": rules})
    prof("P1039", "Port-channel-subinterface backup standard", [
        _rule("Port-channel-subinterface Port-channel backup interface Loopback must not exceed 1000000", P_A,
              _capq("P1039", 1, A, [0, 1, 500000, 999999, 1000000, 1000000, 1000001, 2147483647, 1000000, 500000, 1000000, 1000001, 0, 1000001, 1074241823], 1000000)),
        _rule("Port-channel-subinterface Port-channel backup interface MFR must be at least 1000", P_B,
              _floorq("P1039", 2, B, [0, 1, 999, 1000, 1000, 1001, 2147483647, 1000, 1000, 999, 1000, 2147483647, 0, 1001, 1073742323], 1000)),
        _rule("Port-channel-subinterface Port-channel carrier-delay down seconds must be a multiple of 5", P_C,
              _multq("P1039", 3, C, [0, 5, 10, 15, 20, 1, 2, 3, 25, 30, 4, 35, 6, 40, 45], 5)),
        _rule("Port-channel-subinterface Port-channel carrier-delay up msec must be exactly 500", P_D,
              _exactq("P1039", 4, D, [500, 0, 500, 500, 499, 500, 501, 1000, 500, 250, 500, 1000, 500, 500, 1], 500)),
    ])
    prof("P1040", "Port-channel-subinterface igmp helper standard", [
        _rule("Port-channel-subinterface Port-channel ip igmp helper-address udl CEM-ACR must not exceed 200", P_E,
              _capq("P1040", 1, E, [0, 1, 100, 199, 200, 200, 201, 255, 200, 100, 200, 201, 0, 201, 227], 200)),
        _rule("Port-channel-subinterface Port-channel ip igmp helper-address udl Loopback must be at least 10000", P_F,
              _floorq("P1040", 2, F, [0, 1, 9999, 10000, 10000, 10001, 2147483647, 10000, 10000, 9999, 10000, 2147483647, 0, 10001, 1073746823], 10000)),
        _rule("Port-channel-subinterface Port-channel ip igmp mroute-proxy CEM-ACR must be a multiple of 5", P_H,
              _multq("P1040", 3, H, [0, 5, 10, 15, 20, 1, 2, 3, 25, 30, 4, 35, 6, 40, 45], 5)),
        _rule("Port-channel-subinterface Port-channel ip igmp helper-address udl MFR must be exactly 1000000", P_G,
              _exactq("P1040", 4, G, [1000000, 0, 1000000, 1000000, 999999, 1000000, 1000001, 2147483647, 1000000, 500000, 1000000, 2147483647, 1000000, 1000000, 1], 1000000)),
    ])
    prof("P1041", "Port-channel-subinterface igmp ospf standard", [
        _rule("Port-channel-subinterface Port-channel ip igmp mroute-proxy Loopback must not exceed 1000000", P_I,
              _capq("P1041", 1, I, [0, 1, 500000, 999999, 1000000, 1000000, 1000001, 2147483647, 1000000, 500000, 1000000, 1000001, 0, 1000001, 1074241823], 1000000)),
        _rule("Port-channel-subinterface Port-channel ip igmp mroute-proxy MFR must be at least 1000", P_J,
              _floorq("P1041", 2, J, [0, 1, 999, 1000, 1000, 1001, 2147483647, 1000, 1000, 999, 1000, 2147483647, 0, 1001, 1073742323], 1000)),
        _rule("Port-channel-subinterface Port-channel ip igmp tcn query interval must be a multiple of 5", P_K,
              _multq("P1041", 3, K, [5, 10, 15, 20, 25, 1, 2, 3, 30, 35, 4, 40, 6, 45, 50], 5)),
        _rule("Port-channel-subinterface Port-channel ip router-ospf ospf delay normalize interval must be exactly 1000000", P_L,
              _exactq("P1041", 4, L, [1000000, 1, 1000000, 1000000, 999999, 1000000, 1000001, 16777215, 1000000, 500000, 1000000, 16777215, 1000000, 1000000, 2], 1000000)),
    ])
    prof("P1042", "Port-channel-subinterface ospf multi-area standard", [
        _rule("Port-channel-subinterface Port-channel ip router-ospf ospf delay normalize offset must not exceed 1000000", P_M,
              _capq("P1042", 1, M, [0, 1, 500000, 999999, 1000000, 1000000, 1000001, 16777215, 1000000, 500000, 1000000, 1000001, 0, 1000001, 8888607], 1000000)),
        _rule("Port-channel-subinterface Port-channel ip router-ospf ospf multi-area multi-area-id-delay delay normalize interval must be at least 1000", P_O,
              _floorq("P1042", 2, O, [1, 2, 999, 1000, 1000, 1001, 16777215, 1000, 1000, 999, 1000, 16777215, 1, 1001, 8389107], 1000)),
        _rule("Port-channel-subinterface Port-channel ip router-ospf ospf multi-area multi-area-id-cost cost must be a multiple of 10", P_N,
              _multq("P1042", 3, N, [10, 20, 30, 40, 50, 1, 2, 3, 60, 70, 4, 80, 5, 90, 100], 10)),
        _rule("Port-channel-subinterface Port-channel ip router-ospf ospf multi-area multi-area-id-delay delay normalize offset must be exactly 500000", P_P,
              _exactq("P1042", 4, P, [500000, 0, 500000, 500000, 499999, 500000, 500001, 16777215, 500000, 250000, 500000, 16777215, 500000, 500000, 1], 500000)),
    ])
    prof("P1043", "Port-channel-subinterface ospf timers standard", [
        _rule("Port-channel-subinterface Port-channel ip router-ospf ospf resync-timeout must not exceed 10000", P_Q,
              _capq("P1043", 1, Q, [1, 2, 5000, 9999, 10000, 10000, 10001, 65535, 10000, 5000, 10000, 10001, 1, 10001, 37767], 10000)),
        _rule("Port-channel-subinterface Port-channel ip router-ospf ospf retransmit-interval must be at least 100", P_R,
              _floorq("P1043", 2, R, [1, 2, 99, 100, 100, 101, 65535, 100, 100, 99, 100, 65535, 1, 101, 32817], 100)),
        _rule("Port-channel-subinterface Port-channel ip router-ospf ospf transmit-delay must be a multiple of 10", P_S,
              _multq("P1043", 3, S, [10, 20, 30, 40, 50, 1, 2, 3, 60, 70, 4, 80, 5, 90, 100], 10)),
        _rule("Port-channel-subinterface Port-channel ip router-ospf ospf ttl-security hops must be exactly 100", P_T,
              _exactq("P1043", 4, T, [100, 1, 100, 100, 99, 100, 101, 254, 100, 50, 100, 254, 100, 100, 2], 100)),
    ])
    prof("P1044", "Port-channel-subinterface isis standard", [
        _rule("Port-channel-subinterface Port-channel isis delay normalize interval must not exceed 1000000", P_U,
              _capq("P1044", 1, U, [1, 2, 500000, 999999, 1000000, 1000000, 1000001, 16777215, 1000000, 500000, 1000000, 1000001, 1, 1000001, 8888607], 1000000)),
        _rule("Port-channel-subinterface Port-channel isis delay normalize offset must be at least 1000", P_V,
              _floorq("P1044", 2, V, [1, 2, 999, 1000, 1000, 1001, 16777215, 1000, 1000, 999, 1000, 16777215, 1, 1001, 8389107], 1000)),
        _rule("Port-channel-subinterface Port-channel isis fast-reroute ti-lfa protection fast-reroute-tilfa-list maximum-metric must be a multiple of 1000", P_W,
              _multq("P1044", 3, W, [1000, 2000, 3000, 4000, 5000, 1, 2, 3, 6000, 7000, 4, 8000, 5, 9000, 10000], 1000)),
        _rule("Port-channel-subinterface Port-channel isis fast-reroute ti-lfa protection fast-reroute-tilfa-list ti-lfa-maximum-metric must be exactly 1000000", P_X,
              _exactq("P1044", 4, X, [1000000, 1, 1000000, 1000000, 999999, 1000000, 1000001, 4294967295, 1000000, 500000, 1000000, 4294967295, 1000000, 1000000, 2], 1000000)),
    ])
    return PROFS


def _rs_profiles_holdout282():
    PROFS = []
    def prof(pid, title, rules):
        PROFS.append({"pid": pid, "title": title, "rules": rules})
    prof("P1045", "Port-channel-subinterface holdout standard", [
        _rule("Port-channel-subinterface Port-channel backup interface Loopback must be at least 500000", P_A,
              _floorq("P1045", 1, A, [0, 1, 499999, 500000, 500000, 500001, 2147483647, 500000, 500000, 499999, 500000, 2147483647, 0, 500001, 1073991823], 500000)),
        _rule("Port-channel-subinterface Port-channel carrier-delay down seconds must not exceed 30", P_C,
              _capq("P1045", 2, C, [0, 1, 15, 29, 30, 30, 31, 60, 30, 15, 30, 31, 0, 31, 45], 30)),
        _rule("Port-channel-subinterface Port-channel ip igmp helper-address udl Loopback must not exceed 1000000", P_F,
              _capq("P1045", 3, F, [0, 1, 500000, 999999, 1000000, 1000000, 1000001, 2147483647, 1000000, 500000, 1000000, 1000001, 0, 1000001, 1074241823], 1000000)),
        _rule("Port-channel-subinterface Port-channel ip router-ospf ospf delay normalize interval must not exceed 5000000", P_L,
              _capq("P1045", 4, L, [1, 2, 2500000, 4999999, 5000000, 5000000, 5000001, 16777215, 5000000, 2500000, 5000000, 5000001, 1, 5000001, 10888607], 5000000)),
    ])
    prof("P1046", "Port-channel-subinterface holdout second standard", [
        _rule("Port-channel-subinterface Port-channel ip router-ospf ospf multi-area multi-area-id-cost cost must not exceed 10000", P_N,
              _capq("P1046", 1, N, [1, 2, 5000, 9999, 10000, 10000, 10001, 65535, 10000, 5000, 10000, 10001, 1, 10001, 37767], 10000)),
        _rule("Port-channel-subinterface Port-channel ip router-ospf ospf resync-timeout must be at least 1000", P_Q,
              _floorq("P1046", 2, Q, [1, 2, 999, 1000, 1000, 1001, 65535, 1000, 1000, 999, 1000, 65535, 1, 1001, 33267], 1000)),
        _rule("Port-channel-subinterface Port-channel ip router-ospf ospf ttl-security hops must not exceed 200", P_T,
              _capq("P1046", 3, T, [1, 2, 100, 199, 200, 200, 201, 254, 200, 100, 200, 201, 1, 201, 227], 200)),
        _rule("Port-channel-subinterface Port-channel isis fast-reroute ti-lfa protection fast-reroute-tilfa-list maximum-metric must not exceed 10000000", P_W,
              _capq("P1046", 4, W, [1, 2, 5000000, 9999999, 10000000, 10000000, 10000001, 4294967295, 10000000, 5000000, 10000000, 10000001, 1, 10000001, 2152483647], 10000000)),
    ])
    return PROFS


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
    if not batch_guard("rs_pcsub", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = _rs_records(_rs_profiles282(), "V282-RS", "rs282",
                          "template_instance_v282", facts, revs)
    records, n_dedup = dedupe(records, all_prompts(
        exclude=PARTS / "rs_pcsub.jsonl"))
    assert_train_clean(records, "rs_pcsub")
    assign_splits(records, quota=24)
    write_part("rs_pcsub", records)
    return report("rs_pcsub", {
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
    out = _rs_records(_rs_profiles_holdout282(), "V282-HRS", "hrs282",
                      "template_instance_v282_holdout", facts, revs)
    for r in out:
        r["split"] = "held_out_v282"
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
PART_NAMES = ("rs_pcsub",)


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v282 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v282]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v282 parts")
    train_add = sorted((r for r in all_v282 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v282 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v282_additions.jsonl", train_add),
                        ("dev_v282_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/home/hatch/workspace/goals/small-ai-model-for-networking/hidden_files/v282cov/{out_name}")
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
    # v235 added no files (probe-stopped tranche); v236-v281 follow
    for n in range(93, 235):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    for n in range(236, 282):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before282.json")
    after = coverage(base_files + [CORPUS / "train_v282_additions.jsonl",
                                   CORPUS / "dev_v282_additions.jsonl"],
                     "after282.json")
    addendum = {
        "corpus":  "v282 additions (tranche 278, DEPTH, RS, "
                   "Port-channel-subinterface profiles P1039-P1044 only; "
                   "train/dev only; benchmark v1, corpora v1-v281 "
                   "and holdouts v3-v281 frozen, untouched; no new "
                   "combined file — the v3 combined train remains "
                   "the checkpoint)",
        "generator": "gen_corpus_v282.py",
        "plan": "yang-learn/CORPUS_V282_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V282_LOG.md",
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
        "held_out_v282": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v282.jsonl",
            "overlap":  "zero prompts shared with any v1-v282 "
                        "train/dev file, holdout-v3..v280 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v282_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68250,
            "before_v282_raw": before["covered_strict_count"],
            "before_v282_normalized":
                before["covered_strict_normalized"],
            "with_v282_additions_raw": after["covered_strict_count"],
            "with_v282_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note":  "not computed in this build (same as v4-v280): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "RS verdicts via in-generator declarative "
                      "predicates over pyang facts (v3-v5, v23, "
                      "v25, v27, v29, v31, v33, v44, v46, v62, v64, "
                      "v66, v68, v70, v73, v75, v77, v79, v81, v83, v85, v87, v89, v91, v94, v96, v99, v101, v103, v105, v107, v109, v111, v113, v115, v117, v119, v121, v123, v125, v127, v129, v131, v133, v135, v137, v139, v141, v143, v145, v147, v149, v151, v153, v155, v157, v159, v161, v163, v165, v167, v169, v171, v173, v175, v177, v179-v282 method); every batch independently "
                      "verified by fresh checker code "
                      "(verify_v282_rs.py, verify_v282_holdout.py) "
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
            "(v97; repeated in v108/v118/v128/v138/v148/v158/v168), and the 55 NO-GO "
            "Port-channel-subinterface classes of the v280 companion probe were "
            "excluded at plan time and 24 further selected range classes are in scope for RS in v282 (second RS pass; v281 covered the first 24, the 285 GO classes were built for IV/SR/TE in v280; the other 190 range classes and the 47 enumeration classes keep that depth and are not RS targets here). Extending the library requires "
            "re-validating all prior verdicts and was NOT done.",
            "VRF_DEF_MUST: static routes under ip/route/vrf "
            "require a full /native/vrf definition subtree to "
            "satisfy a cross-tree must; VRF route variants remain "
            "out of IV/SR/TE scope.",
            "PCS_PARENT_MUST: resolved for "
            "Port-channel-subinterface by the v280 companion-state "
            "extension; remains in force for L2LISP-subinterface / "
            "MFR-subinterface (companion parents are reserved "
            "holdout lists).",
            "NO_RENDERER: no deterministic CLI renderer exists "
            "for the new families, so PV was skipped for them."]}
    (CORPUS / "manifest_v282_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v282": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "rs_pcsub": gen_rs}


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
