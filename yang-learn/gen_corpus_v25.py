#!/usr/bin/env python3
"""Corpus v25 generator — DEPTH tranche 23 (RS, router LISP).

Plan: yang-learn/CORPUS_V25_PLAN.md. Corpus v1–v24 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v25/*.jsonl,
corpus/holdout_v25.jsonl, corpus/train_v25_additions.jsonl,
corpus/dev_v25_additions.jsonl, corpus/manifest_v25_addendum.json.

RS method is v23's, unchanged: hand-authored deployment profiles
(P39–P44 train, P45/P46 holdout) embedded in the prompt; each rule
is a declarative predicate over LISP leaves whose base facts come
ONLY from pyang (wide load, via gen_corpus_v4.wide_facts). Profile
verdicts are computed by the in-generator predicates and
re-evaluated independently by verify_v25_rs.py /
verify_v25_holdout.py (fresh code that parses the rule text and
tested value(s) back out of each prompt). Holdout-v25 (P45/P46)
is generated BEFORE the train part and its profile ids never
appear in train/dev (asserted). Every profile targets four
DISTINCT leaves (the v23 P32 collision lesson).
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
PARTS = CORPUS / "parts_v25"
HOLDOUT_FILE = CORPUS / "holdout_v25.jsonl"

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v25_" not in p.name and p.name != "holdout_v25.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v25":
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
    """Holdout profiles P45/P46 never appear in train/dev."""
    for r in records:
        blob = r["prompt"] + r["completion"]
        for pid in ("P45", "P46"):
            if f"profile {pid}" in blob:
                raise SystemExit(
                    f"{where}: record {r['id']} uses holdout "
                    f"profile {pid}")


# ------------------------------------------------------------ LISP paths
P_MTU = "/native/router/lisp/control-packet/mtu"
P_CACHE = "/native/router/lisp/ddt/cache-limit"
P_DOMAIN = "/native/router/lisp/domain-id"
P_MH = "/native/router/lisp/multihoming-id"
P_PERIOD = "/native/router/lisp/other-xtr-probe/period"
P_PDT = "/native/router/lisp/publication-delete-timer"
P_WT = ("/native/router/lisp/map-server/site-registration/"
        "warning-threshold")
P_PMTU = "/native/router/lisp/ipv4/path-mtu-discovery/max"
P_ENC = "/native/router/lisp/service/ipv4/encapsulation"
P_AF = ("/native/router/lisp/site/allow-locator-default-etr/"
        "address-family")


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
    return [(f"LISP is configured with {noun_a} {a} and {noun_b} "
             f"{b} (scenario {i + 1}). Is that allowed?", a < b,
             f"profile {pid} rule ({ri}) requires the {noun_a} to "
             f"be below the {noun_b}; {a} "
             f"{'is below' if a < b else 'is not below'} {b}")
            for i, (a, b) in enumerate(pairs)]


MTU = "The LISP control-packet mtu"
CACHE = "The LISP ddt cache-limit"
DOMAIN = "The LISP domain-id"
MH = "The LISP multihoming-id"
PERIOD = "The LISP other-xtr-probe period"
PDT = "The LISP publication-delete-timer"
WT = "The LISP site-registration warning-threshold"
PMTU = "The LISP ipv4 path-mtu-discovery max"
ENC = "The LISP service ipv4 encapsulation"
AF = "The LISP site address-family"
ENC_S = "the LISP service ipv4 encapsulation"
AF_S = "the LISP site address-family"
ENCS = ["lisp", "vxlan", "lisp", "vxlan", "lisp", "lisp", "vxlan",
        "lisp", "vxlan", "lisp", "vxlan", "lisp", "lisp", "vxlan",
        "lisp"]
AFS4 = ["ipv4", "ipv6", "ipv4", "ipv6", "ipv4", "ipv4", "ipv6",
        "ipv4", "ipv6", "ipv4", "ipv6", "ipv4", "ipv4", "ipv6",
        "ipv4"]
AFS6 = ["ipv6", "ipv4", "ipv6", "ipv4", "ipv6", "ipv6", "ipv4",
        "ipv6", "ipv4", "ipv6", "ipv4", "ipv6", "ipv6", "ipv4",
        "ipv6"]


def _rs_profiles25():
    P = []

    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})

    prof("P39", "LISP core design standard", [
        _rule("LISP control-packet mtu must not exceed 1500", P_MTU,
              _capq("P39", 1, MTU,
                    [304, 576, 1000, 1400, 1499, 1500, 1501, 2000,
                     4352, 10000, 1500, 1492, 1500, 1600, 900],
                    1500)),
        _rule("LISP ddt cache-limit must be at least 1000", P_CACHE,
              _floorq("P39", 2, CACHE,
                      [1, 10, 100, 999, 1000, 1001, 5000, 10000,
                       100000, 1000, 2000, 999, 1500, 1000, 500],
                      1000)),
        _rule("LISP other-xtr-probe period must not exceed 300",
              P_PERIOD,
              _capq("P39", 3, PERIOD,
                    [5, 30, 60, 100, 299, 300, 301, 600, 900, 300,
                     120, 300, 450, 30, 301], 300)),
        _rule("LISP service ipv4 encapsulation must be lisp", P_ENC,
              _enum_eqq("P39", 4, ENC, ENC_S, ENCS, "lisp")),
    ])
    prof("P40", "LISP timer discipline", [
        _rule("LISP publication-delete-timer must be at least 60",
              P_PDT,
              _floorq("P40", 1, PDT,
                      [3, 10, 30, 59, 60, 61, 120, 300, 720, 1440,
                       60, 90, 59, 60, 45], 60)),
        _rule("LISP other-xtr-probe period must be a multiple of "
              "60", P_PERIOD,
              _multq("P40", 2, PERIOD,
                     [60, 120, 300, 600, 900, 5, 61, 100, 299, 301,
                      30, 60, 660, 250, 900], 60)),
        _rule("LISP ipv4 path-mtu-discovery max must not exceed "
              "1500", P_PMTU,
              _capq("P40", 3, PMTU,
                    [68, 576, 1000, 1400, 1499, 1500, 1501, 2000,
                     9000, 65535, 1500, 1492, 1500, 1600, 900],
                    1500)),
        _rule("LISP domain-id must not exceed 1000", P_DOMAIN,
              _capq("P40", 4, DOMAIN,
                    [1, 10, 100, 999, 1000, 1001, 5000, 100000, 1000,
                     500, 1000, 2000, 42, 1001, 999], 1000)),
    ])
    prof("P41", "LISP threshold policy", [
        _rule("LISP site-registration warning-threshold must be at "
              "least 50", P_WT,
              _floorq("P41", 1, WT,
                      [1, 10, 25, 49, 50, 51, 75, 90, 100, 50, 60,
                       49, 50, 80, 33], 50)),
        _rule("LISP multihoming-id must not exceed 100", P_MH,
              _capq("P41", 2, MH,
                    [1, 5, 10, 99, 100, 101, 500, 1000, 65535, 100,
                     50, 100, 200, 7, 101], 100)),
        _rule("LISP ddt cache-limit must be a multiple of 1000",
              P_CACHE,
              _multq("P41", 3, CACHE,
                     [1000, 2000, 5000, 10000, 50000, 100000, 1,
                      999, 1001, 1500, 1000, 3000, 2500, 1000,
                      99000], 1000)),
        _rule("LISP site address-family must be ipv4", P_AF,
              _enum_eqq("P41", 4, AF, AF_S, AFS4, "ipv4")),
    ])
    prof("P42", "LISP conservative edge", [
        _rule("LISP control-packet mtu must be at least 1400",
              P_MTU,
              _floorq("P42", 1, MTU,
                      [304, 1000, 1399, 1400, 1401, 1492, 1500, 4352,
                       10000, 1400, 1350, 1400, 2000, 1399, 1450],
                      1400)),
        _rule("LISP publication-delete-timer must not exceed 720",
              P_PDT,
              _capq("P42", 2, PDT,
                    [3, 60, 120, 300, 719, 720, 721, 1000, 1440, 720,
                     600, 720, 800, 100, 721], 720)),
        _rule("LISP site-registration warning-threshold must not "
              "exceed 90", P_WT,
              _capq("P42", 3, WT,
                    [1, 10, 50, 75, 89, 90, 91, 95, 100, 90, 80, 90,
                     99, 25, 91], 90)),
        _rule("LISP multihoming-id must be at least 10", P_MH,
              _floorq("P42", 4, MH,
                      [1, 5, 9, 10, 11, 42, 100, 1000, 65535, 10, 2,
                       10, 50, 9, 500], 10)),
    ])
    prof("P43", "LISP relation standard", [
        _rule("the LISP other-xtr-probe period must be below the "
              "LISP publication-delete-timer", [P_PERIOD, P_PDT],
              _pairq("P43", 1, "other-xtr-probe period",
                     "publication-delete-timer",
                     [(30, 60), (60, 60), (60, 30), (5, 1440),
                      (300, 300), (30, 31), (31, 30), (900, 900),
                      (100, 200), (200, 100), (59, 60), (60, 59),
                      (120, 180), (180, 120), (5, 6)])),
        _rule("LISP domain-id must be at least 100", P_DOMAIN,
              _floorq("P43", 2, DOMAIN,
                      [1, 10, 99, 100, 101, 500, 1000, 100000, 100,
                       50, 100, 200, 99, 100, 777], 100)),
        _rule("LISP service ipv4 encapsulation must not be vxlan",
              P_ENC,
              _enum_notq("P43", 3, ENC, ENC_S, ENCS, "vxlan")),
        _rule("LISP ddt cache-limit must be exactly 10000", P_CACHE,
              _exactq("P43", 4, CACHE,
                      [10000, 9999, 10001, 5000, 10000, 20000, 10000,
                       1, 10000, 50000, 10000, 9000, 10000, 100000,
                       10010], 10000)),
    ])
    prof("P44", "LISP strict core", [
        _rule("LISP control-packet mtu must be a multiple of 100",
              P_MTU,
              _multq("P44", 1, MTU,
                     [400, 1000, 1500, 2000, 10000, 304, 576, 1492,
                      1501, 999, 1000, 1400, 1450, 1000, 900], 100)),
        _rule("LISP ipv4 path-mtu-discovery max must be at least "
              "1400", P_PMTU,
              _floorq("P44", 2, PMTU,
                      [68, 1000, 1399, 1400, 1401, 1492, 1500, 9000,
                       65535, 1400, 1350, 1400, 2000, 1399, 1450],
                      1400)),
        _rule("LISP other-xtr-probe period must be at least 30",
              P_PERIOD,
              _floorq("P44", 3, PERIOD,
                      [5, 10, 29, 30, 31, 60, 100, 300, 900, 30, 15,
                       30, 45, 29, 120], 30)),
        _rule("LISP site-registration warning-threshold must be "
              "exactly 75", P_WT,
              _exactq("P44", 4, WT,
                      [75, 74, 76, 50, 75, 100, 75, 1, 75, 90, 75,
                       70, 75, 99, 80], 75)),
    ])
    return P


def _rs_profiles_holdout():
    P = []

    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})

    prof("P45", "LISP reserved standard", [
        _rule("LISP ddt cache-limit must not exceed 50000", P_CACHE,
              _capq("P45", 1, CACHE,
                    [1, 1000, 10000, 49999, 50000, 50001, 75000,
                     100000, 50000, 25000, 50000, 60000, 100, 50001,
                     40000], 50000)),
        _rule("LISP control-packet mtu must be at least 2000",
              P_MTU,
              _floorq("P45", 2, MTU,
                      [304, 1492, 1999, 2000, 2001, 2500, 4352,
                       10000, 2000, 1500, 2000, 3000, 1999, 2000,
                       4000], 2000)),
        _rule("LISP site address-family must be ipv6", P_AF,
              _enum_eqq("P45", 3, AF, AF_S, AFS6, "ipv6")),
        _rule("LISP publication-delete-timer must be a multiple "
              "of 120", P_PDT,
              _multq("P45", 4, PDT,
                     [120, 240, 600, 1200, 1440, 3, 100, 119, 121,
                      300, 120, 360, 250, 120, 1320], 120)),
    ])
    prof("P46", "LISP holdout relation standard", [
        _rule("LISP domain-id must be exactly 777", P_DOMAIN,
              _exactq("P46", 1, DOMAIN,
                      [777, 776, 778, 100, 777, 1000, 777, 1, 777,
                       500, 777, 700, 777, 100000, 780], 777)),
        _rule("the LISP control-packet mtu must be below the LISP "
              "ipv4 path-mtu-discovery max", [P_MTU, P_PMTU],
              _pairq("P46", 2, "control-packet mtu",
                     "ipv4 path-mtu-discovery max",
                     [(1000, 1500), (1500, 1500), (1500, 1000),
                      (304, 65535), (1400, 1400), (1000, 1001),
                      (1001, 1000), (10000, 10000), (576, 2000),
                      (2000, 576), (1499, 1500), (1500, 1499),
                      (1200, 1800), (1800, 1200), (304, 305)])),
        _rule("LISP multihoming-id must be a multiple of 25", P_MH,
              _multq("P46", 3, MH,
                     [25, 50, 100, 1000, 65525, 1, 24, 26, 30, 75,
                      25, 125, 99, 25, 10000], 25)),
        _rule("LISP other-xtr-probe period must not exceed 600",
              P_PERIOD,
              _capq("P46", 4, PERIOD,
                    [5, 60, 100, 300, 599, 600, 601, 900, 600, 450,
                     600, 700, 30, 601, 500], 600)),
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
    if not batch_guard("rs_lisp", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = _rs_records(_rs_profiles25(), "V25-RS", "rs25",
                          "template_instance_v25", facts, revs)
    records, n_dedup = dedupe(records, all_prompts(
        exclude=PARTS / "rs_lisp.jsonl"))
    assert_train_clean(records, "rs_lisp")
    assign_splits(records, quota=24)
    write_part("rs_lisp", records)
    return report("rs_lisp", {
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
    out = _rs_records(_rs_profiles_holdout(), "V25-HRS", "hrs25",
                      "template_instance_v25_holdout", facts, revs)
    for r in out:
        r["split"] = "held_out_v25"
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
PART_NAMES = ("rs_lisp",)


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v25 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v25]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v25 parts")
    train_add = sorted((r for r in all_v25 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v25 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v25_additions.jsonl", train_add),
                        ("dev_v25_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/tmp/v25cov/{out_name}")
        cov_out.parent.mkdir(parents=True, exist_ok=True)
        cmd = [sys.executable, str(HERE / "v3_coverage.py"),
               "--cache", str(V4.COV_CACHE),
               "--files"] + [str(f) for f in files] + \
              ["--out", str(cov_out)]
        subprocess.run(cmd, check=True, capture_output=True,
                       text=True)
        return json.loads(cov_out.read_text())

    base_files = [CORPUS / "train_v3_combined.jsonl"]
    for n in range(4, 25):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before25.json")
    after = coverage(base_files + [CORPUS / "train_v25_additions.jsonl",
                                   CORPUS / "dev_v25_additions.jsonl"],
                     "after25.json")
    addendum = {
        "corpus": "v25 additions (tranche 23, DEPTH, RS, router "
                  "LISP profiles P39-P44 only; train/dev only; "
                  "benchmark v1, corpora v1-v24 and holdouts "
                  "v3-v24 frozen, untouched; no new combined file "
                  "— the v3 combined train remains the checkpoint)",
        "generator": "gen_corpus_v25.py",
        "plan": "yang-learn/CORPUS_V25_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V25_LOG.md",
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
        "held_out_v25": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v25.jsonl",
            "overlap": "zero prompts shared with any v1-v25 "
                       "train/dev file, holdout-v3..v24 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v25_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68248,
            "before_v25_raw": before["covered_strict_count"],
            "before_v25_normalized":
                before["covered_strict_normalized"],
            "with_v25_additions_raw": after["covered_strict_count"],
            "with_v25_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note": "not computed in this build (same as v4-v24): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "RS verdicts via in-generator declarative "
                      "predicates over pyang facts (v3-v5, v23 "
                      "method); every batch independently verified "
                      "by fresh checker code (verify_v25_rs.py, "
                      "verify_v25_holdout.py) that re-evaluates "
                      "each verdict by parsing the rule text and "
                      "tested value(s) out of the prompt; all "
                      "additions prompt-deduped against every "
                      "earlier split, part and holdout",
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
    (CORPUS / "manifest_v25_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v25": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "rs_lisp": gen_rs}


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
