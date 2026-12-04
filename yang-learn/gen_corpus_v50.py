#!/usr/bin/env python3
"""Corpus v50 generator — DEPTH tranche 48 (RS, policy new-ground
profiles).

Plan: yang-learn/CORPUS_V50_PLAN.md. Corpus v1–v49 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v50/*.jsonl,
corpus/holdout_v50.jsonl, corpus/train_v50_additions.jsonl,
corpus/dev_v50_additions.jsonl, corpus/manifest_v50_addendum.json.

RS method is v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44/v46's,
unchanged: hand-authored deployment profiles (P135–P140 train,
P141/P142 holdout) embedded in the prompt; each rule is a
declarative predicate over policy new-ground leaves whose base
facts come ONLY from pyang (wide load, via
gen_corpus_v4.wide_facts). Source modules are resolved through
the transparent→full path index with a src_modules_any fallback
(the v45 _src_for pattern). Profile verdicts are computed by the
in-generator predicates and re-evaluated independently by
verify_v50_rs.py / verify_v50_holdout.py (fresh code that parses
the rule text and tested value(s) back out of each prompt).
Holdout-v50 (P141/P142) is generated BEFORE the train part and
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
PARTS = CORPUS / "parts_v50"
HOLDOUT_FILE = CORPUS / "holdout_v50.jsonl"

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v50_" not in p.name and p.name != "holdout_v50.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v50":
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
    """Holdout profiles P141/P142 never appear in train/dev."""
    for r in records:
        blob = r["prompt"] + r["completion"]
        for pid in ("P141", "P142"):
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


# ------------------------------------------------------------ policy paths
# The 25 v49 §1 range classes, transparent paths verbatim from
# gen_corpus_v49.py's class list (plan §1). For the two
# access-group classes the transparent form is the elided
# input/output index path (the full schema path carries the
# input-choice/index levels, as in the v49 facts).
P_A = "/native/policy/class-map/no-match/authorizing-method-priority/equal"
P_B = "/native/policy/class-map/no-match/authorizing-method-priority/greater-than"
P_C = "/native/policy/class-map/no-match/authorizing-method-priority/less-than"
P_D = "/native/policy/class-map/no-match/current-method-priority/eq"
P_E = "/native/policy/class-map/no-match/current-method-priority/gt"
P_F = "/native/policy/class-map/no-match/current-method-priority/lt"
P_G = "/native/policy/class-map/match/not/current-method-priority/equal"
P_H = "/native/policy/class-map/match/not/current-method-priority/greater-than"
P_I = "/native/policy/class-map/match/not/current-method-priority/less-than"
P_J = "/native/policy/class-map/match/not/cos"
P_K = "/native/policy/class-map/match/not/discard-class"
P_L = "/native/policy/class-map/match/not/fr-dlci"
P_M = "/native/policy/class-map/match/not/ip/rtp/port1"
P_N = "/native/policy/class-map/match/not/ip/rtp/port2"
P_O = "/native/policy/class-map/match/not/mpls/experimental/topmost"
P_P = "/native/policy/class-map/match/not/packet-tag/packet-tag/pak-type"
P_Q = "/native/policy/class-map/match/not/packet-tag/packet-tag/pak-value"
P_R = "/native/policy/class-map/match/not/packet-tag/packet-tag/pak-mask"
P_S = "/native/policy/class-map/match/not/packet/length/max"
P_T = "/native/policy/class-map/match/not/packet/length/min"
P_U = "/native/policy/class-map/match/not/qos-group"
P_V = "/native/policy/class-map/match/not/service/efp"
P_W = "/native/policy/class-map/match/not/traffic-class"
P_X = "/native/policy/class-map/match/not/access-group/input/index"
P_Y = "/native/policy/class-map/match/not/access-group/output/index"


A = "The policy class-map no-match authorizing-method-priority equal"
B = "The policy class-map no-match authorizing-method-priority greater-than"
C = "The policy class-map no-match authorizing-method-priority less-than"
D = "The policy class-map no-match current-method-priority eq"
E = "The policy class-map no-match current-method-priority gt"
F = "The policy class-map no-match current-method-priority lt"
G = "The policy class-map match not current-method-priority equal"
H = "The policy class-map match not current-method-priority greater-than"
I = "The policy class-map match not current-method-priority less-than"
J = "The policy class-map match not cos"
K = "The policy class-map match not discard-class"
L = "The policy class-map match not fr-dlci"
M = "The policy class-map match not ip rtp port1"
N = "The policy class-map match not ip rtp port2"
O = "The policy class-map match not mpls experimental topmost"
Pp = "The policy class-map match not packet-tag pak-type"
Q = "The policy class-map match not packet-tag pak-value"
R = "The policy class-map match not packet-tag pak-mask"
S = "The policy class-map match not packet length max"
T = "The policy class-map match not packet length min"
U = "The policy class-map match not qos-group"
V = "The policy class-map match not service efp"
W = "The policy class-map match not traffic-class"
X = "The policy class-map match not access-group input index"
Y = "The policy class-map match not access-group output index"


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
    return [(f"Policy is configured with {noun_a} {a} and {noun_b} "
             f"{b} (scenario {i + 1}). Is that allowed?", a < b,
             f"profile {pid} rule ({ri}) requires the {noun_a} to "
             f"be below the {noun_b}; {a} "
             f"{'is below' if a < b else 'is not below'} {b}")
            for i, (a, b) in enumerate(pairs)]




def _rs_profiles50():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P135", "policy new priority standard", [
        _rule("policy class-map no-match authorizing-method-priority equal must not exceed 200", P_A,
              _capq("P135", 1, A, [1,5,10,50,100,199,200,201,254,200,150,200,220,2,201], 200)),
        _rule("policy class-map no-match authorizing-method-priority greater-than must be at least 20", P_B,
              _floorq("P135", 2, B, [1,2,5,19,20,21,50,100,254,20,20,19,20,75,10], 20)),
        _rule("policy class-map no-match authorizing-method-priority less-than must not exceed 180", P_C,
              _capq("P135", 3, C, [1,5,10,50,100,179,180,181,254,180,90,180,200,2,181], 180)),
        _rule("policy class-map no-match current-method-priority eq must be at least 30", P_D,
              _floorq("P135", 4, D, [1,2,5,29,30,31,60,100,254,30,30,29,30,150,15], 30)),
    ])
    prof("P136", "policy new current standard", [
        _rule("policy class-map no-match current-method-priority gt must not exceed 220", P_E,
              _capq("P136", 1, E, [1,5,10,50,100,219,220,221,254,220,110,220,240,2,221], 220)),
        _rule("policy class-map no-match current-method-priority lt must be at least 25", P_F,
              _floorq("P136", 2, F, [1,2,5,24,25,26,50,100,254,25,25,24,25,150,15], 25)),
        _rule("policy class-map match not current-method-priority equal must be at least 25", P_G,
              _floorq("P136", 3, G, [1,2,5,24,25,26,50,100,254,25,25,24,25,150,15], 25)),
        _rule("policy class-map match not current-method-priority greater-than must not exceed 190", P_H,
              _capq("P136", 4, H, [1,5,10,50,100,189,190,191,254,190,95,190,210,2,191], 190)),
    ])
    prof("P137", "policy new class standard", [
        _rule("policy class-map match not current-method-priority less-than must be at least 40", P_I,
              _floorq("P137", 1, I, [1,2,5,39,40,41,60,100,254,40,40,39,40,150,20], 40)),
        _rule("policy class-map match not cos must not exceed 5", P_J,
              _capq("P137", 2, J, [0,1,2,3,4,5,6,7,5,5,6,5,0,7,6], 5)),
        _rule("policy class-map match not discard-class must be at least 2", P_K,
              _floorq("P137", 3, K, [0,0,1,1,2,2,3,7,2,2,1,2,5,0,2], 2)),
        _rule("policy class-map match not fr-dlci must not exceed 900", P_L,
              _capq("P137", 4, L, [16,50,100,500,899,900,901,1000,1007,900,450,900,950,20,901], 900)),
    ])
    prof("P138", "policy new packet standard", [
        _rule("policy class-map match not ip rtp port1 must be at least 4000", P_M,
              _floorq("P138", 1, M, [2000,2500,3000,3999,4000,4001,10000,30000,65535,4000,4000,3999,4000,20000,3500], 4000)),
        _rule("policy class-map match not ip rtp port2 must not exceed 12000", P_N,
              _capq("P138", 2, N, [0,100,1000,5000,11999,12000,12001,15000,16383,12000,6000,12000,13000,1,12001], 12000)),
        _rule("policy class-map match not packet length max must be at least 100", P_S,
              _floorq("P138", 3, S, [1,10,50,99,100,101,500,1000,2000,100,100,99,100,1500,25], 100)),
        _rule("policy class-map match not packet length min must not exceed 1500", P_T,
              _capq("P138", 4, T, [1,10,50,500,1000,1499,1500,1501,2000,1500,750,1500,1800,2,1501], 1500)),
    ])
    prof("P139", "policy new tag standard", [
        _rule("policy class-map match not packet-tag pak-type must be a multiple of 2", P_P,
              _multq("P139", 1, Pp, [2,4,6,8,1,3,5,7,2,4,6,8,1,2,7], 2)),
        _rule("policy class-map match not packet-tag pak-value must not exceed 50000", P_Q,
              _capq("P139", 2, Q, [0,100,1000,10000,49999,50000,50001,60000,65535,50000,25000,50000,55000,10,50001], 50000)),
        _rule("policy class-map match not packet-tag pak-mask must be at least 10", P_R,
              _floorq("P139", 3, R, [0,1,5,9,10,11,100,1000,65535,10,10,9,10,5000,3], 10)),
        _rule("policy class-map match not mpls experimental topmost must not exceed 5", P_O,
              _capq("P139", 4, O, [0,1,2,3,4,5,6,7,5,5,6,5,0,7,6], 5)),
    ])
    prof("P140", "policy new relation standard", [
        _rule("the policy class-map match not packet length min must be below the policy class-map match not packet length max", [P_T, P_S],
              _pairq("P140", 1, "policy class-map match not packet length min", "policy class-map match not packet length max",
                     [(1,2000),(500,500),(100,50),(1,2),(10,10),(10,11),(11,10),(2000,2000),(5,1000),(1000,5),(300,600),(600,300),(1,500),(2000,1),(450,451)])),
        _rule("policy class-map match not qos-group must be at least 20", P_U,
              _floorq("P140", 2, U, [0,5,10,19,20,21,50,90,99,20,20,19,20,75,10], 20)),
        _rule("policy class-map match not service efp must not exceed 3000", P_V,
              _capq("P140", 3, V, [1,10,100,1000,2999,3000,3001,3500,4000,3000,1500,3000,3200,2,3001], 3000)),
        _rule("policy class-map match not traffic-class must be a multiple of 2", P_W,
              _multq("P140", 4, W, [2,4,6,1,3,5,7,2,4,6,2,4,1,6,7], 2)),
    ])
    return P


def _rs_profiles_holdout():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P141", "policy new reserved standard", [
        _rule("policy class-map match not access-group input index must not exceed 2000", P_X,
              _capq("P141", 1, X, [2,20,200,1999,2001,2200,2798,2001,2001,1999,2001,2400,3,2001,750], 2000)),
        _rule("policy class-map match not access-group output index must be at least 60", P_Y,
              _floorq("P141", 2, Y, [3,15,40,59,61,80,120,500,2798,61,61,59,61,2000,35], 60)),
        _rule("policy class-map match not packet length max must not exceed 1800", P_S,
              _capq("P141", 3, S, [2,20,200,1799,1801,1900,1999,1801,1801,1799,1801,1850,3,1801,750], 1800)),
        _rule("policy class-map match not packet-tag pak-value must not exceed 60000", P_Q,
              _capq("P141", 4, Q, [3,20,200,59999,60001,61000,65534,60001,60001,59999,60001,62000,4,60001,7500], 60000)),
    ])
    prof("P142", "policy new holdout relation standard", [
        _rule("the policy class-map match not packet length min must be below the policy class-map match not packet length max", [P_T, P_S],
              _pairq("P142", 1, "policy class-map match not packet length min", "policy class-map match not packet length max",
                     [(11,222),(333,444),(555,444),(66,777),(888,990),(990,888),(123,234),(234,123),(77,1999),(1999,77),(135,246),(246,135),(13,1313),(1313,13),(999,1001)])),
        _rule("policy class-map no-match authorizing-method-priority greater-than must be at least 50", P_B,
              _floorq("P142", 2, B, [3,15,40,49,51,60,80,120,253,51,51,49,51,250,35], 50)),
        _rule("policy class-map match not service efp must be at least 70", P_V,
              _floorq("P142", 3, V, [3,15,40,69,71,200,500,2000,3999,71,71,69,71,2500,35], 70)),
        _rule("policy class-map match not current-method-priority equal must not exceed 240", P_G,
              _capq("P142", 4, G, [3,40,90,239,241,250,253,241,241,239,241,245,4,241,120], 240)),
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
    if not batch_guard("rs_policy_new", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = _rs_records(_rs_profiles50(), "V50-RS", "rs50",
                          "template_instance_v50", facts, revs)
    records, n_dedup = dedupe(records, all_prompts(
        exclude=PARTS / "rs_policy_new.jsonl"))
    assert_train_clean(records, "rs_policy_new")
    assign_splits(records, quota=24)
    write_part("rs_policy_new", records)
    return report("rs_policy_new", {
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
    out = _rs_records(_rs_profiles_holdout(), "V50-HRS", "hrs50",
                      "template_instance_v50_holdout", facts, revs)
    for r in out:
        r["split"] = "held_out_v50"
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
PART_NAMES = ("rs_policy_new",)


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v50 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v50]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v50 parts")
    train_add = sorted((r for r in all_v50 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v50 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v50_additions.jsonl", train_add),
                        ("dev_v50_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/tmp/v50cov/{out_name}")
        cov_out.parent.mkdir(parents=True, exist_ok=True)
        cmd = [sys.executable, str(HERE / "v3_coverage.py"),
               "--cache", str(V4.COV_CACHE),
               "--files"] + [str(f) for f in files] + \
              ["--out", str(cov_out)]
        subprocess.run(cmd, check=True, capture_output=True,
                       text=True)
        return json.loads(cov_out.read_text())

    base_files = [CORPUS / "train_v3_combined.jsonl"]
    for n in range(4, 50):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before50.json")
    after = coverage(base_files + [CORPUS / "train_v50_additions.jsonl",
                                   CORPUS / "dev_v50_additions.jsonl"],
                     "after50.json")
    addendum = {
        "corpus":  "v50 additions (tranche 48, DEPTH, RS, policy "
                   "new-ground profiles P135-P140 only; train/dev "
                   "only; benchmark v1, corpora v1-v49 and holdouts "
                   "v3-v49 frozen, untouched; no new combined file "
                  "— the v3 combined train remains the checkpoint)",
        "generator": "gen_corpus_v50.py",
        "plan": "yang-learn/CORPUS_V50_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V50_LOG.md",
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
        "held_out_v50": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v50.jsonl",
            "overlap":  "zero prompts shared with any v1-v50 "
                        "train/dev file, holdout-v3..v49 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v50_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68248,
            "before_v50_raw": before["covered_strict_count"],
            "before_v50_normalized":
                before["covered_strict_normalized"],
            "with_v50_additions_raw": after["covered_strict_count"],
            "with_v50_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note":  "not computed in this build (same as v4-v49): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "RS verdicts via in-generator declarative "
                      "predicates over pyang facts (v3-v5, v23, "
                      "v25, v27, v29, v31, v33, v44, v46, v48 method); every "
                      "batch independently verified by fresh "
                      "checker code (verify_v50_rs.py, "
                      "verify_v50_holdout.py) that re-evaluates "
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
    (CORPUS / "manifest_v50_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v50": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "rs_policy_new": gen_rs}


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
