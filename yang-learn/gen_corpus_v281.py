#!/usr/bin/env python3
"""Corpus v281 generator — DEPTH tranche 278 (RS, Port-channel-subinterface profiles).

Plan: yang-learn/CORPUS_V281_PLAN.md. Corpus v1–v280 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v281/*.jsonl,
corpus/holdout_v281.jsonl, corpus/train_v281_additions.jsonl,
corpus/dev_v281_additions.jsonl, corpus/manifest_v281_addendum.json.

RS method is v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44/v46/v48/v50/v54/v56/v58/v60/v62/v64/v66/v68/v70/v73/v75/v77/v79/v81/v83/v85/v87/v89/v91/v94/v96/v99/v101/v103/v105/v107/v109/v111/v113/v115/v117/v119/v121/v123/v125/v127/v129/v131/v133/v135/v137/v139/v141/v143/v145/v147/v149/v151/v153/v155/v157/v159/v161/v163/v165/v167/v169/v171/v173/v175/v177/v179-v279's, unchanged:
hand-authored deployment profiles (P1031–P1036 train, P1037/P1038
holdout) embedded in the prompt; each rule is a declarative
predicate over Port-channel-subinterface Port-channel leaves whose base facts come ONLY
from pyang (wide load, via gen_corpus_v4.wide_facts / the v280 classes() table). Source modules
are resolved through the transparent-to-full path index with a
src_modules_any fallback (the v45 _src_for pattern). Profile
verdicts are computed by the in-generator predicates and
re-evaluated independently by verify_v281_rs.py /
verify_v281_holdout.py (fresh code that parses the rule text and
tested value(s) back out of each prompt). Holdout-v281 (P1037/P1038)
is generated BEFORE the train part and its profile ids never
appear in train/dev (asserted). Every profile targets four
DISTINCT leaves (the v23 P32 collision lesson). Supply note
(plan §1): the v280 GO set carries 285 classes (238 range /
47 enumeration); this tranche RS-targets 24 selected range
classes only (the other 214 range classes and the 47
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
PARTS = CORPUS / "parts_v281"
HOLDOUT_FILE = CORPUS / "holdout_v281.jsonl"

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v281_" not in p.name and p.name != "holdout_v281.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v281":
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
    """Holdout profiles P1037/P1038 never appear in train/dev."""
    for r in records:
        blob = r["prompt"] + r["completion"]
        for pid in ("P1037", "P1038"):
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


# ------------------------------------------------- v280 paths
# The 24 RS-targeted range leaves (plan §1) — 24 selected of the
# range classes of the v280 classes() table, transparent paths
# verbatim from that table (re-derived 2026-12-14: exactly 285
# classes, 238 range / 47 enumeration, matching the v280
# derivation; the other 214 range and 47 enumeration classes are
# not RS targets in this tranche).
BASE = "/native/interface/Port-channel-subinterface/Port-channel"
P_A = BASE + "/backup/interface/CEM-ACR"
P_B = BASE + "/carrier-delay/msec"
P_C = BASE + "/carrier-delay/seconds"
P_D = BASE + "/carrier-delay/down/msec"
P_E = BASE + "/carrier-delay/up/seconds"
P_F = BASE + "/energywise/level/recurrence/importance/range"
P_G = BASE + "/ip/igmp/last-member-query-interval"
P_H = BASE + "/ip/igmp/limit-container/limit"
P_I = BASE + "/ip/igmp/proxy-report-interval"
P_J = BASE + "/ip/igmp/querier-timeout"
P_K = BASE + "/ip/igmp/query-interval"
P_L = BASE + "/ip/igmp/query-max-response-time"
P_M = BASE + "/ip/router-ospf/ospf/cost"
P_N = BASE + "/ip/router-ospf/ospf/dead-interval"
P_O = BASE + "/ip/router-ospf/ospf/hello-interval"
P_P = BASE + "/ip/router-ospf/ospf/message-digest-key/id"
P_Q = BASE + "/ip/router-ospf/ospf/packet-size"
P_R = BASE + "/ip/router-ospf/ospf/priority"
P_S = BASE + "/isis/priority/priority-list/value"
P_T = BASE + "/isis/isis-lan/hello-multiplier-lan/hello-multiplier/value"
P_U = BASE + "/mpls/ldp/igp/sync/delay"
P_V = BASE + "/plim/qos/input/weight"
P_W = BASE + "/switchport-config/switchport/port-security-config/port-security/aging/time"
P_X = BASE + "/switchport-config/switchport/trunk/native/vlan/vlan-id"

A = "The Port-channel-subinterface Port-channel backup interface CEM-ACR"
B = "The Port-channel-subinterface Port-channel carrier-delay msec"
C = "The Port-channel-subinterface Port-channel carrier-delay seconds"
D = "The Port-channel-subinterface Port-channel carrier-delay down msec"
E = "The Port-channel-subinterface Port-channel carrier-delay up seconds"
F = "The Port-channel-subinterface Port-channel energywise level recurrence importance range"
G = "The Port-channel-subinterface Port-channel ip igmp last-member-query-interval"
H = "The Port-channel-subinterface Port-channel ip igmp limit-container limit"
I = "The Port-channel-subinterface Port-channel ip igmp proxy-report-interval"
J = "The Port-channel-subinterface Port-channel ip igmp querier-timeout"
K = "The Port-channel-subinterface Port-channel ip igmp query-interval"
L = "The Port-channel-subinterface Port-channel ip igmp query-max-response-time"
M = "The Port-channel-subinterface Port-channel ip router-ospf ospf cost"
N = "The Port-channel-subinterface Port-channel ip router-ospf ospf dead-interval"
O = "The Port-channel-subinterface Port-channel ip router-ospf ospf hello-interval"
P = "The Port-channel-subinterface Port-channel ip router-ospf ospf message-digest-key id"
Q = "The Port-channel-subinterface Port-channel ip router-ospf ospf packet-size"
R = "The Port-channel-subinterface Port-channel ip router-ospf ospf priority"
S = "The Port-channel-subinterface Port-channel isis priority priority-list value"
T = "The Port-channel-subinterface Port-channel isis isis-lan hello-multiplier-lan hello-multiplier value"
U = "The Port-channel-subinterface Port-channel mpls ldp igp sync delay"
V = "The Port-channel-subinterface Port-channel plim qos input weight"
W = "The Port-channel-subinterface Port-channel switchport-config switchport port-security-config port-security aging time"
X = "The Port-channel-subinterface Port-channel switchport-config switchport trunk native vlan vlan-id"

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


def _rs_profiles281():
    PROFS = []
    def prof(pid, title, rules):
        PROFS.append({"pid": pid, "title": title, "rules": rules})
    prof("P1031", "Port-channel-subinterface backup standard", [
        _rule("Port-channel-subinterface Port-channel backup interface CEM-ACR must not exceed 200", P_A,
              _capq("P1031", 1, A, [0, 1, 100, 199, 200, 200, 201, 255, 200, 100, 200, 201, 0, 201, 227], 200)),
        _rule("Port-channel-subinterface Port-channel carrier-delay msec must be at least 100", P_B,
              _floorq("P1031", 2, B, [0, 1, 99, 100, 100, 101, 1000, 100, 100, 99, 100, 1000, 0, 101, 550], 100)),
        _rule("Port-channel-subinterface Port-channel carrier-delay seconds must be a multiple of 5", P_C,
              _multq("P1031", 3, C, [0, 5, 10, 15, 20, 1, 2, 3, 25, 30, 4, 35, 6, 40, 45], 5)),
        _rule("Port-channel-subinterface Port-channel carrier-delay down msec must be exactly 500", P_D,
              _exactq("P1031", 4, D, [500, 0, 500, 500, 499, 500, 501, 1000, 500, 250, 500, 1000, 500, 500, 1], 500)),
    ])
    prof("P1032", "Port-channel-subinterface carrier standard", [
        _rule("Port-channel-subinterface Port-channel carrier-delay up seconds must not exceed 30", P_E,
              _capq("P1032", 1, E, [0, 1, 15, 29, 30, 30, 31, 60, 30, 15, 30, 31, 0, 31, 45], 30)),
        _rule("Port-channel-subinterface Port-channel energywise level recurrence importance range must be at least 10", P_F,
              _floorq("P1032", 2, F, [1, 2, 9, 10, 10, 11, 100, 10, 10, 9, 10, 100, 1, 11, 55], 10)),
        _rule("Port-channel-subinterface Port-channel ip igmp last-member-query-interval must be a multiple of 100", P_G,
              _multq("P1032", 3, G, [100, 200, 300, 400, 500, 101, 102, 103, 600, 700, 104, 800, 105, 900, 1000], 100)),
        _rule("Port-channel-subinterface Port-channel ip igmp limit-container limit must be exactly 1000", P_H,
              _exactq("P1032", 4, H, [1000, 1, 1000, 1000, 999, 1000, 1001, 64000, 1000, 500, 1000, 64000, 1000, 1000, 2], 1000)),
    ])
    prof("P1033", "Port-channel-subinterface igmp standard", [
        _rule("Port-channel-subinterface Port-channel ip igmp proxy-report-interval must not exceed 10000", P_I,
              _capq("P1033", 1, I, [1, 2, 5000, 9999, 10000, 10000, 10001, 18000, 10000, 5000, 10000, 10001, 1, 10001, 14000], 10000)),
        _rule("Port-channel-subinterface Port-channel ip igmp querier-timeout must be at least 100", P_J,
              _floorq("P1033", 2, J, [60, 61, 99, 100, 100, 101, 300, 100, 100, 99, 100, 300, 60, 101, 200], 100)),
        _rule("Port-channel-subinterface Port-channel ip igmp query-interval must be a multiple of 10", P_K,
              _multq("P1033", 3, K, [10, 20, 30, 40, 50, 1, 2, 3, 60, 70, 4, 80, 5, 90, 100], 10)),
        _rule("Port-channel-subinterface Port-channel ip igmp query-max-response-time must be exactly 10", P_L,
              _exactq("P1033", 4, L, [10, 1, 10, 10, 9, 10, 11, 25, 10, 5, 10, 25, 10, 10, 2], 10)),
    ])
    prof("P1034", "Port-channel-subinterface ospf standard", [
        _rule("Port-channel-subinterface Port-channel ip router-ospf ospf cost must not exceed 10000", P_M,
              _capq("P1034", 1, M, [1, 2, 5000, 9999, 10000, 10000, 10001, 65535, 10000, 5000, 10000, 10001, 1, 10001, 37767], 10000)),
        _rule("Port-channel-subinterface Port-channel ip router-ospf ospf dead-interval must be at least 1000", P_N,
              _floorq("P1034", 2, N, [1, 2, 999, 1000, 1000, 1001, 65535, 1000, 1000, 999, 1000, 65535, 1, 1001, 33267], 1000)),
        _rule("Port-channel-subinterface Port-channel ip router-ospf ospf hello-interval must be a multiple of 10", P_O,
              _multq("P1034", 3, O, [10, 20, 30, 40, 50, 1, 2, 3, 60, 70, 4, 80, 5, 90, 100], 10)),
        _rule("Port-channel-subinterface Port-channel ip router-ospf ospf message-digest-key id must be exactly 100", P_P,
              _exactq("P1034", 4, P, [100, 1, 100, 100, 99, 100, 101, 255, 100, 50, 100, 255, 100, 100, 2], 100)),
    ])
    prof("P1035", "Port-channel-subinterface isis standard", [
        _rule("Port-channel-subinterface Port-channel ip router-ospf ospf packet-size must not exceed 5000", P_Q,
              _capq("P1035", 1, Q, [576, 577, 2808, 4999, 5000, 5000, 5001, 10000, 5000, 2808, 5000, 5001, 576, 5001, 7500], 5000)),
        _rule("Port-channel-subinterface Port-channel ip router-ospf ospf priority must be at least 100", P_R,
              _floorq("P1035", 2, R, [0, 1, 99, 100, 100, 101, 255, 100, 100, 99, 100, 255, 0, 101, 177], 100)),
        _rule("Port-channel-subinterface Port-channel isis priority priority-list value must be a multiple of 5", P_S,
              _multq("P1035", 3, S, [0, 5, 10, 15, 20, 1, 2, 3, 25, 30, 4, 35, 6, 40, 45], 5)),
        _rule("Port-channel-subinterface Port-channel isis isis-lan hello-multiplier-lan hello-multiplier value must be exactly 100", P_T,
              _exactq("P1035", 4, T, [100, 3, 100, 100, 99, 100, 101, 1000, 100, 51, 100, 1000, 100, 100, 4], 100)),
    ])
    prof("P1036", "Port-channel-subinterface tail standard", [
        _rule("Port-channel-subinterface Port-channel mpls ldp igp sync delay must not exceed 30", P_U,
              _capq("P1036", 1, U, [5, 6, 17, 29, 30, 30, 31, 60, 30, 17, 30, 31, 5, 31, 45], 30)),
        _rule("Port-channel-subinterface Port-channel plim qos input weight must be at least 1000", P_V,
              _floorq("P1036", 2, V, [40, 41, 999, 1000, 1000, 1001, 10000, 1000, 1000, 999, 1000, 10000, 40, 1001, 5500], 1000)),
        _rule("Port-channel-subinterface Port-channel switchport-config switchport port-security-config port-security aging time must be a multiple of 10", P_W,
              _multq("P1036", 3, W, [10, 20, 30, 40, 50, 1, 2, 3, 60, 70, 4, 80, 5, 90, 100], 10)),
        _rule("Port-channel-subinterface Port-channel switchport-config switchport trunk native vlan vlan-id must be exactly 100", P_X,
              _exactq("P1036", 4, X, [100, 1, 100, 100, 99, 100, 101, 4094, 100, 50, 100, 4094, 100, 100, 2], 100)),
    ])
    return PROFS


def _rs_profiles_holdout281():
    PROFS = []
    def prof(pid, title, rules):
        PROFS.append({"pid": pid, "title": title, "rules": rules})
    prof("P1037", "Port-channel-subinterface holdout standard", [
        _rule("Port-channel-subinterface Port-channel carrier-delay down msec must not exceed 800", P_D,
              _capq("P1037", 1, D, [0, 1, 400, 799, 800, 800, 801, 1000, 800, 400, 800, 801, 0, 801, 900], 800)),
        _rule("Port-channel-subinterface Port-channel energywise level recurrence importance range must not exceed 50", P_F,
              _capq("P1037", 2, F, [1, 2, 25, 49, 50, 50, 51, 100, 50, 25, 50, 51, 1, 51, 75], 50)),
        _rule("Port-channel-subinterface Port-channel ip igmp limit-container limit must not exceed 10000", P_H,
              _capq("P1037", 3, H, [1, 2, 5000, 9999, 10000, 10000, 10001, 64000, 10000, 5000, 10000, 10001, 1, 10001, 37000], 10000)),
        _rule("Port-channel-subinterface Port-channel isis priority priority-list value must not exceed 100", P_S,
              _capq("P1037", 4, S, [0, 1, 50, 99, 100, 100, 101, 127, 100, 50, 100, 101, 0, 101, 113], 100)),
    ])
    prof("P1038", "Port-channel-subinterface holdout second standard", [
        _rule("Port-channel-subinterface Port-channel ip igmp querier-timeout must not exceed 200", P_J,
              _capq("P1038", 1, J, [60, 61, 130, 199, 200, 200, 201, 300, 200, 130, 200, 201, 60, 201, 250], 200)),
        _rule("Port-channel-subinterface Port-channel ip router-ospf ospf hello-interval must be exactly 5000", P_O,
              _exactq("P1038", 2, O, [5000, 1, 5000, 5000, 4999, 5000, 5001, 65535, 5000, 2500, 5000, 65535, 5000, 5000, 2], 5000)),
        _rule("Port-channel-subinterface Port-channel ip router-ospf ospf packet-size must be at least 1000", P_Q,
              _floorq("P1038", 3, Q, [576, 577, 999, 1000, 1000, 1001, 10000, 1000, 1000, 999, 1000, 10000, 576, 1001, 5500], 1000)),
        _rule("Port-channel-subinterface Port-channel ip igmp query-max-response-time must not exceed 20", P_L,
              _capq("P1038", 4, L, [1, 2, 10, 19, 20, 20, 21, 25, 20, 10, 20, 21, 1, 21, 22], 20)),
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
    if not batch_guard("rs_pcsub", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = _rs_records(_rs_profiles281(), "V281-RS", "rs281",
                          "template_instance_v281", facts, revs)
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
    out = _rs_records(_rs_profiles_holdout281(), "V281-HRS", "hrs281",
                      "template_instance_v281_holdout", facts, revs)
    for r in out:
        r["split"] = "held_out_v281"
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
    all_v281 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v281]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v281 parts")
    train_add = sorted((r for r in all_v281 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v281 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v281_additions.jsonl", train_add),
                        ("dev_v281_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/home/hatch/workspace/goals/small-ai-model-for-networking/hidden_files/v281cov/{out_name}")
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
    # v235 added no files (probe-stopped tranche); v236-v280 follow
    for n in range(93, 235):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    for n in range(236, 281):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before281.json")
    after = coverage(base_files + [CORPUS / "train_v281_additions.jsonl",
                                   CORPUS / "dev_v281_additions.jsonl"],
                     "after281.json")
    addendum = {
        "corpus":  "v281 additions (tranche 278, DEPTH, RS, "
                   "Port-channel-subinterface profiles P1031-P1036 only; "
                   "train/dev only; benchmark v1, corpora v1-v280 "
                   "and holdouts v3-v280 frozen, untouched; no new "
                   "combined file — the v3 combined train remains "
                   "the checkpoint)",
        "generator": "gen_corpus_v281.py",
        "plan": "yang-learn/CORPUS_V281_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V281_LOG.md",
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
        "held_out_v281": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v281.jsonl",
            "overlap":  "zero prompts shared with any v1-v281 "
                        "train/dev file, holdout-v3..v280 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v281_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68250,
            "before_v281_raw": before["covered_strict_count"],
            "before_v281_normalized":
                before["covered_strict_normalized"],
            "with_v281_additions_raw": after["covered_strict_count"],
            "with_v281_additions_normalized":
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
                      "v66, v68, v70, v73, v75, v77, v79, v81, v83, v85, v87, v89, v91, v94, v96, v99, v101, v103, v105, v107, v109, v111, v113, v115, v117, v119, v121, v123, v125, v127, v129, v131, v133, v135, v137, v139, v141, v143, v145, v147, v149, v151, v153, v155, v157, v159, v161, v163, v165, v167, v169, v171, v173, v175, v177, v179-v279, v281 method); every batch independently "
                      "verified by fresh checker code "
                      "(verify_v281_rs.py, verify_v281_holdout.py) "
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
            "excluded at plan time and 24 selected range classes are in scope for RS in v281 (the 285 GO classes were built for IV/SR/TE in v280; the other 214 range classes and the 47 enumeration classes keep that depth and are not RS targets here). Extending the library requires "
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
    (CORPUS / "manifest_v281_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v281": len(holdout),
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
