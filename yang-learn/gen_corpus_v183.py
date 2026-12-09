#!/usr/bin/env python3
"""Corpus v183 generator — DEPTH tranche 180 (RS, ip-under-Dialer profiles).

Plan: yang-learn/CORPUS_V183_PLAN.md. Corpus v1–v182 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v183/*.jsonl,
corpus/holdout_v183.jsonl, corpus/train_v183_additions.jsonl,
corpus/dev_v183_additions.jsonl, corpus/manifest_v183_addendum.json.

RS method is v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44/v46/v62/
v64/v66/v68/v70/v73/v75/v77/v79/v81/v83/v85/v87/v89/v91/v94/v96/
v99/v101/v103/v105/v107/v109/v111/v113/v115/v117/v119/v121/v123/v125/v127/v129/v131/v133/v135/v137/v139/v141/v143/v145/v147/v149/v151/v153/v155/v157/v159/v161/v163/v165/v167/v169/v171/v173/v175/v177/v179/v181's, unchanged:
hand-authored deployment profiles (P647–P652 train, P653/P654
holdout) embedded in the prompt; each rule is a declarative
predicate over ip-under-Dialer leaves whose base facts come ONLY
from pyang (wide load, via gen_corpus_v4.wide_facts / the v182 classes() table). Source modules
are resolved through the transparent-to-full path index with a
src_modules_any fallback (the v45 _src_for pattern). Profile
verdicts are computed by the in-generator predicates and
re-evaluated independently by verify_v183_rs.py /
verify_v183_holdout.py (fresh code that parses the rule text and
tested value(s) back out of each prompt). Holdout-v183 (P653/P654)
is generated BEFORE the train part and its profile ids never
appear in train/dev (asserted). Every profile targets at least
four DISTINCT leaves (the v23 P32 collision lesson). Supply note
(plan §1): the v182 GO set carries 17 range classes, so the 24
train rules touch 25 leaf-slots over the 17 distinct leaves with
cross-profile reuse under different predicates (the v179
precedent); disclosed in the plan.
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
PARTS = CORPUS / "parts_v183"
HOLDOUT_FILE = CORPUS / "holdout_v183.jsonl"

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v183_" not in p.name and p.name != "holdout_v183.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v183":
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
    """Holdout profiles P653/P654 never appear in train/dev."""
    for r in records:
        blob = r["prompt"] + r["completion"]
        for pid in ("P653", "P654"):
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


# ------------------------------------------------- v182 paths
# The 17 RS-targeted range leaves (plan §1), transparent paths
# verbatim from the v182 classes() table (re-verified 2026-12-09).
BASE = "/native/interface/Dialer/ip/router-ospf/ospf"
P_A = BASE + "/authentication-key/auth-type"
P_B = BASE + "/cost"
P_C = BASE + "/dead-interval"
P_D = BASE + "/hello-interval"
P_E = BASE + "/priority"
P_F = BASE + "/retransmit-interval"
P_G = BASE + "/transmit-delay"
P_H = BASE + "/resync-timeout"
P_I = BASE + "/delay/normalize/interval"
P_J = BASE + "/delay/normalize/offset"
P_K = BASE + "/packet-size"
P_L = BASE + "/ttl-security/hops"
P_M = BASE + "/message-digest-key/id"
P_N = BASE + "/message-digest-key/md5/auth-type"
P_O = BASE + "/multi-area/multi-area-id-cost/cost"
P_P = BASE + "/multi-area/multi-area-id-delay/delay/normalize/interval"
P_Q = BASE + "/multi-area/multi-area-id-delay/delay/normalize/offset"

A = "The ospf authentication type"
B = "The ospf cost"
C = "The ospf dead-interval"
D = "The ospf hello-interval"
E = "The ospf priority"
F = "The ospf retransmit-interval"
G = "The ospf transmit-delay"
H = "The ospf resync-timeout"
I = "The ospf delay-normalize interval"
J = "The ospf delay-normalize offset"
K = "The ospf packet-size"
L = "The ospf ttl-security hops"
M = "The ospf message-digest-key id"
N = "The ospf message-digest-key md5 authentication type"
O = "The ospf multi-area cost"
Pp = "The ospf multi-area delay-normalize interval"
Q = "The ospf multi-area delay-normalize offset"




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


def _rs_profiles183():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P647", "ospf basic standard", [
        _rule("ospf authentication type must not exceed 5", P_A,
              _capq("P647", 1, A, [0,1,2,4,5,6,7,5,5,6,5,3,0,6,4], 5)),
        _rule("ospf cost must be at least 100", P_B,
              _floorq("P647", 2, B, [1,10,99,100,101,1000,65535,100,100,99,100,5000,2,101,500], 100)),
        _rule("ospf dead-interval must be a multiple of 10", P_C,
              _multq("P647", 3, C, [10,100,1000,10000,65530,1,99,123,1000,5000,10,200,77,65534,900], 10)),
        _rule("ospf hello-interval must be exactly 1000", P_D,
              _exactq("P647", 4, D, [1000,1,1000,1000,999,1000,1001,65535,1000,500,1000,2000,1000,1000,2], 1000)),
    ])
    prof("P648", "ospf timers and priority standard", [
        _rule("ospf priority must not exceed 200", P_E,
              _capq("P648", 1, E, [0,10,100,199,200,201,250,255,200,150,200,201,5,201,175], 200)),
        _rule("ospf retransmit-interval must be at least 100", P_F,
              _floorq("P648", 2, F, [1,10,99,100,101,1000,65535,100,100,99,100,5000,2,101,500], 100)),
        _rule("ospf transmit-delay must be a multiple of 5", P_G,
              _multq("P648", 3, G, [5,100,1000,10000,65535,1,99,123,1000,5005,5,200,77,65534,900], 5)),
        _rule("ospf resync-timeout must be exactly 5000", P_H,
              _exactq("P648", 4, H, [5000,1,5000,5000,4999,5000,5001,65535,5000,2500,5000,10000,5000,5000,2], 5000)),
    ])
    prof("P649", "ospf delay and packet standard", [
        _rule("ospf delay-normalize interval must not exceed 10000000", P_I,
              _capq("P649", 1, I, [1,100,1000,9999999,10000000,10000001,12000000,16777215,10000000,5000000,10000000,10000001,10,10000001,7500000], 10000000)),
        _rule("ospf delay-normalize offset must be at least 1000", P_J,
              _floorq("P649", 2, J, [0,100,999,1000,1001,5000,16777215,1000,1000,999,1000,10000,2,1001,2000], 1000)),
        _rule("ospf packet-size must be a multiple of 8", P_K,
              _multq("P649", 3, K, [576,1000,2000,5000,10000,577,999,1234,8000,9992,576,1600,624,9999,9000], 8)),
        _rule("ospf ttl-security hops must be exactly 100", P_L,
              _exactq("P649", 4, L, [100,1,100,100,99,100,101,254,100,50,100,200,100,100,2], 100)),
    ])
    prof("P650", "ospf digest standard", [
        _rule("ospf message-digest-key id must not exceed 200", P_M,
              _capq("P650", 1, M, [1,10,100,199,200,201,250,255,200,150,200,201,5,201,175], 200)),
        _rule("ospf message-digest-key md5 authentication type must be at least 2", P_N,
              _floorq("P650", 2, N, [0,1,2,3,2,4,7,2,2,1,2,5,0,3,2], 2)),
        _rule("ospf multi-area cost must be a multiple of 10", P_O,
              _multq("P650", 3, O, [10,100,1000,10000,65530,1,99,123,1000,5000,10,200,77,65534,900], 10)),
        _rule("ospf multi-area delay-normalize interval must be exactly 1000000", P_P,
              _exactq("P650", 4, Pp, [1000000,1,1000000,1000000,999999,1000000,1000001,16777215,1000000,500000,1000000,2000000,1000000,1000000,2], 1000000)),
    ])
    prof("P651", "ospf multi-area standard", [
        _rule("ospf multi-area delay-normalize offset must not exceed 10000000", P_Q,
              _capq("P651", 1, Q, [0,100,1000,9999999,10000000,10000001,12000000,16777215,10000000,5000000,10000000,10000001,10,10000001,7500000], 10000000)),
        _rule("ospf cost must not exceed 10000", P_B,
              _capq("P651", 2, B, [1,100,1000,9999,10000,10001,20000,65535,10000,5000,10000,10001,10,10001,7500], 10000)),
        _rule("ospf priority must be a multiple of 5", P_E,
              _multq("P651", 3, E, [0,5,100,200,250,1,99,123,200,205,5,150,77,254,90], 5)),
        _rule("ospf delay-normalize interval must be at least 1000", P_I,
              _floorq("P651", 4, I, [1,100,999,1000,1001,5000,16777215,1000,1000,999,1000,10000,2,1001,2000], 1000)),
    ])
    prof("P652", "ospf relation standard", [
        _rule("ospf dead-interval must be below ospf hello-interval", [P_C, P_D],
              _pairq("P652", 1, C, D, [(10,100),(100,200),(50,50),(200,100),(1,2),(60000,65535),(30,250),(120,119),(5,10),(99,100),(200,200),(1,65535),(150,151),(80,79),(2,255)])),
        _rule("ospf packet-size must be at least 1000", P_K,
              _floorq("P652", 2, K, [576,600,999,1000,1001,5000,10000,1000,1000,999,1000,5000,577,1001,2000], 1000)),
        _rule("ospf message-digest-key id must be a multiple of 10", P_M,
              _multq("P652", 3, M, [10,20,100,200,250,1,99,123,200,240,10,150,77,255,90], 10)),
        _rule("ospf authentication type must be exactly 3", P_A,
              _exactq("P652", 4, A, [3,0,3,3,2,3,4,7,3,1,3,5,3,3,0], 3)),
    ])
    return P


def _rs_profiles_holdout():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P653", "ospf holdout standard", [
        _rule("ospf cost must be a multiple of 1000", P_B,
              _multq("P653", 1, B, [1000,2000,5000,10000,60000,1,999,1500,20000,12300,1000,7000,2500,65000,9000], 1000)),
        _rule("ospf priority must be at least 50", P_E,
              _floorq("P653", 2, E, [0,10,49,50,51,100,255,50,50,49,50,200,1,51,75], 50)),
        _rule("ospf delay-normalize interval must be a multiple of 1000", P_I,
              _multq("P653", 3, I, [1000,2000,5000,32000,64000,1,999,1500,30000,12300,1000,7000,2500,63999,9000], 1000)),
        _rule("ospf ttl-security hops must not exceed 200", P_L,
              _capq("P653", 4, L, [1,10,100,199,200,201,250,254,200,150,200,201,5,201,175], 200)),
    ])
    prof("P654", "ospf holdout relation standard", [
        _rule("ospf retransmit-interval must be below ospf transmit-delay", [P_F, P_G],
              _pairq("P654", 1, F, G, [(1,5),(2,10),(5,5),(10,4),(3,20),(1,2),(20,200),(15,14),(5,30),(9,120),(25,25),(8,9),(10,100),(13,12),(2,60)])),
        _rule("ospf packet-size must be exactly 1500", P_K,
              _exactq("P654", 2, K, [1500,576,1500,1500,1499,1500,1501,10000,1500,1000,1500,2000,1500,1500,577], 1500)),
        _rule("ospf hello-interval must not exceed 10000", P_D,
              _capq("P654", 3, D, [1,100,1000,9999,10000,10001,20000,65535,10000,5000,10000,10001,10,10001,7500], 10000)),
        _rule("ospf message-digest-key md5 authentication type must be exactly 5", P_N,
              _exactq("P654", 4, N, [5,0,5,5,4,5,6,7,5,1,5,2,5,5,0], 5)),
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
    if not batch_guard("rs_dialerip", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = _rs_records(_rs_profiles183(), "V183-RS", "rs183",
                          "template_instance_v183", facts, revs)
    records, n_dedup = dedupe(records, all_prompts(
        exclude=PARTS / "rs_dialerip.jsonl"))
    assert_train_clean(records, "rs_dialerip")
    assign_splits(records, quota=24)
    write_part("rs_dialerip", records)
    return report("rs_dialerip", {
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
    out = _rs_records(_rs_profiles_holdout(), "V183-HRS", "hrs183",
                      "template_instance_v183_holdout", facts, revs)
    for r in out:
        r["split"] = "held_out_v183"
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
PART_NAMES = ("rs_dialerip",)


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v183 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v183]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v183 parts")
    train_add = sorted((r for r in all_v183 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v183 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v183_additions.jsonl", train_add),
                        ("dev_v183_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/home/hatch/workspace/goals/small-ai-model-for-networking/hidden_files/v183cov/{out_name}")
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
    # v92 added no files (probe-stopped tranche); v93-v182 follow
    for n in range(93, 183):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before183.json")
    after = coverage(base_files + [CORPUS / "train_v183_additions.jsonl",
                                   CORPUS / "dev_v183_additions.jsonl"],
                     "after183.json")
    addendum = {
        "corpus":  "v183 additions (tranche 180, DEPTH, RS, "
                   "ip-under-Dialer profiles P647-P652 only; "
                   "train/dev only; benchmark v1, corpora v1-v182 "
                   "and holdouts v3-v182 frozen, untouched; no new "
                   "combined file — the v3 combined train remains "
                   "the checkpoint)",
        "generator": "gen_corpus_v183.py",
        "plan": "yang-learn/CORPUS_V183_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V183_LOG.md",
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
        "held_out_v183": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v183.jsonl",
            "overlap":  "zero prompts shared with any v1-v183 "
                        "train/dev file, holdout-v3..v182 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v183_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68248,
            "before_v183_raw": before["covered_strict_count"],
            "before_v183_normalized":
                before["covered_strict_normalized"],
            "with_v183_additions_raw": after["covered_strict_count"],
            "with_v183_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note":  "not computed in this build (same as v4-v180): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "RS verdicts via in-generator declarative "
                      "predicates over pyang facts (v3-v5, v23, "
                      "v25, v27, v29, v31, v33, v44, v46, v62, v64, "
                      "v66, v68, v70, v73, v75, v77, v79, v81, v83, v85, v87, v89, v91, v94, v96, v99, v101, v103, v105, v107, v109, v111, v113, v115, v117, v119, v121, v123, v125, v127, v129, v131, v133, v135, v137, v139, v141, v143, v145, v147, v149, v151, v153, v155, v157, v159, v161, v163, v165, v167, v169, v171, v173, v175, v177, v179, v181 method); every batch independently "
                      "verified by fresh checker code "
                      "(verify_v183_rs.py, verify_v183_holdout.py) "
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
            "Cisco-IOS-XE-track (v78), and the three direct radius-server leaves fail as plain members of their own container (v80), and the five snmp pimstdmib period leaves fail on the Cisco-IOS-XE-multicast:pimstdmib member (v84), and all 19 buffers candidates fail (v86), and the four mac classes and two system mmode classes fail (v88), and the 83 smaller-subtree classes fail (v90), and the whole /native/ip + /native/ipv6 trees fail (v92), and the 20 NO-GO Dialer classes of the v178 probe fail, and the four ospfv3 multi-area-id-cost classes reject leaf-omitted SR/TE states (v95/v106/v116/v126/v136/v146/v156/v180/v182). Extending the library requires "
            "re-validating all prior verdicts and was NOT done.",
            "VRF_DEF_MUST: static routes under ip/route/vrf "
            "require a full /native/vrf definition subtree to "
            "satisfy a cross-tree must; VRF route variants remain "
            "out of IV/SR/TE scope.",
            "NO_RENDERER: no deterministic CLI renderer exists "
            "for the new families, so PV was skipped for them."]}
    (CORPUS / "manifest_v183_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v183": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "rs_dialerip": gen_rs}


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
