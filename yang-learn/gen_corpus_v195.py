#!/usr/bin/env python3
"""Corpus v195 generator — DEPTH tranche 192 (RS, ipv6-under-Port-channel profiles).

Plan: yang-learn/CORPUS_V195_PLAN.md. Corpus v1–v194 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v195/*.jsonl,
corpus/holdout_v195.jsonl, corpus/train_v195_additions.jsonl,
corpus/dev_v195_additions.jsonl, corpus/manifest_v195_addendum.json.

RS method is v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44/v46/v48/v50/v54/v56/v58/v60/v62/v64/v66/v68/v70/v73/v75/v77/v79/v81/v83/v85/v87/v89/v91/v94/v96/v99/v101/v103/v105/v107/v109/v111/v113/v115/v117/v119/v121/v123/v125/v127/v129/v131/v133/v135/v137/v139/v141/v143/v145/v147/v149/v151/v153/v155/v157/v159/v161/v163/v165/v167/v169/v171/v173/v175/v177/v179/v181/v183/v185/v187/v189/v191/v193's, unchanged:
hand-authored deployment profiles (P695–P700 train, P701/P702
holdout) embedded in the prompt; each rule is a declarative
predicate over ipv6-under-Port-channel leaves whose base facts come ONLY
from pyang (wide load, via gen_corpus_v4.wide_facts / the v194 classes() table). Source modules
are resolved through the transparent-to-full path index with a
src_modules_any fallback (the v45 _src_for pattern). Profile
verdicts are computed by the in-generator predicates and
re-evaluated independently by verify_v195_rs.py /
verify_v195_holdout.py (fresh code that parses the rule text and
tested value(s) back out of each prompt). Holdout-v195 (P701/P702)
is generated BEFORE the train part and its profile ids never
appear in train/dev (asserted). Every profile targets at least
four DISTINCT leaves (the v23 P32 collision lesson). Supply note
(plan §1): the v194 GO set carries only 9 range classes, so the
standard leaf-disjoint shape cannot be filled; per the v83
small-supply pattern leaves are reused ACROSS profiles (different
predicate/threshold/values each time), never within one profile;
disclosed in the plan.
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
PARTS = CORPUS / "parts_v195"
HOLDOUT_FILE = CORPUS / "holdout_v195.jsonl"

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v195_" not in p.name and p.name != "holdout_v195.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v195":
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
    """Holdout profiles P701/P702 never appear in train/dev."""
    for r in records:
        blob = r["prompt"] + r["completion"]
        for pid in ("P701", "P702"):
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


# ------------------------------------------------- v194 paths
# The 9 range leaves (plan §1), transparent paths verbatim from
# the v194 classes() table (re-derived 2026-12-10: 11 classes, 9
# range / 2 enumeration, matching the v194 §1 probe counts).
PC = "/native/interface/Port-channel/ipv6"
P_A = PC + "/nd/ra/interval/interval_sec"
P_B = PC + "/nd/ra/specific-route/lifetime"
P_C = PC + "/ospf/cost"
P_D = PC + "/ospf/dead-interval"
P_E = PC + "/ospf/hello-interval"
P_F = PC + "/ospf/packet-size"
P_G = PC + "/ospf/priority"
P_H = PC + "/ospf/retransmit-interval"
P_I = PC + "/ospf/transmit-delay"

A = "The ipv6 nd ra interval"
B = "The ipv6 nd ra specific-route lifetime"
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


def _rs_profiles195():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P695", "ipv6 nd and ospf basic standard", [
        _rule("ipv6 nd ra interval must not exceed 3600", P_A,
              _capq("P695", 1, A, [4,100,1000,3599,3600,3601,5000,65535,3600,1800,3600,3601,10,3601,2700], 3600)),
        _rule("ipv6 ospf cost must be at least 100", P_C,
              _floorq("P695", 2, C, [1,10,99,100,101,1000,65535,100,100,99,100,5000,2,101,500], 100)),
        _rule("ipv6 ospf dead-interval must be a multiple of 10", P_D,
              _multq("P695", 3, D, [10,100,1000,10000,65530,1,99,123,1000,5000,10,200,77,65534,900], 10)),
        _rule("ipv6 ospf hello-interval must be exactly 30", P_E,
              _exactq("P695", 4, E, [30,1,30,30,29,30,31,65535,30,15,30,60,30,30,2], 30)),
    ])
    prof("P696", "ipv6 ospf packet and priority standard", [
        _rule("ipv6 ospf packet-size must not exceed 9000", P_F,
              _capq("P696", 1, F, [576,1000,2000,8999,9000,9001,9500,10000,9000,4500,9000,9001,600,9001,7500], 9000)),
        _rule("ipv6 ospf priority must be at least 10", P_G,
              _floorq("P696", 2, G, [0,1,9,10,11,100,255,10,10,9,10,50,2,11,25], 10)),
        _rule("ipv6 ospf retransmit-interval must be a multiple of 5", P_H,
              _multq("P696", 3, H, [5,100,1000,10000,65535,1,99,123,1000,5005,5,200,77,65534,900], 5)),
        _rule("ipv6 ospf transmit-delay must be exactly 5", P_I,
              _exactq("P696", 4, I, [5,1,5,5,4,5,6,65535,5,3,5,10,5,5,2], 5)),
    ])
    prof("P697", "ipv6 ra standard", [
        _rule("ipv6 nd ra specific-route lifetime must not exceed 86400", P_B,
              _capq("P697", 1, B, [0,100,1000,86399,86400,86401,100000,4294967295,86400,43200,86400,86401,1,86401,50000], 86400)),
        _rule("ipv6 nd ra interval must be at least 60", P_A,
              _floorq("P697", 2, A, [4,10,59,60,61,1000,65535,60,60,59,60,5000,5,61,100], 60)),
        _rule("ipv6 ospf cost must be a multiple of 10", P_C,
              _multq("P697", 3, C, [10,100,1000,10000,65530,1,99,123,1000,5000,10,200,77,65534,900], 10)),
        _rule("ipv6 ospf priority must be exactly 100", P_G,
              _exactq("P697", 4, G, [100,0,100,100,99,100,101,255,100,50,100,200,100,100,1], 100)),
    ])
    prof("P698", "ipv6 ospf interval standard", [
        _rule("ipv6 ospf dead-interval must not exceed 120", P_D,
              _capq("P698", 1, D, [1,10,100,119,120,121,1000,65535,120,60,120,121,2,121,90], 120)),
        _rule("ipv6 ospf hello-interval must be at least 10", P_E,
              _floorq("P698", 2, E, [1,5,9,10,11,100,65535,10,10,9,10,1000,2,11,50], 10)),
        _rule("ipv6 ospf transmit-delay must be a multiple of 2", P_I,
              _multq("P698", 3, I, [2,100,1000,10000,65534,1,99,123,1000,5000,2,200,77,65535,900], 2)),
        _rule("ipv6 ospf packet-size must be exactly 1500", P_F,
              _exactq("P698", 4, F, [1500,576,1500,1500,1499,1500,1501,10000,1500,1000,1500,2000,1500,1500,577], 1500)),
    ])
    prof("P699", "ipv6 ospf priority and cost standard", [
        _rule("ipv6 ospf priority must not exceed 200", P_G,
              _capq("P699", 1, G, [0,10,100,199,200,201,250,255,200,150,200,201,5,201,175], 200)),
        _rule("ipv6 ospf retransmit-interval must be at least 5", P_H,
              _floorq("P699", 2, H, [1,2,4,5,6,100,65535,5,5,4,5,1000,1,6,50], 5)),
        _rule("ipv6 nd ra specific-route lifetime must be a multiple of 1000", P_B,
              _multq("P699", 3, B, [1000,2000,5000,32000,64000,1,999,1500,30000,12300,1000,7000,2500,63999,9000], 1000)),
        _rule("ipv6 nd ra interval must be exactly 600", P_A,
              _exactq("P699", 4, A, [600,4,600,600,599,600,601,65535,600,300,600,1200,600,600,5], 600)),
    ])
    prof("P700", "ipv6 relation standard", [
        _rule("ipv6 ospf hello-interval must be below ipv6 ospf dead-interval", [P_E, P_D],
              _pairq("P700", 1, E, D, [(10,40),(30,120),(5,10),(60,40),(20,20),(1,2),(100,200),(45,44),(15,30),(90,120),(25,25),(8,9),(50,100),(33,32),(12,60)])),
        _rule("ipv6 ospf packet-size must be at least 1000", P_F,
              _floorq("P700", 2, F, [576,600,999,1000,1001,5000,10000,1000,1000,999,1000,8000,577,1001,2000], 1000)),
        _rule("ipv6 ospf cost must be exactly 500", P_C,
              _exactq("P700", 3, C, [500,1,500,500,499,500,501,65535,500,250,500,1000,500,500,2], 500)),
        _rule("ipv6 nd ra specific-route lifetime must be at least 1000", P_B,
              _floorq("P700", 4, B, [0,100,999,1000,1001,5000,4294967295,1000,1000,999,1000,10000,2,1001,2000], 1000)),
    ])
    return P


def _rs_profiles_holdout():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P701", "ipv6 holdout standard", [
        _rule("ipv6 nd ra interval must be a multiple of 15", P_A,
              _multq("P701", 1, A, [15,30,60,600,3600,4,14,16,90,100,15,45,7,65535,1000], 15)),
        _rule("ipv6 ospf dead-interval must be at least 40", P_D,
              _floorq("P701", 2, D, [1,10,39,40,41,100,65535,40,40,39,40,1000,2,41,80], 40)),
        _rule("ipv6 ospf priority must be a multiple of 5", P_G,
              _multq("P701", 3, G, [5,10,15,20,25,0,4,7,100,50,5,15,3,254,200], 5)),
        _rule("ipv6 nd ra specific-route lifetime must be exactly 3600", P_B,
              _exactq("P701", 4, B, [3600,0,3600,3600,3599,3600,3601,4294967295,3600,1800,3600,7200,3600,3600,1], 3600)),
    ])
    prof("P702", "ipv6 holdout relation standard", [
        _rule("ipv6 ospf transmit-delay must be below ipv6 ospf retransmit-interval", [P_I, P_H],
              _pairq("P702", 1, I, H, [(1,5),(2,10),(5,5),(10,4),(3,20),(1,2),(100,200),(45,44),(15,30),(90,120),(25,25),(8,9),(50,100),(33,32),(12,60)])),
        _rule("ipv6 ospf hello-interval must not exceed 60", P_E,
              _capq("P702", 2, E, [1,10,30,59,60,61,100,65535,60,30,60,61,2,61,45], 60)),
        _rule("ipv6 ospf packet-size must be a multiple of 8", P_F,
              _multq("P702", 3, F, [576,1000,2000,5000,10000,577,999,1234,8000,9992,576,1600,624,9999,9000], 8)),
        _rule("ipv6 ospf cost must be at least 1000", P_C,
              _floorq("P702", 4, C, [1,100,999,1000,1001,5000,65535,1000,1000,999,1000,10000,2,1001,2000], 1000)),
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
    if not batch_guard("rs_portchannelipv6", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = _rs_records(_rs_profiles195(), "V195-RS", "rs195",
                          "template_instance_v195", facts, revs)
    records, n_dedup = dedupe(records, all_prompts(
        exclude=PARTS / "rs_portchannelipv6.jsonl"))
    assert_train_clean(records, "rs_portchannelipv6")
    assign_splits(records, quota=24)
    write_part("rs_portchannelipv6", records)
    return report("rs_portchannelipv6", {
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
    out = _rs_records(_rs_profiles_holdout(), "V195-HRS", "hrs195",
                      "template_instance_v195_holdout", facts, revs)
    for r in out:
        r["split"] = "held_out_v195"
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
PART_NAMES = ("rs_portchannelipv6",)


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v195 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v195]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v195 parts")
    train_add = sorted((r for r in all_v195 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v195 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v195_additions.jsonl", train_add),
                        ("dev_v195_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/home/hatch/workspace/goals/small-ai-model-for-networking/hidden_files/v195cov/{out_name}")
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
    # v92 added no files (probe-stopped tranche); v93-v194 follow
    for n in range(93, 195):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before195.json")
    after = coverage(base_files + [CORPUS / "train_v195_additions.jsonl",
                                   CORPUS / "dev_v195_additions.jsonl"],
                     "after195.json")
    addendum = {
        "corpus":  "v195 additions (tranche 192, DEPTH, RS, "
                   "ipv6-under-Port-channel profiles P695-P700 only; "
                   "train/dev only; benchmark v1, corpora v1-v194 "
                   "and holdouts v3-v194 frozen, untouched; no new "
                   "combined file — the v3 combined train remains "
                   "the checkpoint)",
        "generator": "gen_corpus_v195.py",
        "plan": "yang-learn/CORPUS_V195_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V195_LOG.md",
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
        "held_out_v195": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v195.jsonl",
            "overlap":  "zero prompts shared with any v1-v195 "
                        "train/dev file, holdout-v3..v194 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v195_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68248,
            "before_v195_raw": before["covered_strict_count"],
            "before_v195_normalized":
                before["covered_strict_normalized"],
            "with_v195_additions_raw": after["covered_strict_count"],
            "with_v195_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note":  "not computed in this build (same as v4-v194): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "RS verdicts via in-generator declarative "
                      "predicates over pyang facts (v3-v5, v23, "
                      "v25, v27, v29, v31, v33, v44, v46, v62, v64, "
                      "v66, v68, v70, v73, v75, v77, v79, v81, v83, v85, v87, v89, v91, v94, v96, v99, v101, v103, v105, v107, v109, v111, v113, v115, v117, v119, v121, v123, v125, v127, v129, v131, v133, v135, v137, v139, v141, v143, v145, v147, v149, v151, v153, v155, v157, v159, v161, v163, v165, v167, v169, v171, v173, v175, v177, v179, v181, v183, v185, v187, v189, v193 method); every batch independently "
                      "verified by fresh checker code "
                      "(verify_v195_rs.py, verify_v195_holdout.py) "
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
            "(v97; repeated in v108/v118/v128/v138/v148/v158/v168/v178/v190), and the 67 NO-GO "
            "Port-channel classes of the v186 probe were "
            "excluded at plan time. Extending the library requires "
            "re-validating all prior verdicts and was NOT done.",
            "VRF_DEF_MUST: static routes under ip/route/vrf "
            "require a full /native/vrf definition subtree to "
            "satisfy a cross-tree must; VRF route variants remain "
            "out of IV/SR/TE scope.",
            "NO_RENDERER: no deterministic CLI renderer exists "
            "for the new families, so PV was skipped for them."]}
    (CORPUS / "manifest_v195_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v195": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "rs_portchannelipv6": gen_rs}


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
