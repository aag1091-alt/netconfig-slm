#!/usr/bin/env python3
"""Corpus v185 generator — DEPTH tranche 182 (RS, ipv6-under-Dialer profiles).

Plan: yang-learn/CORPUS_V185_PLAN.md. Corpus v1–v184 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v185/*.jsonl,
corpus/holdout_v185.jsonl, corpus/train_v185_additions.jsonl,
corpus/dev_v185_additions.jsonl, corpus/manifest_v185_addendum.json.

RS method is v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44/v46/v62/
v64/v66/v68/v70/v73/v75/v77/v79/v81/v83/v85/v87/v89/v91/v94/v96/
v99/v101/v103/v105/v107/v109/v111/v113/v115/v117/v119/v121/v123/v125/v127/v129/v131/v133/v135/v137/v139/v141/v143/v145/v147/v149/v151/v153/v155/v157/v159/v161/v163/v165/v167/v169/v171/v173/v175/v177/v179/v181/v185's, unchanged:
hand-authored deployment profiles (P655–P660 train, P661/P662
holdout) embedded in the prompt; each rule is a declarative
predicate over ipv6-under-Dialer leaves whose base facts come ONLY
from pyang (wide load, via gen_corpus_v4.wide_facts / the v184 classes() table). Source modules
are resolved through the transparent-to-full path index with a
src_modules_any fallback (the v45 _src_for pattern). Profile
verdicts are computed by the in-generator predicates and
re-evaluated independently by verify_v185_rs.py /
verify_v185_holdout.py (fresh code that parses the rule text and
tested value(s) back out of each prompt). Holdout-v185 (P661/P662)
is generated BEFORE the train part and its profile ids never
appear in train/dev (asserted). Every profile targets at least
four DISTINCT leaves (the v23 P32 collision lesson). Supply note
(plan §1): the v184 GO set carries 9 range classes, so the 24
train rules touch 25 leaf-slots over the 9 distinct leaves with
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
PARTS = CORPUS / "parts_v185"
HOLDOUT_FILE = CORPUS / "holdout_v185.jsonl"

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v185_" not in p.name and p.name != "holdout_v185.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v185":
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
    """Holdout profiles P661/P662 never appear in train/dev."""
    for r in records:
        blob = r["prompt"] + r["completion"]
        for pid in ("P661", "P662"):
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


# ------------------------------------------------- v184 paths
# The 9 RS-targeted range leaves (plan §1), transparent paths
# verbatim from the v184 classes() table (re-verified 2026-12-09).
BASE = "/native/interface/Dialer/ipv6"
P_A = BASE + "/nd/ra/interval/interval_sec"
P_B = BASE + "/nd/ra/specific-route/lifetime"
P_C = BASE + "/ospf/cost"
P_D = BASE + "/ospf/dead-interval"
P_E = BASE + "/ospf/hello-interval"
P_F = BASE + "/ospf/packet-size"
P_G = BASE + "/ospf/priority"
P_H = BASE + "/ospf/retransmit-interval"
P_I = BASE + "/ospf/transmit-delay"

A = "The ipv6 nd ra interval"
B = "The ipv6 nd specific-route lifetime"
C = "The ipv6 ospf cost"
D = "The ipv6 ospf dead-interval"
E = "The ipv6 ospf hello-interval"
F = "The ipv6 ospf packet-size"
G = "The ipv6 ospf priority"
H = "The ipv6 ospf retransmit-interval"
I = "The ipv6 ospf transmit-delay"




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


def _rs_profiles185():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P655", "ipv6 ospf basic standard", [
        _rule("ipv6 ospf cost must not exceed 10000", P_C,
              _capq("P655", 1, C, [1,100,1000,9999,10000,10001,20000,65535,10000,5000,10000,10001,10,10001,7500], 10000)),
        _rule("ipv6 ospf dead-interval must be a multiple of 10", P_D,
              _multq("P655", 2, D, [10,100,1000,10000,65530,1,99,123,1000,5000,10,200,77,65534,900], 10)),
        _rule("ipv6 ospf hello-interval must be exactly 1000", P_E,
              _exactq("P655", 3, E, [1000,1,1000,1000,999,1000,1001,65535,1000,500,1000,2000,1000,1000,2], 1000)),
        _rule("ipv6 ospf priority must not exceed 200", P_G,
              _capq("P655", 4, G, [0,10,100,199,200,201,250,255,200,150,200,201,5,201,175], 200)),
    ])
    prof("P656", "ipv6 nd and packet standard", [
        _rule("ipv6 nd ra interval must not exceed 3600", P_A,
              _capq("P656", 1, A, [4,10,100,3599,3600,3601,10000,65535,3600,1800,3600,3601,5,3601,2700], 3600)),
        _rule("ipv6 nd specific-route lifetime must be at least 1000", P_B,
              _floorq("P656", 2, B, [0,100,999,1000,1001,5000,4294967295,1000,1000,999,1000,10000,2,1001,2000], 1000)),
        _rule("ipv6 ospf cost must be at least 100", P_C,
              _floorq("P656", 3, C, [1,10,99,100,101,1000,65535,100,100,99,100,5000,2,101,500], 100)),
        _rule("ipv6 ospf packet-size must be a multiple of 8", P_F,
              _multq("P656", 4, F, [576,1000,2000,5000,10000,577,999,1234,8000,9992,576,1600,624,9999,9000], 8)),
    ])
    prof("P657", "ipv6 timers standard", [
        _rule("ipv6 ospf retransmit-interval must be at least 100", P_H,
              _floorq("P657", 1, H, [1,10,99,100,101,1000,65535,100,100,99,100,5000,2,101,500], 100)),
        _rule("ipv6 ospf transmit-delay must be a multiple of 5", P_I,
              _multq("P657", 2, I, [5,100,1000,10000,65535,1,99,123,1000,5005,5,200,77,65534,900], 5)),
        _rule("ipv6 nd ra interval must be a multiple of 10", P_A,
              _multq("P657", 3, A, [10,100,1000,10000,65530,5,99,123,1000,5000,10,200,77,65534,900], 10)),
        _rule("ipv6 ospf priority must be a multiple of 5", P_G,
              _multq("P657", 4, G, [0,5,100,200,250,1,99,123,200,205,5,150,77,254,90], 5)),
    ])
    prof("P658", "ipv6 relation standard", [
        _rule("ipv6 ospf dead-interval must be below ipv6 ospf hello-interval", [P_D, P_E],
              _pairq("P658", 1, D, E, [(10,100),(100,200),(50,50),(200,100),(1,2),(60000,65535),(30,250),(120,119),(5,10),(99,100),(200,200),(1,65535),(150,151),(80,79),(2,255)])),
        _rule("ipv6 nd specific-route lifetime must be exactly 86400", P_B,
              _exactq("P658", 2, B, [86400,0,86400,86400,86399,86400,86401,4294967295,86400,3600,86400,172800,86400,86400,1], 86400)),
        _rule("ipv6 ospf packet-size must be at least 1000", P_F,
              _floorq("P658", 3, F, [576,600,999,1000,1001,5000,10000,1000,1000,999,1000,5000,577,1001,2000], 1000)),
        _rule("ipv6 ospf cost must be a multiple of 10", P_C,
              _multq("P658", 4, C, [10,100,1000,10000,65530,1,99,123,1000,5000,10,200,77,65534,900], 10)),
    ])
    prof("P659", "ipv6 ospf advanced standard", [
        _rule("ipv6 ospf dead-interval must be at least 100", P_D,
              _floorq("P659", 1, D, [1,10,99,100,101,1000,65535,100,100,99,100,5000,2,101,500], 100)),
        _rule("ipv6 ospf retransmit-interval must be a multiple of 10", P_H,
              _multq("P659", 2, H, [10,100,1000,10000,65530,1,99,123,1000,5000,10,200,77,65534,900], 10)),
        _rule("ipv6 nd ra interval must be exactly 30", P_A,
              _exactq("P659", 3, A, [30,4,30,30,29,30,31,65535,30,10,30,60,30,30,5], 30)),
        _rule("ipv6 ospf transmit-delay must not exceed 10000", P_I,
              _capq("P659", 4, I, [1,100,1000,9999,10000,10001,20000,65535,10000,5000,10000,10001,10,10001,7500], 10000)),
    ])
    prof("P660", "ipv6 mixed standard", [
        _rule("ipv6 nd specific-route lifetime must not exceed 604800", P_B,
              _capq("P660", 1, B, [0,100,1000,604799,604800,604801,1000000,4294967295,604800,86400,604800,604801,10,604801,432000], 604800)),
        _rule("ipv6 ospf hello-interval must be a multiple of 1000", P_E,
              _multq("P660", 2, E, [1000,2000,5000,10000,60000,1,999,1500,20000,12300,1000,7000,2500,65000,9000], 1000)),
        _rule("ipv6 ospf priority must be exactly 100", P_G,
              _exactq("P660", 3, G, [100,0,100,100,99,100,101,255,100,50,100,200,100,100,1], 100)),
        _rule("ipv6 ospf packet-size must be exactly 1500", P_F,
              _exactq("P660", 4, F, [1500,576,1500,1500,1499,1500,1501,10000,1500,1000,1500,2000,1500,1500,577], 1500)),
    ])
    return P


def _rs_profiles_holdout():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P661", "ipv6 holdout standard", [
        _rule("ipv6 ospf cost must be a multiple of 1000", P_C,
              _multq("P661", 1, C, [1000,2000,5000,10000,60000,1,999,1500,20000,12300,1000,7000,2500,65000,9000], 1000)),
        _rule("ipv6 nd ra interval must be at least 100", P_A,
              _floorq("P661", 2, A, [4,10,99,100,101,1000,65535,100,100,99,100,5000,5,101,500], 100)),
        _rule("ipv6 nd specific-route lifetime must be a multiple of 1000", P_B,
              _multq("P661", 3, B, [1000,2000,5000,32000,64000,0,999,1500,30000,12300,1000,7000,2500,63999,9000], 1000)),
        _rule("ipv6 ospf priority must be at least 50", P_G,
              _floorq("P661", 4, G, [0,10,49,50,51,100,255,50,50,49,50,200,1,51,75], 50)),
    ])
    prof("P662", "ipv6 holdout relation standard", [
        _rule("ipv6 ospf retransmit-interval must be below ipv6 ospf transmit-delay", [P_H, P_I],
              _pairq("P662", 1, H, I, [(1,5),(2,10),(5,5),(10,4),(3,20),(1,2),(20,200),(15,14),(5,30),(9,120),(25,25),(8,9),(10,100),(13,12),(2,60)])),
        _rule("ipv6 ospf dead-interval must not exceed 10000", P_D,
              _capq("P662", 2, D, [1,100,1000,9999,10000,10001,20000,65535,10000,5000,10000,10001,10,10001,7500], 10000)),
        _rule("ipv6 ospf hello-interval must be at least 100", P_E,
              _floorq("P662", 3, E, [1,10,99,100,101,1000,65535,100,100,99,100,5000,2,101,500], 100)),
        _rule("ipv6 nd ra interval must be exactly 60", P_A,
              _exactq("P662", 4, A, [60,4,60,60,59,60,61,65535,60,30,60,120,60,60,5], 60)),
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
    if not batch_guard("rs_dialeripv6", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = _rs_records(_rs_profiles185(), "V185-RS", "rs185",
                          "template_instance_v185", facts, revs)
    records, n_dedup = dedupe(records, all_prompts(
        exclude=PARTS / "rs_dialeripv6.jsonl"))
    assert_train_clean(records, "rs_dialeripv6")
    assign_splits(records, quota=24)
    write_part("rs_dialeripv6", records)
    return report("rs_dialeripv6", {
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
    out = _rs_records(_rs_profiles_holdout(), "V185-HRS", "hrs185",
                      "template_instance_v185_holdout", facts, revs)
    for r in out:
        r["split"] = "held_out_v185"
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
PART_NAMES = ("rs_dialeripv6",)


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v185 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v185]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v185 parts")
    train_add = sorted((r for r in all_v185 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v185 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v185_additions.jsonl", train_add),
                        ("dev_v185_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/home/hatch/workspace/goals/small-ai-model-for-networking/hidden_files/v185cov/{out_name}")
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
    # v92 added no files (probe-stopped tranche); v93-v184 follow
    for n in range(93, 185):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before185.json")
    after = coverage(base_files + [CORPUS / "train_v185_additions.jsonl",
                                   CORPUS / "dev_v185_additions.jsonl"],
                     "after185.json")
    addendum = {
        "corpus":  "v185 additions (tranche 182, DEPTH, RS, "
                   "ipv6-under-Dialer profiles P655-P660 only; "
                   "train/dev only; benchmark v1, corpora v1-v184 "
                   "and holdouts v3-v184 frozen, untouched; no new "
                   "combined file — the v3 combined train remains "
                   "the checkpoint)",
        "generator": "gen_corpus_v185.py",
        "plan": "yang-learn/CORPUS_V185_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V185_LOG.md",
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
        "held_out_v185": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v185.jsonl",
            "overlap":  "zero prompts shared with any v1-v185 "
                        "train/dev file, holdout-v3..v184 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v185_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68248,
            "before_v185_raw": before["covered_strict_count"],
            "before_v185_normalized":
                before["covered_strict_normalized"],
            "with_v185_additions_raw": after["covered_strict_count"],
            "with_v185_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note":  "not computed in this build (same as v4-v184): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "RS verdicts via in-generator declarative "
                      "predicates over pyang facts (v3-v5, v23, "
                      "v25, v27, v29, v31, v33, v44, v46, v62, v64, "
                      "v66, v68, v70, v73, v75, v77, v79, v81, v83, v85, v87, v89, v91, v94, v96, v99, v101, v103, v105, v107, v109, v111, v113, v115, v117, v119, v121, v123, v125, v127, v129, v131, v133, v135, v137, v139, v141, v143, v145, v147, v149, v151, v153, v155, v157, v159, v161, v163, v165, v167, v169, v171, v173, v175, v177, v179, v181, v183 method); every batch independently "
                      "verified by fresh checker code "
                      "(verify_v185_rs.py, verify_v185_holdout.py) "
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
            "Cisco-IOS-XE-track (v78), and the three direct radius-server leaves fail as plain members of their own container (v80), and the five snmp pimstdmib period leaves fail on the Cisco-IOS-XE-multicast:pimstdmib member (v84), and all 19 buffers candidates fail (v86), and the four mac classes and two system mmode classes fail (v88), and the 83 smaller-subtree classes fail (v90), and the whole /native/ip + /native/ipv6 trees fail (v92), and the 20 NO-GO Dialer classes of the v178 probe fail, and the four ospfv3 multi-area-id-cost classes reject leaf-omitted SR/TE states (v95/v106/v116/v126/v136/v146/v156/v180/v182/v184). Extending the library requires "
            "re-validating all prior verdicts and was NOT done.",
            "VRF_DEF_MUST: static routes under ip/route/vrf "
            "require a full /native/vrf definition subtree to "
            "satisfy a cross-tree must; VRF route variants remain "
            "out of IV/SR/TE scope.",
            "NO_RENDERER: no deterministic CLI renderer exists "
            "for the new families, so PV was skipped for them."]}
    (CORPUS / "manifest_v185_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v185": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "rs_dialeripv6": gen_rs}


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
