#!/usr/bin/env python3
"""Corpus v177 generator — DEPTH tranche 174 (RS, ATM profiles).

Plan: yang-learn/CORPUS_V177_PLAN.md. Corpus v1–v176 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v177/*.jsonl,
corpus/holdout_v177.jsonl, corpus/train_v177_additions.jsonl,
corpus/dev_v177_additions.jsonl, corpus/manifest_v177_addendum.json.

RS method is v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44/v46/v48/v50/v54/
v56/v58/v60/v62/v64/v66/v68/v70/v73/v75/v77/v79/v81/v83/v85/v87/v89/
v91/v94/v96/v99/v101/v103/v105/v107/v109/v111/v113/v115/v117/v119/
v121/v123/v125/v127/v129/v131/v133/v135/v137/v139/v141/v143/v145/v147/
v149/v151/v153/v155/v157/v159/v161/v163/v165/v167/v169/v171/v173/v175's, unchanged:
hand-authored deployment profiles (P623–P628 train, P629/P630
holdout) embedded in the prompt; each rule is a declarative
predicate over ATM leaves whose base facts come ONLY
from pyang (wide load, via gen_corpus_v4.wide_facts / the v176 classes() table). Source modules
are resolved through the transparent-to-full path index with a
src_modules_any fallback (the v45 _src_for pattern). Profile
verdicts are computed by the in-generator predicates and
re-evaluated independently by verify_v177_rs.py /
verify_v177_holdout.py (fresh code that parses the rule text and
tested value(s) back out of each prompt). Holdout-v177 (P629/P630)
is generated BEFORE the train part and its profile ids never
appear in train/dev (asserted). Every profile targets at least
four DISTINCT leaves (the v23 P32 collision lesson). Supply note
(plan §1): the v176 GO set carries 29 range classes; this tranche
RS-targets 23 of them (the v40 subset pattern — the 6 remaining
range leaves are five Virtual-Template choice variants and the
uplink-extension MFR leaf, whose sibling variants are
RS-targeted here, and they keep their v176 IV/SR/TE depth
only); leaves are reused ACROSS profiles only in the
P628 pair rule (different predicate each time), never within one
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
PARTS = CORPUS / "parts_v177"
HOLDOUT_FILE = CORPUS / "holdout_v177.jsonl"

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v177_" not in p.name and p.name != "holdout_v177.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v177":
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
    """Holdout profiles P629/P630 never appear in train/dev."""
    for r in records:
        blob = r["prompt"] + r["completion"]
        for pid in ("P629", "P630"):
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


# ------------------------------------------------- v176 paths
# The 23 RS-targeted range leaves (plan §1), transparent paths
# verbatim from the v176 classes() table (re-derived 2026-12-09:
# 33 classes, 29 range / 4 enumeration, matching the v176 §1
# probe counts).
AT = "/native/interface/ATM"
P_A = AT + "/backup/interface/CEM-ACR"
P_B = AT + "/backup/interface/Loopback"
P_C = AT + "/backup/interface/MFR"
P_D = AT + "/ipv6/nd/ra/interval/interval_sec"
P_E = AT + "/ipv6/nd/ra/specific-route/lifetime"
P_F = AT + "/pvc/bridge-dot1q/encap"
P_G = AT + "/pvc/dialer/pool-member"
P_H = AT + "/pvc/encapsulation-pvc/aal5autoppp/Virtual-Template"
P_I = AT + "/pvc/oam-pvc/loopback-frequency"
P_J = AT + "/pvc/oam-pvc/manage/loopback-freq"
P_K = AT + "/pvc/oam/retry/retry-count-DOWN"
P_L = AT + "/pvc/oam/retry/retry-count-UP"
P_M = AT + "/pvc/oam/retry/retry-poll-freq"
P_N = AT + "/pvc/vbr-nrt/MCR"
P_O = AT + "/pvc/vbr-nrt/PCR"
P_P = AT + "/pvc/vbr-rt/Burst-cell-size"
P_Q = AT + "/pvc/vbr-rt/PCR"
P_R = AT + "/pvc/xconnect/backup/peer/priority"
P_S = AT + "/pvc/xconnect/backup/peer/vcid"
P_T = AT + "/pvc/xconnect/vcid"
P_U = AT + "/uplink-extension/interface/CEM-ACR"
P_V = AT + "/uplink-extension/interface/Loopback"
P_X = AT + "/pvc/xconnect-pw-class/xconnect/vcid"

A = "The backup interface CEM-ACR"
B = "The backup interface Loopback"
C = "The backup interface MFR"
D = "The ipv6 nd ra interval"
E = "The ipv6 nd ra specific-route lifetime"
F = "The pvc bridge-dot1q encap"
G = "The pvc dialer pool-member"
H = "The pvc encapsulation aal5autoppp Virtual-Template"
I = "The pvc oam-pvc loopback-frequency"
J = "The pvc oam-pvc manage loopback-freq"
K = "The pvc oam retry-count-DOWN"
L = "The pvc oam retry-count-UP"
M = "The pvc oam retry-poll-freq"
N = "The pvc vbr-nrt MCR"
O = "The pvc vbr-nrt PCR"
P = "The pvc vbr-rt Burst-cell-size"
Q = "The pvc vbr-rt PCR"
R = "The pvc xconnect backup peer priority"
S = "The pvc xconnect backup peer vcid"
T = "The pvc xconnect vcid"
U = "The uplink-extension interface CEM-ACR"
V = "The uplink-extension interface Loopback"
X = "The pvc xconnect-pw-class vcid"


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


def _rs_profiles177():
    PROFS = []
    def prof(pid, title, rules):
        PROFS.append({"pid": pid, "title": title, "rules": rules})
    prof("P623", "atm backup standard", [
        _rule("backup interface CEM-ACR must not exceed 200", P_A,
              _capq("P623", 1, A, [0,10,100,199,200,201,250,255,200,150,200,201,5,201,175], 200)),
        _rule("backup interface Loopback must be at least 100", P_B,
              _floorq("P623", 2, B, [0,1,99,100,101,1000,2147483647,100,100,99,100,5000,2,101,500], 100)),
        _rule("backup interface MFR must be a multiple of 5", P_C,
              _multq("P623", 3, C, [0,5,100,1000,10000,1,99,123,1000,5005,5,200,77,2147483645,900], 5)),
        _rule("pvc bridge-dot1q encap must be exactly 100", P_F,
              _exactq("P623", 4, F, [100,1,100,100,99,100,101,4094,100,50,100,200,100,100,2], 100)),
    ])
    prof("P624", "atm pvc oam standard", [
        _rule("pvc oam-pvc loopback-frequency must not exceed 300", P_I,
              _capq("P624", 1, I, [0,10,100,299,300,301,500,600,300,150,300,301,1,301,200], 300)),
        _rule("pvc oam retry-count-DOWN must be at least 10", P_K,
              _floorq("P624", 2, K, [1,5,9,10,11,100,600,10,10,9,10,500,2,11,50], 10)),
        _rule("pvc oam retry-count-UP must be a multiple of 10", P_L,
              _multq("P624", 3, L, [10,20,100,200,600,1,99,123,200,270,10,150,77,599,90], 10)),
        _rule("pvc oam retry-poll-freq must be exactly 100", P_M,
              _exactq("P624", 4, M, [100,1,100,100,99,100,101,1000,100,50,100,200,100,100,2], 100)),
    ])
    prof("P625", "atm vbr standard", [
        _rule("pvc vbr-nrt MCR must not exceed 32000", P_N,
              _capq("P625", 1, N, [1,100,1000,31999,32000,32001,50000,65535,32000,16000,32000,32001,2,32001,20000], 32000)),
        _rule("pvc vbr-nrt PCR must be at least 1000", P_O,
              _floorq("P625", 2, O, [48,100,999,1000,1001,5000,25000,1000,1000,999,1000,8000,49,1001,2000], 1000)),
        _rule("pvc vbr-rt Burst-cell-size must be a multiple of 100", P_P,
              _multq("P625", 3, P, [100,200,1000,10000,25500,1,999,1500,30000,12300,100,700,2500,65499,9000], 100)),
        _rule("pvc vbr-rt PCR must be exactly 5000", P_Q,
              _exactq("P625", 4, Q, [5000,48,5000,5000,4999,5000,5001,25000,5000,2500,5000,10000,5000,5000,49], 5000)),
    ])
    prof("P626", "atm xconnect standard", [
        _rule("pvc xconnect vcid must not exceed 1000000000", P_T,
              _capq("P626", 1, T, [1,100,1000,999999999,1000000000,1000000001,2000000000,4294967295,1000000000,500000000,1000000000,1000000001,2,1000000001,750000000], 1000000000)),
        _rule("pvc xconnect backup peer priority must be exactly 5", P_R,
              _exactq("P626", 2, R, [5,1,5,5,4,5,6,10,5,3,5,9,5,5,2], 5)),
        _rule("pvc xconnect backup peer vcid must be a multiple of 1000", P_S,
              _multq("P626", 3, S, [1000,2000,5000,32000,64000,1,999,1500,30000,12300,1000,7000,2500,63999,9000], 1000)),
        _rule("uplink-extension interface CEM-ACR must be at least 10", P_U,
              _floorq("P626", 4, U, [0,1,9,10,11,100,255,10,10,9,10,200,2,11,50], 10)),
    ])
    prof("P627", "atm ipv6 and template standard", [
        _rule("ipv6 nd ra interval must not exceed 3600", P_D,
              _capq("P627", 1, D, [4,100,1000,3599,3600,3601,5000,65535,3600,1800,3600,3601,10,3601,2700], 3600)),
        _rule("ipv6 nd ra specific-route lifetime must be at least 1000", P_E,
              _floorq("P627", 2, E, [0,100,999,1000,1001,5000,4294967295,1000,1000,999,1000,10000,2,1001,2000], 1000)),
        _rule("pvc encapsulation aal5autoppp Virtual-Template must be a multiple of 5", P_H,
              _multq("P627", 3, H, [0,5,100,1000,4000,1,99,123,1000,2005,5,200,77,4094,900], 5)),
        _rule("pvc dialer pool-member must be exactly 50", P_G,
              _exactq("P627", 4, G, [50,1,50,50,49,50,51,255,50,25,50,100,50,50,2], 50)),
    ])
    prof("P628", "atm relation standard", [
        _rule("pvc vbr-nrt PCR must be below pvc vbr-nrt MCR", [P_O, P_N],
              _pairq("P628", 1, O, N, [(100,400),(300,1200),(50,100),(600,400),(200,200),(48,49),(1000,2000),(450,440),(150,300),(900,1200),(250,250),(80,90),(500,1000),(330,320),(120,600)])),
        _rule("pvc oam-pvc manage loopback-freq must not exceed 200", P_J,
              _capq("P628", 2, J, [0,10,100,199,200,201,250,600,200,150,200,201,1,201,175], 200)),
        _rule("uplink-extension interface Loopback must be a multiple of 10", P_V,
              _multq("P628", 3, V, [0,10,100,1000,10000,1,99,123,1000,5000,10,200,77,2147483640,900], 10)),
        _rule("pvc xconnect-pw-class vcid must be exactly 100", P_X,
              _exactq("P628", 4, X, [100,1,100,100,99,100,101,4294967295,100,50,100,200,100,100,2], 100)),
    ])
    return PROFS


def _rs_profiles_holdout():
    PROFS = []
    def prof(pid, title, rules):
        PROFS.append({"pid": pid, "title": title, "rules": rules})
    prof("P629", "atm holdout standard", [
        _rule("pvc oam-pvc loopback-frequency must be a multiple of 100", P_I,
              _multq("P629", 1, I, [0,100,200,300,600,1,150,99,500,250,100,400,101,599,200], 100)),
        _rule("pvc vbr-rt PCR must be at least 100", P_Q,
              _floorq("P629", 2, Q, [48,50,99,100,101,1000,25000,100,100,99,100,5000,49,101,500], 100)),
        _rule("pvc bridge-dot1q encap must be a multiple of 2", P_F,
              _multq("P629", 3, F, [2,100,1000,2000,4094,1,99,123,1000,500,2,200,77,4093,900], 2)),
        _rule("ipv6 nd ra interval must be exactly 600", P_D,
              _exactq("P629", 4, D, [600,4,600,600,599,600,601,65535,600,300,600,1200,600,600,5], 600)),
    ])
    prof("P630", "atm holdout relation standard", [
        _rule("pvc oam retry-count-DOWN must be below pvc oam retry-poll-freq", [P_K, P_M],
              _pairq("P630", 1, K, M, [(1,5),(2,10),(5,5),(10,4),(3,20),(1,2),(20,200),(15,14),(5,30),(9,120),(25,25),(8,9),(10,100),(13,12),(2,60)])),
        _rule("pvc xconnect vcid must be a multiple of 1000", P_T,
              _multq("P630", 2, T, [1000,2000,5000,32000,64000,1,999,1500,30000,12300,1000,7000,2500,63999,9000], 1000)),
        _rule("pvc dialer pool-member must not exceed 200", P_G,
              _capq("P630", 3, G, [1,10,100,199,200,201,250,255,200,150,200,201,2,201,175], 200)),
        _rule("pvc oam-pvc manage loopback-freq must be at least 100", P_J,
              _floorq("P630", 4, J, [0,10,99,100,101,200,600,100,100,99,100,500,1,101,300], 100)),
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
    if not batch_guard("rs_atm", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = _rs_records(_rs_profiles177(), "V177-RS", "rs177",
                          "template_instance_v177", facts, revs)
    records, n_dedup = dedupe(records, all_prompts(
        exclude=PARTS / "rs_atm.jsonl"))
    assert_train_clean(records, "rs_atm")
    assign_splits(records, quota=24)
    write_part("rs_atm", records)
    return report("rs_atm", {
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
    out = _rs_records(_rs_profiles_holdout(), "V177-HRS", "hrs177",
                      "template_instance_v177_holdout", facts, revs)
    for r in out:
        r["split"] = "held_out_v177"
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
PART_NAMES = ("rs_atm",)


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v177 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v177]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v177 parts")
    train_add = sorted((r for r in all_v177 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v177 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v177_additions.jsonl", train_add),
                        ("dev_v177_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/home/hatch/workspace/goals/small-ai-model-for-networking/hidden_files/v177cov/{out_name}")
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
    # v92 added no files (probe-stopped tranche); v93-v176 follow
    for n in range(93, 177):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before177.json")
    after = coverage(base_files + [CORPUS / "train_v177_additions.jsonl",
                                   CORPUS / "dev_v177_additions.jsonl"],
                     "after177.json")
    addendum = {
        "corpus":  "v177 additions (tranche 174, DEPTH, RS, "
                   "ATM profiles P623-P628 only; "
                   "train/dev only; benchmark v1, corpora v1-v176 "
                   "and holdouts v3-v176 frozen, untouched; no new "
                   "combined file — the v3 combined train remains "
                   "the checkpoint)",
        "generator": "gen_corpus_v177.py",
        "plan": "yang-learn/CORPUS_V177_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V177_LOG.md",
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
        "held_out_v177": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v177.jsonl",
            "overlap":  "zero prompts shared with any v1-v177 "
                        "train/dev file, holdout-v3..v176 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v177_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68248,
            "before_v177_raw": before["covered_strict_count"],
            "before_v177_normalized":
                before["covered_strict_normalized"],
            "with_v177_additions_raw": after["covered_strict_count"],
            "with_v177_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note":  "not computed in this build (same as v4-v176): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "RS verdicts via in-generator declarative "
                      "predicates over pyang facts (v3-v5, v23, "
                      "v25, v27, v29, v31, v33, v44, v46, v62, v64, "
                      "v66, v68, v70, v73, v75, v77, v79, v81, v83, v85, v87, v89, v91, v94, v96, v99, v101, v103, v105, v107, v109, v111, v113, v115, v117, v119, v121, v123, v125, v127, v129, v131, v133, v135, v137, v139, v141, v143, v145, v147, v149, v151, v153, v155, v157, v159, v161, v163, v165, v167, v169, v171, v173, v175 method); every batch independently "
                      "verified by fresh checker code "
                      "(verify_v177_rs.py, verify_v177_holdout.py) "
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
            "(v97; repeated in v108/v118/v128/v138/v148/v158/v168), and the 34 NO-GO "
            "ATM classes of the v176 probe were "
            "excluded at plan time. Extending the library requires "
            "re-validating all prior verdicts and was NOT done.",
            "VRF_DEF_MUST: static routes under ip/route/vrf "
            "require a full /native/vrf definition subtree to "
            "satisfy a cross-tree must; VRF route variants remain "
            "out of IV/SR/TE scope.",
            "NO_RENDERER: no deterministic CLI renderer exists "
            "for the new families, so PV was skipped for them."]}
    (CORPUS / "manifest_v177_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v177": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "rs_atm": gen_rs}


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
