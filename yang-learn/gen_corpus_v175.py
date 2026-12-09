#!/usr/bin/env python3
"""Corpus v175 generator — DEPTH tranche 172 (RS, Cellular profiles).

Plan: yang-learn/CORPUS_V175_PLAN.md. Corpus v1–v174 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v175/*.jsonl,
corpus/holdout_v175.jsonl, corpus/train_v175_additions.jsonl,
corpus/dev_v175_additions.jsonl, corpus/manifest_v175_addendum.json.

RS method is v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44/v46/v48/v50/v54/
v56/v58/v60/v62/v64/v66/v68/v70/v73/v75/v77/v79/v81/v83/v85/v87/v89/
v91/v94/v96/v99/v101/v103/v105/v107/v109/v111/v113/v115/v117/v119/
v121/v123/v125/v127/v129/v131/v133/v135/v137/v139/v141/v143/v145/v147/
v149/v151/v153/v155/v157/v159/v161/v163/v165/v167/v169/v171/v173's, unchanged:
hand-authored deployment profiles (P615–P620 train, P621/P622
holdout) embedded in the prompt; each rule is a declarative
predicate over Cellular leaves whose base facts come ONLY
from pyang (wide load, via gen_corpus_v4.wide_facts / the v174 classes() table). Source modules
are resolved through the transparent-to-full path index with a
src_modules_any fallback (the v45 _src_for pattern). Profile
verdicts are computed by the in-generator predicates and
re-evaluated independently by verify_v175_rs.py /
verify_v175_holdout.py (fresh code that parses the rule text and
tested value(s) back out of each prompt). Holdout-v175 (P621/P622)
is generated BEFORE the train part and its profile ids never
appear in train/dev (asserted). Every profile targets at least
four DISTINCT leaves (the v23 P32 collision lesson). Supply note
(plan §1): the v174 GO set carries 27 range classes; this tranche
RS-targets 23 of them (the v40 subset pattern — the 4 remaining
range leaves are choice-ancestor interface-number leaves whose
sibling variants are RS-targeted here, and they keep their v174
IV depth only); leaves are reused ACROSS profiles only in the
P620 pair rule (different predicate each time), never within one
profile; disclosed in the plan.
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
PARTS = CORPUS / "parts_v175"
HOLDOUT_FILE = CORPUS / "holdout_v175.jsonl"

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v175_" not in p.name and p.name != "holdout_v175.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v175":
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
    """Holdout profiles P621/P622 never appear in train/dev."""
    for r in records:
        blob = r["prompt"] + r["completion"]
        for pid in ("P621", "P622"):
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


# ------------------------------------------------- v174 paths
# The 23 RS-targeted range leaves (plan §1), transparent paths
# verbatim from the v174 classes() table (re-derived 2026-12-09:
# 29 classes, 27 range / 2 enumeration, matching the v174 §1
# probe counts).
CE = "/native/interface/Cellular"
P_A = CE + "/backup/interface/CEM-ACR"
P_B = CE + "/backup/interface/Loopback"
P_C = CE + "/backup/interface/MFR"
P_D = CE + "/ip/igmp/helper-address/udl/CEM-ACR"
P_G = CE + "/ip/igmp/last-member-query-count"
P_H = CE + "/ip/igmp/last-member-query-interval"
P_I = CE + "/ip/igmp/limit-container/limit"
P_J = CE + "/ip/igmp/mroute-proxy/CEM-ACR"
P_K = CE + "/ip/igmp/mroute-proxy/Loopback"
P_M = CE + "/ip/igmp/proxy-report-interval"
P_N = CE + "/ip/igmp/querier-timeout"
P_O = CE + "/ip/igmp/query-interval"
P_P = CE + "/ip/igmp/query-max-response-time"
P_Q = CE + "/ip/igmp/robustness-variable"
P_R = CE + "/ip/igmp/tcn/query/count"
P_S = CE + "/ip/igmp/tcn/query/interval"
P_T = CE + "/ip/igmp/v3-query-max-response-time"
P_U = CE + "/ip/igmp/version"
P_V = CE + "/ipv6/nd/ra/interval/interval_sec"
P_W = CE + "/ipv6/nd/ra/specific-route/lifetime"
P_X = CE + "/uplink-extension/interface/CEM-ACR"
P_Y = CE + "/uplink-extension/interface/Loopback"
P_AA = CE + "/xconnect/vcid"

A = "The backup interface CEM-ACR"
B = "The backup interface Loopback"
C = "The backup interface MFR"
D = "The igmp helper-address CEM-ACR"
G = "The igmp last-member-query-count"
H = "The igmp last-member-query-interval"
I = "The igmp limit"
J = "The igmp mroute-proxy CEM-ACR"
K = "The igmp mroute-proxy Loopback"
M = "The igmp proxy-report-interval"
N = "The igmp querier-timeout"
O = "The igmp query-interval"
P = "The igmp query-max-response-time"
Q = "The igmp robustness-variable"
R = "The igmp tcn query count"
S = "The igmp tcn query interval"
T = "The igmp v3-query-max-response-time"
U = "The igmp version"
V = "The ipv6 nd ra interval"
W = "The ipv6 nd ra specific-route lifetime"
X = "The uplink-extension interface CEM-ACR"
Y = "The uplink-extension interface Loopback"
AA = "The xconnect vcid"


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


def _rs_profiles175():
    PROFS = []
    def prof(pid, title, rules):
        PROFS.append({"pid": pid, "title": title, "rules": rules})
    prof("P615", "cellular backup standard", [
        _rule("backup interface CEM-ACR must not exceed 200", P_A,
              _capq("P615", 1, A, [0,10,100,199,200,201,250,255,200,150,200,201,5,201,175], 200)),
        _rule("backup interface Loopback must be at least 100", P_B,
              _floorq("P615", 2, B, [0,1,99,100,101,1000,2147483647,100,100,99,100,5000,2,101,500], 100)),
        _rule("backup interface MFR must be a multiple of 5", P_C,
              _multq("P615", 3, C, [0,5,100,1000,10000,1,99,123,1000,5005,5,200,77,65534,900], 5)),
        _rule("igmp last-member-query-count must be exactly 4", P_G,
              _exactq("P615", 4, G, [4,1,4,4,3,4,5,7,4,2,4,6,4,4,1], 4)),
    ])
    prof("P616", "cellular igmp query standard", [
        _rule("igmp last-member-query-interval must not exceed 20000", P_H,
              _capq("P616", 1, H, [100,1000,5000,19999,20000,20001,25000,25500,20000,10000,20000,20001,101,20001,15000], 20000)),
        _rule("igmp query-interval must be at least 100", P_O,
              _floorq("P616", 2, O, [1,10,99,100,101,1000,18000,100,100,99,100,5000,2,101,500], 100)),
        _rule("igmp query-max-response-time must be a multiple of 5", P_P,
              _multq("P616", 3, P, [5,10,15,20,25,1,4,7,10,20,5,15,3,24,25], 5)),
        _rule("igmp robustness-variable must be exactly 2", P_Q,
              _exactq("P616", 4, Q, [2,1,2,2,3,2,4,7,2,5,2,6,2,2,1], 2)),
    ])
    prof("P617", "cellular igmp limit standard", [
        _rule("igmp limit must not exceed 32000", P_I,
              _capq("P617", 1, I, [1,100,1000,31999,32000,32001,50000,64000,32000,16000,32000,32001,2,32001,20000], 32000)),
        _rule("igmp proxy-report-interval must be at least 1000", P_M,
              _floorq("P617", 2, M, [1,100,999,1000,1001,5000,18000,1000,1000,999,1000,8000,2,1001,2000], 1000)),
        _rule("igmp querier-timeout must be a multiple of 10", P_N,
              _multq("P617", 3, N, [60,100,200,300,250,61,99,123,200,270,60,150,77,299,90], 10)),
        _rule("igmp tcn query count must be exactly 5", P_R,
              _exactq("P617", 4, R, [5,1,5,5,4,5,6,10,5,3,5,9,5,5,2], 5)),
    ])
    prof("P618", "cellular igmp tcn and helper standard", [
        _rule("igmp tcn query interval must not exceed 200", P_S,
              _capq("P618", 1, S, [1,10,100,199,200,201,250,255,200,150,200,201,2,201,175], 200)),
        _rule("igmp v3-query-max-response-time must be at least 100", P_T,
              _floorq("P618", 2, T, [1,10,99,100,101,1000,3175,100,100,99,100,2000,2,101,500], 100)),
        _rule("igmp version must be exactly 3", P_U,
              _exactq("P618", 3, U, [3,1,3,3,2,3,1,3,3,2,3,1,3,3,2], 3)),
        _rule("igmp helper-address CEM-ACR must be a multiple of 5", P_D,
              _multq("P618", 4, D, [0,5,100,200,250,1,99,123,100,205,5,50,77,254,90], 5)),
    ])
    prof("P619", "cellular ipv6 and xconnect standard", [
        _rule("ipv6 nd ra interval must not exceed 3600", P_V,
              _capq("P619", 1, V, [4,100,1000,3599,3600,3601,5000,65535,3600,1800,3600,3601,10,3601,2700], 3600)),
        _rule("ipv6 nd ra specific-route lifetime must be at least 1000", P_W,
              _floorq("P619", 2, W, [0,100,999,1000,1001,5000,4294967295,1000,1000,999,1000,10000,2,1001,2000], 1000)),
        _rule("xconnect vcid must be a multiple of 1000", P_AA,
              _multq("P619", 3, AA, [1000,2000,5000,32000,64000,1,999,1500,30000,12300,1000,7000,2500,63999,9000], 1000)),
        _rule("uplink-extension interface CEM-ACR must be exactly 100", P_X,
              _exactq("P619", 4, X, [100,0,100,100,99,100,101,255,100,50,100,200,100,100,1], 100)),
    ])
    prof("P620", "cellular relation standard", [
        _rule("igmp query-interval must be below igmp proxy-report-interval", [P_O, P_M],
              _pairq("P620", 1, O, M, [(10,40),(30,120),(5,10),(60,40),(20,20),(1,2),(100,200),(45,44),(15,30),(90,120),(25,25),(8,9),(50,100),(33,32),(12,60)])),
        _rule("igmp mroute-proxy Loopback must be a multiple of 10", P_K,
              _multq("P620", 2, K, [0,10,100,1000,10000,1,99,123,1000,5000,10,200,77,65534,900], 10)),
        _rule("uplink-extension interface Loopback must be at least 500", P_Y,
              _floorq("P620", 3, Y, [0,100,499,500,501,5000,2147483647,500,500,499,500,10000,2,501,2000], 500)),
        _rule("igmp mroute-proxy CEM-ACR must be exactly 50", P_J,
              _exactq("P620", 4, J, [50,0,50,50,49,50,51,255,50,25,50,100,50,50,1], 50)),
    ])
    return PROFS


def _rs_profiles_holdout():
    PROFS = []
    def prof(pid, title, rules):
        PROFS.append({"pid": pid, "title": title, "rules": rules})
    prof("P621", "cellular holdout standard", [
        _rule("igmp last-member-query-interval must be a multiple of 100", P_H,
              _multq("P621", 1, H, [100,200,1000,10000,25500,101,150,999,5000,2500,100,300,102,25499,1000], 100)),
        _rule("igmp robustness-variable must be at least 3", P_Q,
              _floorq("P621", 2, Q, [1,2,3,4,7,3,3,2,3,5,1,4,3,6,3], 3)),
        _rule("igmp limit must be a multiple of 1000", P_I,
              _multq("P621", 3, I, [1000,2000,5000,32000,64000,1,999,1500,30000,12300,1000,7000,2500,63999,9000], 1000)),
        _rule("ipv6 nd ra interval must be exactly 600", P_V,
              _exactq("P621", 4, V, [600,4,600,600,599,600,601,65535,600,300,600,1200,600,600,5], 600)),
    ])
    prof("P622", "cellular holdout relation standard", [
        _rule("igmp query-max-response-time must be below igmp query-interval", [P_P, P_O],
              _pairq("P622", 1, P, O, [(1,5),(2,10),(5,5),(10,4),(3,20),(1,2),(20,200),(15,14),(5,30),(9,120),(25,25),(8,9),(10,100),(13,12),(2,60)])),
        _rule("ipv6 nd ra specific-route lifetime must be a multiple of 1000", P_W,
              _multq("P622", 2, W, [1000,2000,5000,32000,64000,1,999,1500,30000,12300,1000,7000,2500,63999,9000], 1000)),
        _rule("xconnect vcid must not exceed 1000000000", P_AA,
              _capq("P622", 3, AA, [1,100,1000,999999999,1000000000,1000000001,2000000000,4294967295,1000000000,500000000,1000000000,1000000001,2,1000000001,750000000], 1000000000)),
        _rule("igmp querier-timeout must be at least 120", P_N,
              _floorq("P622", 4, N, [60,100,119,120,121,200,300,120,120,119,120,250,61,121,150], 120)),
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
    if not batch_guard("rs_cell", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = _rs_records(_rs_profiles175(), "V175-RS", "rs175",
                          "template_instance_v175", facts, revs)
    records, n_dedup = dedupe(records, all_prompts(
        exclude=PARTS / "rs_cell.jsonl"))
    assert_train_clean(records, "rs_cell")
    assign_splits(records, quota=24)
    write_part("rs_cell", records)
    return report("rs_cell", {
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
    out = _rs_records(_rs_profiles_holdout(), "V175-HRS", "hrs175",
                      "template_instance_v175_holdout", facts, revs)
    for r in out:
        r["split"] = "held_out_v175"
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
PART_NAMES = ("rs_cell",)


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v175 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v175]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v175 parts")
    train_add = sorted((r for r in all_v175 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v175 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v175_additions.jsonl", train_add),
                        ("dev_v175_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/home/hatch/workspace/goals/small-ai-model-for-networking/hidden_files/v175cov/{out_name}")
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
    # v92 added no files (probe-stopped tranche); v93-v174 follow
    for n in range(93, 175):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before175.json")
    after = coverage(base_files + [CORPUS / "train_v175_additions.jsonl",
                                   CORPUS / "dev_v175_additions.jsonl"],
                     "after175.json")
    addendum = {
        "corpus":  "v175 additions (tranche 172, DEPTH, RS, "
                   "Cellular profiles P615-P620 only; "
                   "train/dev only; benchmark v1, corpora v1-v174 "
                   "and holdouts v3-v174 frozen, untouched; no new "
                   "combined file — the v3 combined train remains "
                   "the checkpoint)",
        "generator": "gen_corpus_v175.py",
        "plan": "yang-learn/CORPUS_V175_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V175_LOG.md",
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
        "held_out_v175": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v175.jsonl",
            "overlap":  "zero prompts shared with any v1-v175 "
                        "train/dev file, holdout-v3..v174 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v175_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68248,
            "before_v175_raw": before["covered_strict_count"],
            "before_v175_normalized":
                before["covered_strict_normalized"],
            "with_v175_additions_raw": after["covered_strict_count"],
            "with_v175_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note":  "not computed in this build (same as v4-v174): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "RS verdicts via in-generator declarative "
                      "predicates over pyang facts (v3-v5, v23, "
                      "v25, v27, v29, v31, v33, v44, v46, v62, v64, "
                      "v66, v68, v70, v73, v75, v77, v79, v81, v83, v85, v87, v89, v91, v94, v96, v99, v101, v103, v105, v107, v109, v111, v113, v115, v117, v119, v121, v123, v125, v127, v129, v131, v133, v135, v137, v139, v141, v143, v145, v147, v149, v151, v153, v155, v157, v159, v161, v163, v165, v167, v169, v171 method); every batch independently "
                      "verified by fresh checker code "
                      "(verify_v175_rs.py, verify_v175_holdout.py) "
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
            "(v97; repeated in v108/v118/v128/v138/v148/v158/v168), and the 12 NO-GO "
            "Cellular classes of the v174 probe were "
            "excluded at plan time. Extending the library requires "
            "re-validating all prior verdicts and was NOT done.",
            "VRF_DEF_MUST: static routes under ip/route/vrf "
            "require a full /native/vrf definition subtree to "
            "satisfy a cross-tree must; VRF route variants remain "
            "out of IV/SR/TE scope.",
            "NO_RENDERER: no deterministic CLI renderer exists "
            "for the new families, so PV was skipped for them."]}
    (CORPUS / "manifest_v175_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v175": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "rs_cell": gen_rs}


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
