#!/usr/bin/env python3
"""Corpus v31 generator — DEPTH tranche 29 (RS, SNMP profiles).

Plan: yang-learn/CORPUS_V31_PLAN.md. Corpus v1–v30 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v31/*.jsonl,
corpus/holdout_v31.jsonl, corpus/train_v31_additions.jsonl,
corpus/dev_v31_additions.jsonl, corpus/manifest_v31_addendum.json.

RS method is v23/v25/v27/v29's, unchanged: hand-authored
deployment profiles (P63–P68 train, P69/P70 holdout) embedded in
the prompt; each rule is a declarative predicate over SNMP
leaves whose base facts come ONLY from pyang (wide load, via
gen_corpus_v4.wide_facts). Profile verdicts are computed by the
in-generator predicates and re-evaluated independently by
verify_v31_rs.py / verify_v31_holdout.py (fresh code that parses
the rule text and tested value(s) back out of each prompt).
Holdout-v31 (P69/P70) is generated BEFORE the train part and its
profile ids never appear in train/dev (asserted). Every profile
targets at least four DISTINCT leaves (the v23 P32 collision
lesson).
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
PARTS = CORPUS / "parts_v31"
HOLDOUT_FILE = CORPUS / "holdout_v31.jsonl"

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v31_" not in p.name and p.name != "holdout_v31.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v31":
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
    """Holdout profiles P69/P70 never appear in train/dev."""
    for r in records:
        blob = r["prompt"] + r["completion"]
        for pid in ("P69", "P70"):
            if f"profile {pid}" in blob:
                raise SystemExit(
                    f"{where}: record {r['id']} uses holdout "
                    f"profile {pid}")


# ------------------------------------------------------------ snmp paths
P_SNMP = "/native/snmp-server"
P_PACKETSIZE = P_SNMP + "/packetsize"
P_QUEUE = P_SNMP + "/queue-length"
P_DSCP = P_SNMP + "/ip/dscp"
P_PREC = P_SNMP + "/ip/precedence"
P_MGR_TO = P_SNMP + "/manager/session-timeout"
P_TRAP_TO = P_SNMP + "/trap/timeout"
P_CACHE_TO = P_SNMP + "/subagent/cache/timeout"
P_DATA_TO = P_SNMP + "/subagent/datastage/timeout"
P_FETCH = P_SNMP + "/subagent/fetch/count"
P_TRAPS = P_SNMP + "/enable/enable-choice/traps"
P_ATM_INTERVAL = P_TRAPS + "/atm/pvc/interval"
P_ATM_FAIL = P_TRAPS + "/atm/pvc/fail-interval"
P_SUBIF_COUNT = P_TRAPS + "/atm/subif/count"
P_SUBIF_INTERVAL = P_TRAPS + "/atm/subif/interval"
P_ERR_RATE = P_TRAPS + "/errdisable/notification-rate"
P_PS_RATE = P_TRAPS + "/port-security/trap-rate"
P_OSPF_MAX = P_TRAPS + "/ospf-config/rate-limit/max-traps"
P_OSPF_WIN = P_TRAPS + "/ospf-config/rate-limit/window-size"
P_OSPFV3_MAX = P_TRAPS + "/ospfv3-config/rate-limit/max-traps"
P_OSPFV3_WIN = P_TRAPS + "/ospfv3-config/rate-limit/window-size"
P_COMM_PERM = P_SNMP + "/community-config/permission"
P_VIEW_INCE = P_SNMP + "/view/inc-exl"
P_FT_PROTO = (P_SNMP +
              "/file-transfer/access-group-with-protocol/protocol")


# ------------------------------------------------------------ question builders
def _rule(text, paths, questions):
    if isinstance(paths, str):
        paths = [paths]
    return {"text": text, "paths": paths, "questions": questions}


def _capq(pid, ri, noun, vals, cap):
    return [(f"{noun} is set to {v} (scenario {i + 1}). Is that "
             f"allowed?", v <= cap,
             f"profile {pid} rule ({ri}) caps {noun[4:]} at {cap}; "
             f"{v} {'is within the cap' if v <= cap else 'exceeds it'}")
            for i, v in enumerate(vals)]


def _floorq(pid, ri, noun, vals, floor):
    return [(f"{noun} is set to {v} (scenario {i + 1}). Is that "
             f"allowed?", v >= floor,
             f"profile {pid} rule ({ri}) requires {noun[4:]} of at "
             f"least {floor}; {v} "
             f"{'meets it' if v >= floor else 'is below it'}")
            for i, v in enumerate(vals)]


def _multq(pid, ri, noun, vals, mult):
    return [(f"{noun} is set to {v} (scenario {i + 1}). Is that "
             f"allowed?", v % mult == 0,
             f"profile {pid} rule ({ri}) requires {noun[4:]} to be "
             f"a multiple of {mult}; {v} "
             f"{'is one' if v % mult == 0 else 'is not one'}")
            for i, v in enumerate(vals)]


def _exactq(pid, ri, noun, vals, target):
    return [(f"{noun} is set to {v} (scenario {i + 1}). Is that "
             f"allowed?", v == target,
             f"profile {pid} rule ({ri}) requires {noun[4:]} of "
             f"exactly {target}; {v} "
             f"{'is ' + str(target) if v == target else 'is not ' + str(target)}")
            for i, v in enumerate(vals)]


def _enum_eqq(pid, ri, noun, short, vals, target):
    return [(f"{noun} is set to {v} (scenario {i + 1}). Is that "
             f"allowed?", v == target,
             f"profile {pid} rule ({ri}) requires {short} to be "
             f"{target}; {v} "
             f"{'is ' + target if v == target else 'is not ' + target}")
            for i, v in enumerate(vals)]


def _enum_notq(pid, ri, noun, short, vals, banned):
    return [(f"{noun} is set to {v} (scenario {i + 1}). Is that "
             f"allowed?", v != banned,
             f"profile {pid} rule ({ri}) forbids {short} of "
             f"{banned}; {v} "
             f"{'is not ' + banned if v != banned else 'is ' + banned}")
            for i, v in enumerate(vals)]


def _pairq(pid, ri, noun_a, noun_b, pairs):
    return [(f"SNMP is configured with {noun_a} {a} and {noun_b} "
             f"{b} (scenario {i + 1}). Is that allowed?", a < b,
             f"profile {pid} rule ({ri}) requires the {noun_a} to "
             f"be below the {noun_b}; {a} "
             f"{'is below' if a < b else 'is not below'} {b}")
            for i, (a, b) in enumerate(pairs)]


PACKETSIZE = "The snmp-server packetsize"
QUEUE = "The snmp-server queue-length"
DSCP = "The snmp-server ip dscp"
PREC = "The snmp-server ip precedence"
MGRTO = "The snmp-server manager session-timeout"
TRAPTO = "The snmp-server trap timeout"
CACHE = "The snmp-server subagent cache timeout"
DATA = "The snmp-server subagent datastage timeout"
FETCH = "The snmp-server subagent fetch count"
ATMI = "The snmp-server traps atm pvc interval"
ATMF = "The snmp-server traps atm pvc fail-interval"
SUBIFC = "The snmp-server traps atm subif count"
SUBIFI = "The snmp-server traps atm subif interval"
ERRR = "The snmp-server traps errdisable notification-rate"
PSR = "The snmp-server traps port-security trap-rate"
OSPFM = "The snmp-server traps ospf max-traps"
OSPFW = "The snmp-server traps ospf window-size"
O3M = "The snmp-server traps ospfv3 max-traps"
O3W = "The snmp-server traps ospfv3 window-size"
PERM = "The snmp-server community permission"
INCE = "The snmp-server view inc-exl"
PROTO = "The snmp-server file-transfer protocol"
PERM_S = "the snmp-server community permission"
INCE_S = "the snmp-server view inc-exl"
PROTO_S = "the snmp-server file-transfer protocol"
PERM_RO = ["ro", "rw", "ro", "ro", "rw", "ro", "rw", "ro", "ro",
           "rw", "ro", "ro", "rw", "ro", "ro"]
PERM_NOT_RW = ["ro", "rw", "ro", "ro", "rw", "ro", "rw", "ro",
               "ro", "rw", "ro", "ro", "rw", "ro", "ro"]
INCE_INCLUDED = ["included", "excluded", "included", "included",
                 "excluded", "included", "excluded", "included",
                 "included", "excluded", "included", "included",
                 "excluded", "included", "included"]
INCE_EXCLUDED = ["excluded", "included", "excluded", "excluded",
                 "included", "excluded", "included", "excluded",
                 "excluded", "included", "excluded", "excluded",
                 "included", "excluded", "excluded"]
PROTO_SCP = ["scp", "tftp", "scp", "scp", "ftp", "scp", "sftp",
             "scp", "scp", "rcp", "scp", "scp", "ftp", "scp", "scp"]
PROTO_NOT_TFTP = ["scp", "tftp", "scp", "ftp", "tftp", "sftp",
                  "scp", "rcp", "tftp", "scp", "ftp", "tftp",
                  "scp", "sftp", "scp"]


def _rs_profiles31():
    P = []

    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})

    prof("P63", "snmp core design standard", [
        _rule("snmp-server packetsize must not exceed 9000",
              P_PACKETSIZE,
              _capq("P63", 1, PACKETSIZE,
                    [484, 1000, 1500, 5000, 8999, 9000, 9001, 12000,
                     17892, 9000, 6000, 9000, 10000, 576, 9001],
                    9000)),
        _rule("snmp-server queue-length must be at least 100",
              P_QUEUE,
              _floorq("P63", 2, QUEUE,
                      [1, 10, 50, 99, 100, 101, 500, 1000, 5000, 100,
                       250, 99, 100, 2000, 42], 100)),
        _rule("snmp-server ip dscp must not exceed 46", P_DSCP,
              _capq("P63", 3, DSCP,
                    [0, 8, 16, 32, 45, 46, 47, 56, 63, 46, 40, 46,
                     48, 10, 47], 46)),
        _rule("snmp-server community permission must be ro",
              P_COMM_PERM,
              _enum_eqq("P63", 4, PERM, PERM_S, PERM_RO, "ro")),
    ])
    prof("P64", "snmp trap discipline", [
        _rule("snmp-server trap timeout must be at least 30",
              P_TRAP_TO,
              _floorq("P64", 1, TRAPTO,
                      [1, 5, 10, 29, 30, 31, 60, 300, 1000, 30, 45,
                       29, 30, 120, 15], 30)),
        _rule("snmp-server traps atm pvc interval must not exceed "
              "1800", P_ATM_INTERVAL,
              _capq("P64", 2, ATMI,
                    [1, 60, 300, 900, 1799, 1800, 1801, 2700, 3600,
                     1800, 1200, 1800, 2000, 100, 1801], 1800)),
        _rule("snmp-server traps errdisable notification-rate must "
              "not exceed 5000", P_ERR_RATE,
              _capq("P64", 3, ERRR,
                    [0, 100, 500, 1000, 4999, 5000, 5001, 7500,
                     10000, 5000, 2500, 5000, 6000, 200, 5001],
                    5000)),
        _rule("snmp-server traps port-security trap-rate must be a "
              "multiple of 10", P_PS_RATE,
              _multq("P64", 4, PSR,
                     [0, 10, 100, 500, 1000, 1, 9, 11, 15, 25, 10,
                      200, 1000, 5, 990], 10)),
    ])
    prof("P65", "snmp threshold policy", [
        _rule("snmp-server manager session-timeout must be at "
              "least 300", P_MGR_TO,
              _floorq("P65", 1, MGRTO,
                      [10, 60, 120, 299, 300, 301, 600, 3600,
                       2147483, 300, 900, 299, 300, 10000, 150],
                      300)),
        _rule("snmp-server subagent fetch count must not exceed "
              "80", P_FETCH,
              _capq("P65", 2, FETCH,
                    [1, 5, 10, 25, 79, 80, 81, 90, 100, 80, 50, 80,
                     85, 3, 81], 80)),
        _rule("snmp-server traps ospf max-traps must not exceed "
              "100", P_OSPF_MAX,
              _capq("P65", 3, OSPFM,
                    [0, 7, 10, 50, 99, 100, 101, 200, 300, 100, 75,
                     100, 150, 3, 101], 100)),
        _rule("snmp-server view inc-exl must be included",
              P_VIEW_INCE,
              _enum_eqq("P65", 4, INCE, INCE_S, INCE_INCLUDED,
                        "included")),
    ])
    prof("P66", "snmp conservative edge", [
        _rule("snmp-server subagent cache timeout must not exceed "
              "60", P_CACHE_TO,
              _capq("P66", 1, CACHE,
                    [0, 5, 10, 30, 59, 60, 61, 90, 100, 60, 45, 60,
                     75, 2, 61], 60)),
        _rule("snmp-server traps atm subif count must be at least "
              "5", P_SUBIF_COUNT,
              _floorq("P66", 2, SUBIFC,
                      [1, 2, 3, 4, 5, 6, 10, 100, 1000, 5, 25, 4, 5,
                       500, 3], 5)),
        _rule("snmp-server traps ospfv3 window-size must be at "
              "least 10", P_OSPFV3_WIN,
              _floorq("P66", 3, O3W,
                      [2, 3, 5, 9, 10, 11, 20, 30, 60, 10, 15, 9, 10,
                       45, 7], 10)),
        _rule("snmp-server file-transfer protocol must be scp",
              P_FT_PROTO,
              _enum_eqq("P66", 4, PROTO, PROTO_S, PROTO_SCP, "scp")),
    ])
    prof("P67", "snmp relation standard", [
        _rule("the snmp-server traps atm pvc interval must be "
              "below the snmp-server traps atm pvc fail-interval",
              [P_ATM_INTERVAL, P_ATM_FAIL],
              _pairq("P67", 1, "atm pvc interval",
                     "atm pvc fail-interval",
                     [(100, 500), (500, 500), (500, 100), (1, 3600),
                      (250, 250), (300, 301), (301, 300),
                      (3600, 3600), (200, 800), (800, 200),
                      (499, 500), (500, 499), (50, 950), (950, 50),
                      (10, 20)])),
        _rule("snmp-server ip precedence must not exceed 5",
              P_PREC,
              _capq("P67", 2, PREC,
                    [0, 1, 2, 4, 5, 6, 7, 5, 3, 5, 6, 2, 5, 7, 6],
                    5)),
        _rule("snmp-server community permission must not be rw",
              P_COMM_PERM,
              _enum_notq("P67", 3, PERM, PERM_S, PERM_NOT_RW, "rw")),
        _rule("snmp-server subagent datastage timeout must be "
              "exactly 30", P_DATA_TO,
              _exactq("P67", 4, DATA,
                      [30, 29, 31, 0, 30, 60, 30, 100, 30, 15, 30,
                       25, 30, 45, 35], 30)),
    ])
    prof("P68", "snmp strict core", [
        _rule("snmp-server traps ospf window-size must be a "
              "multiple of 5", P_OSPF_WIN,
              _multq("P68", 1, OSPFW,
                     [5, 10, 30, 60, 2, 3, 7, 12, 15, 5, 20, 60, 5,
                      11, 55], 5)),
        _rule("snmp-server traps atm subif interval must not "
              "exceed 1800", P_SUBIF_INTERVAL,
              _capq("P68", 2, SUBIFI,
                    [0, 60, 300, 900, 1799, 1800, 1801, 2700, 3600,
                     1800, 1200, 1800, 2000, 100, 1801], 1800)),
        _rule("snmp-server traps ospfv3 max-traps must be at "
              "least 10", P_OSPFV3_MAX,
              _floorq("P68", 3, O3M,
                      [0, 1, 5, 9, 10, 11, 50, 100, 300, 10, 25, 9,
                       10, 200, 7], 10)),
        _rule("snmp-server packetsize must be at least 1000",
              P_PACKETSIZE,
              _floorq("P68", 4, PACKETSIZE,
                      [484, 500, 750, 999, 1000, 1001, 1500, 5000,
                       17892, 1000, 2000, 999, 1000, 9000, 600],
                      1000)),
    ])
    return P


def _rs_profiles_holdout():
    P = []

    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})

    prof("P69", "snmp reserved standard", [
        _rule("snmp-server subagent fetch count must be at least "
              "20", P_FETCH,
              _floorq("P69", 1, FETCH,
                      [1, 5, 10, 19, 20, 21, 50, 75, 100, 20, 40, 19,
                       20, 99, 12], 20)),
        _rule("snmp-server trap timeout must not exceed 500",
              P_TRAP_TO,
              _capq("P69", 2, TRAPTO,
                    [1, 30, 60, 120, 499, 500, 501, 750, 1000, 500,
                     250, 500, 600, 10, 501], 500)),
        _rule("snmp-server view inc-exl must be excluded",
              P_VIEW_INCE,
              _enum_eqq("P69", 3, INCE, INCE_S, INCE_EXCLUDED,
                        "excluded")),
        _rule("snmp-server traps atm subif count must be a "
              "multiple of 25", P_SUBIF_COUNT,
              _multq("P69", 4, SUBIFC,
                     [25, 50, 100, 500, 1000, 1, 24, 26, 30, 99, 25,
                      75, 1000, 10, 125], 25)),
    ])
    prof("P70", "snmp holdout relation standard", [
        _rule("snmp-server ip precedence must be exactly 5",
              P_PREC,
              _exactq("P70", 1, PREC,
                      [5, 4, 6, 0, 5, 7, 5, 3, 5, 2, 5, 1, 5, 6, 4],
                      5)),
        _rule("the snmp-server subagent cache timeout must be "
              "below the snmp-server subagent datastage timeout",
              [P_CACHE_TO, P_DATA_TO],
              _pairq("P70", 2, "subagent cache timeout",
                     "subagent datastage timeout",
                     [(10, 50), (50, 50), (50, 10), (0, 100),
                      (25, 25), (30, 31), (31, 30), (100, 100),
                      (20, 80), (80, 20), (49, 50), (50, 49),
                      (5, 95), (95, 5), (0, 1)])),
        _rule("snmp-server manager session-timeout must be a "
              "multiple of 1000", P_MGR_TO,
              _multq("P70", 3, MGRTO,
                     [1000, 2000, 10000, 50000, 100000, 10, 999,
                      1001, 1500, 1000, 5000, 2500, 1000, 12345,
                      3000], 1000)),
        _rule("snmp-server file-transfer protocol must not be "
              "tftp", P_FT_PROTO,
              _enum_notq("P70", 4, PROTO, PROTO_S, PROTO_NOT_TFTP,
                         "tftp")),
    ])
    return P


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
                    "source": {"modules": V4.src_modules(
                        r["paths"], facts, revs),
                        "profile": (f"{pid} (authored, embedded in "
                                    f"prompt)")},
                    "validation": {"tool": "none",
                                   "note": "profile rule, not base "
                                           "schema"}})
    return records


# ------------------------------------------------------------ batches
def gen_rs(force: bool = False) -> dict:
    if not batch_guard("rs_snmp", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = _rs_records(_rs_profiles31(), "V31-RS", "rs31",
                          "template_instance_v31", facts, revs)
    records, n_dedup = dedupe(records, all_prompts(
        exclude=PARTS / "rs_snmp.jsonl"))
    assert_train_clean(records, "rs_snmp")
    assign_splits(records, quota=24)
    write_part("rs_snmp", records)
    return report("rs_snmp", {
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
    out = _rs_records(_rs_profiles_holdout(), "V31-HRS", "hrs31",
                      "template_instance_v31_holdout", facts, revs)
    for r in out:
        r["split"] = "held_out_v31"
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
PART_NAMES = ("rs_snmp",)


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v31 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v31]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v31 parts")
    train_add = sorted((r for r in all_v31 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v31 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v31_additions.jsonl", train_add),
                        ("dev_v31_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/tmp/v31cov/{out_name}")
        cov_out.parent.mkdir(parents=True, exist_ok=True)
        cmd = [sys.executable, str(HERE / "v3_coverage.py"),
               "--cache", str(V4.COV_CACHE),
               "--files"] + [str(f) for f in files] + \
              ["--out", str(cov_out)]
        subprocess.run(cmd, check=True, capture_output=True,
                       text=True)
        return json.loads(cov_out.read_text())

    base_files = [CORPUS / "train_v3_combined.jsonl"]
    for n in range(4, 31):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before31.json")
    after = coverage(base_files + [CORPUS / "train_v31_additions.jsonl",
                                   CORPUS / "dev_v31_additions.jsonl"],
                     "after31.json")
    addendum = {
        "corpus": "v31 additions (tranche 29, DEPTH, RS, SNMP "
                  "profiles P63-P68 only; train/dev only; "
                  "benchmark v1, corpora v1-v30 and holdouts "
                  "v3-v30 frozen, untouched; no new combined file "
                  "— the v3 combined train remains the checkpoint)",
        "generator": "gen_corpus_v31.py",
        "plan": "yang-learn/CORPUS_V31_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V31_LOG.md",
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
        "held_out_v31": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v31.jsonl",
            "overlap": "zero prompts shared with any v1-v31 "
                       "train/dev file, holdout-v3..v30 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v31_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68248,
            "before_v31_raw": before["covered_strict_count"],
            "before_v31_normalized":
                before["covered_strict_normalized"],
            "with_v31_additions_raw": after["covered_strict_count"],
            "with_v31_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note": "not computed in this build (same as v4-v30): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "RS verdicts via in-generator declarative "
                      "predicates over pyang facts (v3-v5, v23, "
                      "v25, v27, v29 method); every batch "
                      "independently verified by fresh checker code "
                      "(verify_v31_rs.py, verify_v31_holdout.py) "
                      "that re-evaluates each verdict by parsing "
                      "the rule text and tested value(s) out of "
                      "the prompt; all additions prompt-deduped "
                      "against every earlier split, part and "
                      "holdout",
        "blockers": [
            "B1: Cisco-IOS-XE-bgp (and Cisco-IOS-XE-rip) are "
            "absent from the scoped yangson library, so no "
            "BGP/RIP instance could be arbitrated; BGP/RIP remain "
            "PM-only. Extending the library requires "
            "re-validating all prior verdicts and was NOT done.",
            "VRF_DEF_MUST: static routes under ip/route/vrf "
            "require a full /native/vrf definition subtree to "
            "satisfy a cross-tree must; VRF route variants remain "
            "out of IV/SR/TE scope.",
            "NO_RENDERER: no deterministic CLI renderer exists "
            "for the new families, so PV was skipped for them."]}
    (CORPUS / "manifest_v31_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v31": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "rs_snmp": gen_rs}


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
