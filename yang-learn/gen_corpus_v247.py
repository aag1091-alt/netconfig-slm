#!/usr/bin/env python3
"""Corpus v247 generator — DEPTH tranche 244 (RS, Serial profiles).

Plan: yang-learn/CORPUS_V247_PLAN.md. Corpus v1–v246 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v247/*.jsonl,
corpus/holdout_v247.jsonl, corpus/train_v247_additions.jsonl,
corpus/dev_v247_additions.jsonl, corpus/manifest_v247_addendum.json.

RS method is v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44/v46/v48/v50/v54/v56/v58/v60/v62/v64/v66/v68/v70/v73/v75/v77/v79/v81/v83/v85/v87/v89/v91/v94/v96/v99/v101/v103/v105/v107/v109/v111/v113/v115/v117/v119/v121/v123/v125/v127/v129/v131/v133/v135/v137/v139/v141/v143/v145/v147/v149/v151/v153/v155/v157/v159/v161/v163/v165/v167/v169/v171/v173/v175/v177/v179/v181/v183/v185/v187/v189/v191/v195/v197/v199/v201/v203/v205/v207/v209/v211/v213/v215/v217/v219/v221/v223/v225/v227/v229/v232/v234/v237/v239/v241/v243/v245's, unchanged:
hand-authored deployment profiles (P895–P900 train, P901/P902
holdout) embedded in the prompt; each rule is a declarative
predicate over Serial leaves whose base facts come ONLY
from pyang (wide load, via gen_corpus_v4.wide_facts / the v246 classes() table). Source modules
are resolved through the transparent-to-full path index with a
src_modules_any fallback (the v45 _src_for pattern). Profile
verdicts are computed by the in-generator predicates and
re-evaluated independently by verify_v247_rs.py /
verify_v247_holdout.py (fresh code that parses the rule text and
tested value(s) back out of each prompt). Holdout-v247 (P901/P902)
is generated BEFORE the train part and its profile ids never
appear in train/dev (asserted). Every profile targets at least
four DISTINCT leaves (the v23 P32 collision lesson). Supply note
(plan §1): the v246 GO set carries 26 range classes, so the 24
train rules use 24 distinct leaves (of 26) with no reuse
anywhere in train; the other 2 range leaves keep their
v246 IV/SR/TE depth only; disclosed in the plan.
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
PARTS = CORPUS / "parts_v247"
HOLDOUT_FILE = CORPUS / "holdout_v247.jsonl"

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v247_" not in p.name and p.name != "holdout_v247.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v247":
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
    """Holdout profiles P901/P902 never appear in train/dev."""
    for r in records:
        blob = r["prompt"] + r["completion"]
        for pid in ("P901", "P902"):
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


# ------------------------------------------------- v246 paths
# The 24 RS-targeted train rule leaves (plan §1), transparent paths
# verbatim from the v246 classes() table (re-derived 2026-12-12:
# 28 classes, 26 range / 2 enumeration, matching the v246 probe
# counts; the other 2 range leaves keep their v246 IV/SR/TE depth
# only, disclosed in the plan).
BASE = "/native/interface/Serial"
P_A = BASE + "/backup/interface/CEM-ACR"
P_B = BASE + "/backup/interface/Loopback"
P_C = BASE + "/backup/interface/MFR"
P_D = BASE + "/ip/router-ospf/ospf/authentication-key/auth-type"
P_E = BASE + "/ip/router-ospf/ospf/cost"
P_F = BASE + "/ip/router-ospf/ospf/dead-interval"
P_G = BASE + "/ip/router-ospf/ospf/delay/normalize/interval"
P_H = BASE + "/ip/router-ospf/ospf/delay/normalize/offset"
P_I = BASE + "/ip/router-ospf/ospf/hello-interval"
P_J = BASE + "/ip/router-ospf/ospf/message-digest-key/id"
P_K = BASE + "/ip/router-ospf/ospf/message-digest-key/md5/auth-type"
P_L = BASE + "/ip/router-ospf/ospf/multi-area/multi-area-id-cost/cost"
P_M = BASE + "/ip/router-ospf/ospf/multi-area/multi-area-id-delay/delay/normalize/interval"
P_N = BASE + "/ip/router-ospf/ospf/multi-area/multi-area-id-delay/delay/normalize/offset"
P_O = BASE + "/ip/router-ospf/ospf/packet-size"
P_P = BASE + "/ip/router-ospf/ospf/priority"
P_Q = BASE + "/ip/router-ospf/ospf/resync-timeout"
P_R = BASE + "/ip/router-ospf/ospf/retransmit-interval"
P_S = BASE + "/ip/router-ospf/ospf/transmit-delay"
P_T = BASE + "/ip/router-ospf/ospf/ttl-security/hops"
P_U = BASE + "/ipv6/nd/ra/interval/interval_sec"
P_V = BASE + "/ipv6/nd/ra/specific-route/lifetime"
P_W = BASE + "/uplink-extension/interface/CEM-ACR"
P_X = BASE + "/uplink-extension/interface/Loopback"

A = "The backup interface CEM-ACR"
B = "The backup interface Loopback"
C = "The backup interface MFR"
D = "The ospf authentication-key auth-type"
E = "The ospf cost"
F = "The ospf dead-interval"
G = "The ospf delay normalize interval"
H = "The ospf delay normalize offset"
I = "The ospf hello-interval"
J = "The ospf message-digest-key id"
K = "The ospf message-digest-key md5 auth-type"
L = "The ospf multi-area cost"
M = "The ospf multi-area delay interval"
N = "The ospf multi-area delay offset"
O = "The ospf packet-size"
Pp = "The ospf priority"
Q = "The ospf resync-timeout"
R = "The ospf retransmit-interval"
S = "The ospf transmit-delay"
T = "The ospf ttl-security hops"
U = "The ipv6 nd ra interval"
V = "The ipv6 nd ra specific-route lifetime"
W = "The uplink-extension interface CEM-ACR"
X = "The uplink-extension interface Loopback"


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


def _rs_profiles247():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P895", "backup and ospf auth standard", [
        _rule("backup interface CEM-ACR must not exceed 200", P_A,
              _capq("P895", 1, A, [0,199,200,201,255,200,100,254,201,1,200,202,255,227,199], 200)),
        _rule("backup interface Loopback must be at least 1000", P_B,
              _floorq("P895", 2, B, [0,999,1000,1001,2147483647,1000,500,999,1002,1,1000,2147483646,999,1073742323,1000], 1000)),
        _rule("ospf authentication-key auth-type must be a multiple of 2", P_D,
              _multq("P895", 3, D, [0,1,2,7,4,5,6,3,1,7,5,3,1,7,5], 2)),
        _rule("ospf cost must be exactly 100", P_E,
              _exactq("P895", 4, E, [100,1,100,65535,99,100,101,2,100,65534,102,100,1,100,98], 100)),
    ])
    prof("P896", "ospf timers standard", [
        _rule("ospf dead-interval must not exceed 40", P_F,
              _capq("P896", 1, F, [1,39,40,41,65535,40,20,65534,41,2,40,42,65535,100,39], 40)),
        _rule("ospf delay normalize interval must be at least 1000000", P_G,
              _floorq("P896", 2, G, [1,999999,1000000,1000001,16777215,1000000,500000,999999,1000002,2,1000000,16777214,999999,8388608,1000000], 1000000)),
        _rule("ospf delay normalize offset must be a multiple of 1000000", P_H,
              _multq("P896", 3, H, [0,1,1000000,999999,2000000,1000001,3000000,1999999,4000000,16777215,5000000,999998,6000000,1000002,7000000], 1000000)),
        _rule("ospf hello-interval must be exactly 10", P_I,
              _exactq("P896", 4, I, [10,1,10,65535,9,10,11,2,10,65534,12,10,1,10,8], 10)),
    ])
    prof("P897", "ospf digest and delay standard", [
        _rule("ospf message-digest-key id must not exceed 200", P_J,
              _capq("P897", 1, J, [1,199,200,201,255,200,100,254,201,2,200,202,255,227,199], 200)),
        _rule("ospf message-digest-key md5 auth-type must be at least 2", P_K,
              _floorq("P897", 2, K, [0,1,2,3,7,2,1,1,4,0,2,6,1,5,2], 2)),
        _rule("ospf multi-area cost must be a multiple of 1000", P_L,
              _multq("P897", 3, L, [1000,1,2000,999,3000,1001,4000,1999,5000,65535,6000,1002,7000,65534,8000], 1000)),
        _rule("ospf multi-area delay interval must be exactly 1000000", P_M,
              _exactq("P897", 4, M, [1000000,1,1000000,16777215,999999,1000000,1000001,2,1000000,16777214,1000002,1000000,1,1000000,999998], 1000000)),
    ])
    prof("P898", "ospf multi-area and packet standard", [
        _rule("ospf multi-area delay offset must not exceed 8388607", P_N,
              _capq("P898", 1, N, [0,8388606,8388607,8388608,16777215,8388607,4000000,16777214,8388608,1,8388607,8388609,16777215,10000000,8388606], 8388607)),
        _rule("ospf packet-size must be at least 1500", P_O,
              _floorq("P898", 2, O, [576,1499,1500,1501,10000,1500,1000,1499,1502,577,1500,9999,1499,5288,1500], 1500)),
        _rule("ospf priority must be a multiple of 10", P_P,
              _multq("P898", 3, Pp, [0,1,10,9,20,255,30,19,40,254,50,11,60,2,70], 10)),
        _rule("ospf resync-timeout must be exactly 30", P_Q,
              _exactq("P898", 4, Q, [30,1,30,65535,29,30,31,2,30,65534,32,30,1,30,28], 30)),
    ])
    prof("P899", "ospf retransmit and ttl standard", [
        _rule("ospf retransmit-interval must not exceed 5", P_R,
              _capq("P899", 1, R, [1,4,5,6,65535,5,3,65534,6,2,5,7,65535,100,4], 5)),
        _rule("ospf transmit-delay must be at least 5", P_S,
              _floorq("P899", 2, S, [1,4,5,6,65535,5,3,4,7,2,5,65534,4,100,5], 5)),
        _rule("ospf ttl-security hops must be a multiple of 10", P_T,
              _multq("P899", 3, T, [10,1,20,9,30,254,40,19,50,253,60,11,70,2,80], 10)),
        _rule("ipv6 nd ra interval must be exactly 600", P_U,
              _exactq("P899", 4, U, [600,4,600,65535,599,600,601,5,600,65534,602,600,4,600,598], 600)),
    ])
    prof("P900", "ipv6 and uplink standard", [
        _rule("ipv6 nd ra specific-route lifetime must not exceed 86400", P_V,
              _capq("P900", 1, V, [0,86399,86400,86401,4294967295,86400,43200,4294967294,86401,1,86400,86402,4294967295,100000,86399], 86400)),
        _rule("uplink-extension interface CEM-ACR must be at least 50", P_W,
              _floorq("P900", 2, W, [0,49,50,51,255,50,25,49,52,1,50,254,49,152,50], 50)),
        _rule("uplink-extension interface Loopback must be a multiple of 1000000", P_X,
              _multq("P900", 3, X, [0,1,1000000,999999,2000000,1000001,3000000,1999999,4000000,2147483647,5000000,999998,6000000,1000002,7000000], 1000000)),
        _rule("backup interface MFR must be exactly 100000", P_C,
              _exactq("P900", 4, C, [100000,0,100000,2147483647,99999,100000,100001,1,100000,2147483646,100002,100000,0,100000,99998], 100000)),
    ])
    return P


def _rs_profiles_holdout():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P901", "holdout standard", [
        _rule("backup interface CEM-ACR must be at least 50", P_A,
              _floorq("P901", 1, A, [0,49,50,51,255,50,25,49,52,1,50,254,49,152,50], 50)),
        _rule("ospf cost must not exceed 10000", P_E,
              _capq("P901", 2, E, [1,9999,10000,10001,65535,10000,5000,65534,10001,2,10000,10002,65535,20000,9999], 10000)),
        _rule("ospf hello-interval must be a multiple of 10", P_I,
              _multq("P901", 3, I, [10,1,20,9,30,65535,40,19,50,65534,60,11,70,2,80], 10)),
        _rule("ospf packet-size must be exactly 1500", P_O,
              _exactq("P901", 4, O, [1500,576,1500,10000,1499,1500,1501,577,1500,9999,1502,1500,576,1500,1498], 1500)),
    ])
    prof("P902", "holdout second standard", [
        _rule("ipv6 nd ra interval must not exceed 3600", P_U,
              _capq("P902", 1, U, [4,3599,3600,3601,65535,3600,1800,65534,3601,5,3600,3602,65535,10000,3599], 3600)),
        _rule("ipv6 nd ra specific-route lifetime must be at least 1000", P_V,
              _floorq("P902", 2, V, [0,999,1000,1001,4294967295,1000,500,999,1002,1,1000,4294967294,999,2147483647,1000], 1000)),
        _rule("ospf priority must be exactly 100", P_P,
              _exactq("P902", 3, Pp, [100,0,100,255,99,100,101,1,100,254,102,100,0,100,98], 100)),
        _rule("uplink-extension interface Loopback must not exceed 1000000", P_X,
              _capq("P902", 4, X, [0,999999,1000000,1000001,2147483647,1000000,500000,2147483646,1000001,1,1000000,1000002,2147483647,1074241823,999999], 1000000)),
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
    if not batch_guard("rs_serial", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = _rs_records(_rs_profiles247(), "V247-RS", "rs247",
                          "template_instance_v247", facts, revs)
    records, n_dedup = dedupe(records, all_prompts(
        exclude=PARTS / "rs_serial.jsonl"))
    assert_train_clean(records, "rs_serial")
    assign_splits(records, quota=24)
    write_part("rs_serial", records)
    return report("rs_serial", {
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
    out = _rs_records(_rs_profiles_holdout(), "V247-HRS", "hrs247",
                      "template_instance_v247_holdout", facts, revs)
    for r in out:
        r["split"] = "held_out_v247"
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
PART_NAMES = ("rs_serial",)


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v247 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v247]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v247 parts")
    train_add = sorted((r for r in all_v247 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v247 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v247_additions.jsonl", train_add),
                        ("dev_v247_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/home/hatch/workspace/goals/small-ai-model-for-networking/hidden_files/v247cov/{out_name}")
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
    # v235 added no files (probe-stopped tranche); v236-v246 follow
    for n in range(93, 235):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    for n in range(236, 247):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before247.json")
    after = coverage(base_files + [CORPUS / "train_v247_additions.jsonl",
                                   CORPUS / "dev_v247_additions.jsonl"],
                     "after247.json")
    addendum = {
        "corpus":  "v247 additions (tranche 244, DEPTH, RS, "
                   "Serial profiles P895-P900 only; "
                   "train/dev only; benchmark v1, corpora v1-v246 "
                   "and holdouts v3-v246 frozen, untouched; no new "
                   "combined file — the v3 combined train remains "
                   "the checkpoint)",
        "generator": "gen_corpus_v247.py",
        "plan": "yang-learn/CORPUS_V247_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V247_LOG.md",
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
        "held_out_v247": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v247.jsonl",
            "overlap":  "zero prompts shared with any v1-v247 "
                        "train/dev file, holdout-v3..v246 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v247_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68248,
            "before_v247_raw": before["covered_strict_count"],
            "before_v247_normalized":
                before["covered_strict_normalized"],
            "with_v247_additions_raw": after["covered_strict_count"],
            "with_v247_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note":  "not computed in this build (same as v4-v246): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "RS verdicts via in-generator declarative "
                      "predicates over pyang facts (v3-v5, v23, v25, v27, v29, v31, v33, v44, v46, v62, v64, v66, v68, v70, v73, v75, v77, v79, v81, v83, v85, v87, v89, v91, v94, v96, v99, v101, v103, v105, v107, v109, v111, v113, v115, v117, v119, v121, v123, v125, v127, v129, v131, v133, v135, v137, v139, v141, v143, v145, v147, v149, v151, v153, v155, v157, v159, v161, v163, v165, v167, v169, v171, v173, v175, v177, v179, v181, v183, v185, v187, v189, v195, v197, v199, v201, v203, v205, v207, v209, v211, v213, v215, v217, v219, v221, v223, v225, v227, v229, v232, v234, v237, v239, v241, v243, v245, v247 method); every batch independently "
                      "verified by fresh checker code "
                      "(verify_v247_rs.py, verify_v247_holdout.py) "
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
            "Cisco-IOS-XE-track (v78), and the three direct radius-server leaves fail as plain members of their own container (v80), and the five snmp pimstdmib period leaves fail on the Cisco-IOS-XE-multicast:pimstdmib member (v84), and all 19 buffers candidates fail (v86), and the four mac classes and two system mmode classes fail (v88), and the 83 smaller-subtree classes fail (v90), and the v92 probe found "
            "the whole /native/ip + /native/ipv6 trees NO-GO "
            "(195 classes, RawMemberError), and the four ospfv3 "
            "multi-area-id-cost classes reject leaf-omitted "
            "SR/TE states (v95/v106/v116/v126/v136/v146/v156/v166), and the isis authentication-lan "
            "mode/options class rejects SR/TE after-states "
            "(v97; repeated in v108/v118/v128/v138/v148/v158/v168/v178/v190), and the 11 NO-GO "
            "Serial classes of the v246 probe were "
            "excluded at plan time (via NO_GO in v246). Extending the library requires "
            "re-validating all prior verdicts and was NOT done.",
            "VRF_DEF_MUST: static routes under ip/route/vrf "
            "require a full /native/vrf definition subtree to "
            "satisfy a cross-tree must; VRF route variants remain "
            "out of IV/SR/TE scope.",
            "NO_RENDERER: no deterministic CLI renderer exists "
            "for the new families, so PV was skipped for them."]}
    (CORPUS / "manifest_v247_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v247": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "rs_serial": gen_rs}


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
