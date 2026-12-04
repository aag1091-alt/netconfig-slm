#!/usr/bin/env python3
"""Corpus v46 generator — DEPTH tranche 44 (RS, LISP rest-of-tree
profiles).

Plan: yang-learn/CORPUS_V46_PLAN.md. Corpus v1–v45 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v46/*.jsonl,
corpus/holdout_v46.jsonl, corpus/train_v46_additions.jsonl,
corpus/dev_v46_additions.jsonl, corpus/manifest_v46_addendum.json.

RS method is v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44's,
unchanged: hand-authored deployment profiles (P119–P124 train,
P125/P126 holdout) embedded in the prompt; each rule is a
declarative predicate over LISP rest-of-tree leaves whose base
facts come ONLY from pyang (wide load, via
gen_corpus_v4.wide_facts). Source modules are resolved through
the transparent→full path index with a src_modules_any fallback
(the v45 _src_for pattern). Profile verdicts are computed by the
in-generator predicates and re-evaluated independently by
verify_v46_rs.py / verify_v46_holdout.py (fresh code that parses
the rule text and tested value(s) back out of each prompt).
Holdout-v46 (P125/P126) is generated BEFORE the train part and
its profile ids never appear in train/dev (asserted). Every
profile targets at least four DISTINCT leaves (the v23 P32
collision lesson). Holdout thresholds and question values are
disjoint from the train profiles' by construction (plan §2).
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
PARTS = CORPUS / "parts_v46"
HOLDOUT_FILE = CORPUS / "holdout_v46.jsonl"

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v46_" not in p.name and p.name != "holdout_v46.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v46":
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
    """Holdout profiles P125/P126 never appear in train/dev."""
    for r in records:
        blob = r["prompt"] + r["completion"]
        for pid in ("P125", "P126"):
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


# ------------------------------------------------------------ LISP paths
# The 25 v45 §1 range classes, transparent paths verbatim from
# gen_corpus_v45.py's PLAIN_SPECS / LIST_SPECS (plan §1).
P_A = "/native/router/lisp/ipv4/path-mtu-discovery/min"
P_B = "/native/router/lisp/ipv6/path-mtu-discovery/max"
P_C = "/native/router/lisp/ipv6/path-mtu-discovery/min"
P_D = "/native/router/lisp/map-server/nmr/non-site-ttl"
P_E = "/native/router/lisp/platform/resource-usage/local-host"
P_F = "/native/router/lisp/platform/resource-usage/warning"
P_G = "/native/router/lisp/service/ipv4/etr/map-cache-ttl"
P_H = "/native/router/lisp/service/ipv4/itr/nmr-ttl"
P_I = ("/native/router/lisp/service/ipv4/map-cache-limit"
       "/max-map-cache-entries")
P_J = ("/native/router/lisp/service/ipv4/map-cache-limit"
       "/warning-threshold")
P_K = ("/native/router/lisp/service/ipv4/map-cache-persistent"
       "/interval")
P_L = "/native/router/lisp/service/ipv4/registration-history/limit"
P_M = "/native/router/lisp/service/ipv4/site-registration/limit"
P_N = ("/native/router/lisp/service/ipv4/site-registration"
       "/warning-threshold")
P_O = ("/native/router/lisp/service/ipv4/solicit-map-request"
       "/max-per-entry")
P_P = ("/native/router/lisp/service/ipv4/solicit-map-request"
       "/suppression-time")
P_Q = "/native/router/lisp/service/ipv4/distance/alt"
P_R = "/native/router/lisp/service/ipv6/etr/map-cache-ttl"
P_S = "/native/router/lisp/service/ipv6/itr/nmr-ttl"
P_T = "/native/router/lisp/service/ethernet/etr/map-cache-ttl"
P_U = ("/native/router/lisp/service/ethernet/map-cache-limit"
       "/max-map-cache-entries")
P_V = ("/native/router/lisp/service/ethernet/site-registration"
       "/warning-threshold")
P_W = "/native/router/lisp/site/site-id"
P_X = "/native/router/lisp/remote-locator-set/ipv4-address/weight"
P_Y = ("/native/router/lisp/locator-set/ip-address"
       "/priority-and-weight/weight")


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
    return [(f"LISP is configured with {noun_a} {a} and {noun_b} "
             f"{b} (scenario {i + 1}). Is that allowed?", a < b,
             f"profile {pid} rule ({ri}) requires the {noun_a} to "
             f"be below the {noun_b}; {a} "
             f"{'is below' if a < b else 'is not below'} {b}")
            for i, (a, b) in enumerate(pairs)]


A = "The LISP ipv4 path-mtu-discovery min"
B = "The LISP ipv6 path-mtu-discovery max"
C = "The LISP ipv6 path-mtu-discovery min"
D = "The LISP map-server nmr non-site-ttl"
E = "The LISP platform resource-usage local-host"
F = "The LISP platform resource-usage warning"
G = "The LISP service ipv4 etr map-cache-ttl"
H = "The LISP service ipv4 itr nmr-ttl"
I = "The LISP service ipv4 map-cache-limit max-map-cache-entries"
J = "The LISP service ipv4 map-cache-limit warning-threshold"
K = "The LISP service ipv4 map-cache-persistent interval"
L = "The LISP service ipv4 registration-history limit"
M = "The LISP service ipv4 site-registration limit"
N = "The LISP service ipv4 site-registration warning-threshold"
O = "The LISP service ipv4 solicit-map-request max-per-entry"
Pp = "The LISP service ipv4 solicit-map-request suppression-time"
Q = "The LISP service ipv4 distance alt"
R = "The LISP service ipv6 etr map-cache-ttl"
S = "The LISP service ipv6 itr nmr-ttl"
T = "The LISP service ethernet etr map-cache-ttl"
U = ("The LISP service ethernet map-cache-limit "
     "max-map-cache-entries")
V = "The LISP service ethernet site-registration warning-threshold"
W = "The LISP site site-id"
X = "The LISP remote-locator-set ipv4-address weight"
Y = ("The LISP locator-set ip-address priority-and-weight weight")


def _rs_profiles46():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P119", "lisp rest mtu standard", [
        _rule("LISP ipv4 path-mtu-discovery min must not exceed 2000", P_A,
              _capq("P119", 1, A, [68,100,500,1000,1999,2000,2001,3000,9000,2000,1500,2000,5000,70,2001], 2000)),
        _rule("LISP ipv6 path-mtu-discovery max must be at least 1000", P_B,
              _floorq("P119", 2, B, [68,100,500,999,1000,1001,1500,9000,65535,1000,1000,999,1000,2000,250], 1000)),
        _rule("LISP ipv6 path-mtu-discovery min must not exceed 9000", P_C,
              _capq("P119", 3, C, [68,100,1000,5000,8999,9000,9001,10000,65535,9000,4500,9000,12000,70,9001], 9000)),
        _rule("LISP map-server nmr non-site-ttl must be at least 100", P_D,
              _floorq("P119", 4, D, [1,10,50,99,100,101,360,720,1440,100,100,99,100,1000,25], 100)),
    ])
    prof("P120", "lisp rest platform standard", [
        _rule("LISP platform resource-usage local-host must not exceed 80", P_E,
              _capq("P120", 1, E, [1,5,10,50,79,80,81,90,95,100,80,40,80,99,81], 80)),
        _rule("LISP platform resource-usage warning must be at least 20", P_F,
              _floorq("P120", 2, F, [1,2,5,19,20,21,50,75,95,20,20,19,20,60,10], 20)),
        _rule("LISP service ipv4 etr map-cache-ttl must not exceed 7200", P_G,
              _capq("P120", 3, G, [60,100,1000,3600,7199,7200,7201,9000,10080,7200,1800,7200,8000,61,7201], 7200)),
        _rule("LISP service ipv4 itr nmr-ttl must be at least 60", P_H,
              _floorq("P120", 4, H, [1,5,10,59,60,61,300,600,900,60,60,59,60,450,30], 60)),
    ])
    prof("P121", "lisp rest cache standard", [
        _rule("LISP service ipv4 map-cache-limit max-map-cache-entries must not exceed 50000", P_I,
              _capq("P121", 1, I, [0,1,100,5000,49999,50000,50001,75000,100000,50000,25000,50000,60000,10,50001], 50000)),
        _rule("LISP service ipv4 map-cache-limit warning-threshold must be at least 10", P_J,
              _floorq("P121", 2, J, [0,1,2,9,10,11,50,80,100,10,10,9,10,33,5], 10)),
        _rule("LISP service ipv4 map-cache-persistent interval must be a multiple of 60", P_K,
              _multq("P121", 3, K, [60,120,300,600,1440,1,59,61,100,150,60,660,90,720,1439], 60)),
        _rule("LISP service ipv4 registration-history limit must be at least 1000", P_L,
              _floorq("P121", 4, L, [0,1,100,999,1000,1001,5000,100000,1000000,1000,1000,999,1000,50000,500], 1000)),
    ])
    prof("P122", "lisp rest registration standard", [
        _rule("LISP service ipv4 site-registration limit must not exceed 100000", P_M,
              _capq("P122", 1, M, [1,10,100,1000,99999,100000,100001,1000000,4294967295,100000,50000,100000,200000,2,100001], 100000)),
        _rule("LISP service ipv4 site-registration warning-threshold must be at least 25", P_N,
              _floorq("P122", 2, N, [1,2,5,24,25,26,50,75,100,25,25,24,25,60,10], 25)),
        _rule("LISP service ipv4 solicit-map-request max-per-entry must not exceed 50", P_O,
              _capq("P122", 3, O, [1,2,5,10,49,50,51,75,100,50,25,50,60,3,51], 50)),
        _rule("LISP service ipv4 solicit-map-request suppression-time must be at least 30", P_P,
              _floorq("P122", 4, Pp, [1,2,5,29,30,31,60,120,600,30,30,29,30,300,15], 30)),
    ])
    prof("P123", "lisp rest service standard", [
        _rule("LISP service ipv4 distance alt must not exceed 200", P_Q,
              _capq("P123", 1, Q, [1,5,10,100,199,200,201,220,255,200,150,200,240,2,201], 200)),
        _rule("LISP service ipv6 etr map-cache-ttl must be at least 120", P_R,
              _floorq("P123", 2, R, [60,61,100,119,120,121,1000,3600,10080,120,120,119,120,5400,90], 120)),
        _rule("LISP service ipv6 itr nmr-ttl must not exceed 600", P_S,
              _capq("P123", 3, S, [1,5,10,300,599,600,601,750,900,600,150,600,700,2,601], 600)),
        _rule("LISP service ethernet etr map-cache-ttl must be a multiple of 100", P_T,
              _multq("P123", 4, T, [100,200,500,1000,3600,60,61,150,250,999,100,300,99,700,10079], 100)),
    ])
    prof("P124", "lisp rest relation standard", [
        _rule("the LISP remote-locator-set ipv4-address weight must be below the LISP locator-set ip-address priority-and-weight weight", [P_X, P_Y],
              _pairq("P124", 1, "LISP remote-locator-set ipv4-address weight", "LISP locator-set ip-address priority-and-weight weight",
                     [(0,100),(50,50),(25,10),(0,1),(10,10),(10,11),(11,10),(100,100),(5,90),(90,5),(30,60),(60,30),(0,50),(100,0),(45,46)])),
        _rule("LISP service ethernet map-cache-limit max-map-cache-entries must be at least 2000", P_U,
              _floorq("P124", 2, U, [0,1,100,1999,2000,2001,5000,10000,100000,2000,2000,1999,2000,7500,500], 2000)),
        _rule("LISP service ethernet site-registration warning-threshold must not exceed 90", P_V,
              _capq("P124", 3, V, [1,2,5,50,89,90,91,95,100,90,75,90,99,3,91], 90)),
        _rule("LISP site site-id must be exactly 4242", P_W,
              _exactq("P124", 4, W, [4242,0,4242,4242,4241,4242,4243,100000,4242,42,4242,100,4242,4242,5000], 4242)),
    ])
    return P


def _rs_profiles_holdout():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P125", "lisp rest reserved standard", [
        _rule("LISP ipv4 path-mtu-discovery min must be at least 500", P_A,
              _floorq("P125", 1, A, [69,200,400,499,501,600,800,1200,65535,501,501,499,501,2500,350], 500)),
        _rule("LISP service ipv4 etr map-cache-ttl must be at least 300", P_G,
              _floorq("P125", 2, G, [62,150,250,299,301,400,2000,5000,10079,301,301,299,301,6000,200], 300)),
        _rule("LISP service ipv4 map-cache-limit max-map-cache-entries must be at least 5000", P_I,
              _floorq("P125", 3, I, [2,200,1000,4999,5001,6000,20000,99999,5001,5001,4999,5001,30000,20,7500], 5000)),
        _rule("LISP service ipv4 site-registration warning-threshold must not exceed 75", P_N,
              _capq("P125", 4, N, [3,15,40,74,76,80,99,76,76,74,76,85,4,76,55], 75)),
    ])
    prof("P126", "lisp rest holdout relation standard", [
        _rule("the LISP service ipv4 etr map-cache-ttl must be below the LISP service ipv6 etr map-cache-ttl", [P_G, P_R],
              _pairq("P126", 1, "LISP service ipv4 etr map-cache-ttl", "LISP service ipv6 etr map-cache-ttl",
                     [(70,10070),(500,510),(3000,2900),(80,10079),(700,710),(700,700),(710,700),(10000,9990),(210,5000),(4000,300),(1500,1600),(950,940),(75,10075),(10005,85),(999,1009)])),
        _rule("LISP platform resource-usage local-host must be at least 30", P_E,
              _floorq("P126", 2, E, [2,15,29,31,60,70,98,31,31,29,31,85,3,31,45], 30)),
        _rule("LISP service ipv4 site-registration limit must be at least 5000", P_M,
              _floorq("P126", 3, M, [3,200,4999,5001,10000,123456,5001,5001,4999,5001,7777,4,5001,9999,2500], 5000)),
        _rule("LISP service ipv4 solicit-map-request max-per-entry must be at least 5", P_O,
              _floorq("P126", 4, O, [4,6,7,20,99,6,6,4,6,33,90,8,6,44,12], 5)),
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
    if not batch_guard("rs_lisp_rest", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = _rs_records(_rs_profiles46(), "V46-RS", "rs46",
                          "template_instance_v46", facts, revs)
    records, n_dedup = dedupe(records, all_prompts(
        exclude=PARTS / "rs_lisp_rest.jsonl"))
    assert_train_clean(records, "rs_lisp_rest")
    assign_splits(records, quota=24)
    write_part("rs_lisp_rest", records)
    return report("rs_lisp_rest", {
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
    out = _rs_records(_rs_profiles_holdout(), "V46-HRS", "hrs46",
                      "template_instance_v46_holdout", facts, revs)
    for r in out:
        r["split"] = "held_out_v46"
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
PART_NAMES = ("rs_lisp_rest",)


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v46 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v46]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v46 parts")
    train_add = sorted((r for r in all_v46 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v46 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v46_additions.jsonl", train_add),
                        ("dev_v46_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/tmp/v46cov/{out_name}")
        cov_out.parent.mkdir(parents=True, exist_ok=True)
        cmd = [sys.executable, str(HERE / "v3_coverage.py"),
               "--cache", str(V4.COV_CACHE),
               "--files"] + [str(f) for f in files] + \
              ["--out", str(cov_out)]
        subprocess.run(cmd, check=True, capture_output=True,
                       text=True)
        return json.loads(cov_out.read_text())

    base_files = [CORPUS / "train_v3_combined.jsonl"]
    for n in range(4, 46):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before46.json")
    after = coverage(base_files + [CORPUS / "train_v46_additions.jsonl",
                                   CORPUS / "dev_v46_additions.jsonl"],
                     "after46.json")
    addendum = {
        "corpus":  "v46 additions (tranche 44, DEPTH, RS, LISP "
                   "rest-of-tree profiles P119-P124 only; train/dev "
                   "only; benchmark v1, corpora v1-v45 and holdouts "
                   "v3-v45 frozen, untouched; no new combined file "
                  "— the v3 combined train remains the checkpoint)",
        "generator": "gen_corpus_v46.py",
        "plan": "yang-learn/CORPUS_V46_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V46_LOG.md",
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
        "held_out_v46": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v46.jsonl",
            "overlap":  "zero prompts shared with any v1-v46 "
                        "train/dev file, holdout-v3..v45 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v46_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68248,
            "before_v46_raw": before["covered_strict_count"],
            "before_v46_normalized":
                before["covered_strict_normalized"],
            "with_v46_additions_raw": after["covered_strict_count"],
            "with_v46_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note":  "not computed in this build (same as v4-v45): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "RS verdicts via in-generator declarative "
                      "predicates over pyang facts (v3-v5, v23, "
                      "v25, v27, v29, v31, v33, v44 method); every "
                      "batch independently verified by fresh "
                      "checker code (verify_v46_rs.py, "
                      "verify_v46_holdout.py) that re-evaluates "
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
    (CORPUS / "manifest_v46_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v46": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "rs_lisp_rest": gen_rs}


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
