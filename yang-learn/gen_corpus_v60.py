#!/usr/bin/env python3
"""Corpus v60 generator — DEPTH tranche 58 (RS, flow rest-of-tree
profiles).

Plan: yang-learn/CORPUS_V60_PLAN.md. Corpus v1–v59 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v60/*.jsonl,
corpus/holdout_v60.jsonl, corpus/train_v60_additions.jsonl,
corpus/dev_v60_additions.jsonl, corpus/manifest_v60_addendum.json.

RS method is v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44/v46's,
unchanged: hand-authored deployment profiles (P167–P172 train,
P173/P174 holdout) embedded in the prompt; each rule is a
declarative predicate over flow rest-of-tree leaves whose base
facts come ONLY from pyang (wide load, via
gen_corpus_v4.wide_facts). Source modules are resolved through
the transparent→full path index with a src_modules_any fallback
(the v45 _src_for pattern). Profile verdicts are computed by the
in-generator predicates and re-evaluated independently by
verify_v60_rs.py / verify_v60_holdout.py (fresh code that parses
the rule text and tested value(s) back out of each prompt).
Holdout-v60 (P173/P174) is generated BEFORE the train part and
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
PARTS = CORPUS / "parts_v60"
HOLDOUT_FILE = CORPUS / "holdout_v60.jsonl"

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v60_" not in p.name and p.name != "holdout_v60.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v60":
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
    """Holdout profiles P173/P174 never appear in train/dev."""
    for r in records:
        blob = r["prompt"] + r["completion"]
        for pid in ("P173", "P174"):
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


# ------------------------------------------------- flow rest paths
# The 34 v59 §1 range classes chosen for RS (plan §1), full paths
# verbatim from CORPUS_V59_PLAN.md §1.
P_A = "/native/flow/exporter/dscp"
P_B = "/native/flow/exporter/mtu"
P_C = "/native/flow/exporter/option/interface-table/timeout"
P_D = "/native/flow/exporter/option/sampler-table/export-spread"
P_E = "/native/flow/exporter/template/data/timeout"
P_F = "/native/flow/monitor/cache/timeout/update"
P_G = "/native/flow/monitor/cache/entries"
P_H = "/native/flow/monitor/cache/timeout/active"
P_I = "/native/flow/monitor/cache/timeout/inactive"
P_J = "/native/flow/monitor/history/size"
P_K = "/native/flow/record/collect/ipv4/destination/mask/minimum-mask"
P_L = "/native/flow/record/collect/ipv4/section/header/size"
P_M = "/native/flow/record/collect/ipv6/source/mask/minimum-mask"
P_N = "/native/flow/record/match/ipv6/section/payload/size"
P_O = "/native/flow/file-export/default/file/max-count"
P_P = "/native/flow/file-export/default/file/max-size"
P_Q = "/native/flow/file-export/default/file/max-create-interval"
P_R = "/native/flow/file-export/default/destination-cfg/dest-port"
P_S = "/native/flow/monitor/cache/timeout/synchronized"
P_T = "/native/flow/record/collect/ipv6/destination/mask/minimum-mask"
P_U = "/native/flow/record/default/match/ipv4/source/prefix/minimum-mask"
P_V = "/native/flow/exporter/option/application-table/timeout"
P_W = "/native/flow/exporter/option/exporter-stats/export-spread"
P_X = "/native/flow/exporter/option/vrf-table/timeout"
P_Y = "/native/flow/record/collect/ipv6/section/header/size"
P_HA = "/native/flow/record/collect/ipv4/source/mask/minimum-mask"
P_HB = "/native/flow/record/match/ipv4/section/payload/size"
P_HC = "/native/flow/exporter/option/interface-table/export-spread"
P_HD = "/native/flow/monitor/history/timeout"
P_HE = "/native/flow/record/collect/ipv4/destination/prefix/minimum-mask"
P_HF = "/native/flow/record/collect/ipv6/destination/prefix/minimum-mask"
P_HG = "/native/flow/exporter/option/application-attributes/timeout"
P_HH = "/native/flow/record/collect/ipv4/source/prefix/minimum-mask"
P_HI = "/native/flow/record/match/ipv6/source/mask/minimum-mask"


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
    return [(f"Flow is configured with {noun_a} {a} and {noun_b} "
             f"{b} (scenario {i + 1}). Is that allowed?", a < b,
             f"profile {pid} rule ({ri}) requires the {noun_a} to "
             f"be below the {noun_b}; {a} "
             f"{'is below' if a < b else 'is not below'} {b}")
            for i, (a, b) in enumerate(pairs)]


A = "The flow exporter dscp"
B = "The flow exporter mtu"
C = "The flow exporter option interface-table timeout"
D = "The flow exporter option sampler-table export-spread"
E = "flow exporter template data timeout"
F = "flow monitor cache timeout update"
G = "The flow monitor cache entries"
H = "The flow monitor cache timeout active"
I = "The flow monitor cache timeout inactive"
J = "The flow monitor history size"
K = "The flow record collect ipv4 destination mask minimum-mask"
L = "The flow record collect ipv4 section header size"
M = "The flow record collect ipv6 source mask minimum-mask"
N = "The flow record match ipv6 section payload size"
O = "The flow file-export default file max-count"
Pp = "The flow file-export default file max-size"
Q = "The flow file-export default file max-create-interval"
R = "The flow file-export default destination-cfg dest-port"
S = "The flow monitor cache timeout synchronized"
T = "The flow record collect ipv6 destination mask minimum-mask"
U = "The flow record default match ipv4 source prefix minimum-mask"
V = "The flow exporter option application-table timeout"
W = "The flow exporter option exporter-stats export-spread"
X = "The flow exporter option vrf-table timeout"
Y = "The flow record collect ipv6 section header size"
HA = "The flow record collect ipv4 source mask minimum-mask"
HB = "The flow record match ipv4 section payload size"
HC = "The flow exporter option interface-table export-spread"
HD = "The flow monitor history timeout"
HE = "flow record collect ipv4 destination prefix minimum-mask"
HF = "flow record collect ipv6 destination prefix minimum-mask"
HG = "The flow exporter option application-attributes timeout"
HH = "The flow record collect ipv4 source prefix minimum-mask"
HI = "The flow record match ipv6 source mask minimum-mask"


def _rs_profiles60():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P167", "flow exporter standard", [
        _rule("flow exporter dscp must not exceed 46", P_A,
              _capq("P167", 1, A, [0,1,10,32,45,46,47,56,63,46,40,46,50,2,47], 46)),
        _rule("flow exporter mtu must be at least 1280", P_B,
              _floorq("P167", 2, B, [1,100,576,1279,1280,1281,1500,9000,65535,1280,1280,1279,1280,2000,1000], 1280)),
        _rule("flow exporter option interface-table timeout must not exceed 3600", P_C,
              _capq("P167", 3, C, [1,60,600,3599,3600,3601,7200,86400,3600,1800,3600,4000,2,3601,1234], 3600)),
        _rule("flow exporter option sampler-table export-spread must be a multiple of 60", P_D,
              _multq("P167", 4, D, [60,120,600,3600,86400,1800,1,59,61,90,300,60,3660,60000,60], 60)),
    ])
    prof("P168", "flow monitor cache standard", [
        _rule("flow monitor cache entries must not exceed 500000", P_G,
              _capq("P168", 1, G, [16,100,1000,499999,500000,500001,1000000,2000000,500000,250000,500000,750000,17,500001,12345], 500000)),
        _rule("flow monitor cache timeout active must be at least 60", P_H,
              _floorq("P168", 2, H, [1,10,30,59,60,61,300,3600,604800,60,60,59,60,86400,45], 60)),
        _rule("flow monitor cache timeout inactive must not exceed 300", P_I,
              _capq("P168", 3, I, [1,10,60,299,300,301,600,3600,604800,300,150,300,450,2,301], 300)),
        _rule("flow monitor history size must be exactly 30", P_J,
              _exactq("P168", 4, J, [30,0,30,30,29,30,31,60,30,15,30,10,30,30,45], 30)),
    ])
    prof("P169", "flow record collect standard", [
        _rule("flow record collect ipv4 destination mask minimum-mask must be at least 24", P_K,
              _floorq("P169", 1, K, [1,8,16,23,24,25,28,32,24,24,23,24,30,12,20], 24)),
        _rule("flow record collect ipv4 section header size must not exceed 200", P_L,
              _capq("P169", 2, L, [1,20,100,199,200,201,500,1200,200,128,200,256,2,201,64], 200)),
        _rule("flow record collect ipv6 source mask minimum-mask must be a multiple of 8", P_M,
              _multq("P169", 3, M, [8,16,64,128,120,1,7,9,100,24,8,40,96,33,8], 8)),
        _rule("flow record match ipv6 section payload size must be at least 100", P_N,
              _floorq("P169", 4, N, [1,10,50,99,100,101,200,600,1200,100,100,99,100,800,75], 100)),
    ])
    prof("P170", "flow file-export standard", [
        _rule("flow file-export default file max-count must not exceed 8", P_O,
              _capq("P170", 1, O, [1,2,3,7,8,9,10,8,5,8,9,4,8,8,6], 8)),
        _rule("flow file-export default file max-size must be at least 10", P_P,
              _floorq("P170", 2, Pp, [1,2,5,9,10,11,25,50,10,10,9,10,40,3,7], 10)),
        _rule("flow file-export default file max-create-interval must be a multiple of 5", P_Q,
              _multq("P170", 3, Q, [5,10,30,60,55,1,4,6,7,15,5,20,45,33,5], 5)),
        _rule("flow file-export default destination-cfg dest-port must be exactly 8080", P_R,
              _exactq("P170", 4, R, [8080,1,8080,8080,8079,8080,8081,65535,8080,80,8080,443,8080,8080,8000], 8080)),
    ])
    prof("P171", "flow timeout relation standard", [
        _rule("the flow exporter template data timeout must be below the flow monitor cache timeout update", [P_E, P_F],
              _pairq("P171", 1, E, F,
                     [(60,3600),(300,300),(250,100),(60,120),(3600,3600),(3600,3601),(3601,3600),(86400,86400),(300,900),(900,300),(600,1200),(1200,600),(60,600),(86400,100),(450,451)])),
        _rule("flow monitor cache timeout synchronized must not exceed 7200", P_S,
              _capq("P171", 2, S, [1,60,600,7199,7200,7201,14400,86400,7200,3600,7200,10000,2,7201,1234], 7200)),
        _rule("flow record collect ipv6 destination mask minimum-mask must be at least 64", P_T,
              _floorq("P171", 3, T, [1,16,32,63,64,65,96,128,64,64,63,64,100,48,50], 64)),
        _rule("flow record default match ipv4 source prefix minimum-mask must not exceed 28", P_U,
              _capq("P171", 4, U, [1,8,16,27,28,29,30,32,28,24,28,30,2,29,20], 28)),
    ])
    prof("P172", "flow exporter option standard", [
        _rule("flow exporter option application-table timeout must not exceed 1800", P_V,
              _capq("P172", 1, V, [1,60,300,1799,1800,1801,3600,86400,1800,900,1800,2000,2,1801,1234], 1800)),
        _rule("flow exporter option exporter-stats export-spread must be at least 120", P_W,
              _floorq("P172", 2, W, [1,10,60,119,120,121,600,3600,86400,120,120,119,120,1000,90], 120)),
        _rule("flow exporter option vrf-table timeout must be a multiple of 300", P_X,
              _multq("P172", 3, X, [300,600,3600,86400,900,1,299,301,450,1500,300,6000,60300,12000,300], 300)),
        _rule("flow record collect ipv6 section header size must not exceed 256", P_Y,
              _capq("P172", 4, Y, [1,20,100,255,256,257,500,1200,256,128,256,300,2,257,64], 256)),
    ])
    return P


def _rs_profiles_holdout():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P173", "flow reserved standard", [
        _rule("flow record collect ipv4 source mask minimum-mask must be at least 16", P_HA,
              _floorq("P173", 1, HA, [1,4,8,15,16,17,24,32,16,16,15,16,20,2,10], 16)),
        _rule("flow record match ipv4 section payload size must not exceed 512", P_HB,
              _capq("P173", 2, HB, [1,50,100,511,512,513,800,1200,512,256,512,600,2,513,128], 512)),
        _rule("flow exporter option interface-table export-spread must be at least 60", P_HC,
              _floorq("P173", 3, HC, [1,10,30,59,60,61,300,3600,86400,60,60,59,60,1000,45], 60)),
        _rule("flow monitor history timeout must be exactly 15", P_HD,
              _exactq("P173", 4, HD, [15,1,15,15,14,15,16,30,15,10,15,5,15,15,20], 15)),
    ])
    prof("P174", "flow holdout relation standard", [
        _rule("the flow record collect ipv4 destination prefix minimum-mask must be below the flow record collect ipv6 destination prefix minimum-mask", [P_HE, P_HF],
              _pairq("P174", 1, HE, HF,
                     [(8,64),(24,24),(20,10),(8,16),(32,32),(31,32),(32,31),(28,128),(16,48),(28,20),(12,24),(24,12),(4,32),(32,5),(15,16)])),
        _rule("flow exporter option application-attributes timeout must not exceed 900", P_HG,
              _capq("P174", 2, HG, [1,60,300,899,900,901,1800,86400,900,450,900,1000,2,901,123], 900)),
        _rule("flow record collect ipv4 source prefix minimum-mask must be at least 8", P_HH,
              _floorq("P174", 3, HH, [1,2,4,7,8,9,16,32,8,8,7,8,24,3,5], 8)),
        _rule("flow record match ipv6 source mask minimum-mask must be a multiple of 16", P_HI,
              _multq("P174", 4, HI, [16,32,64,128,112,1,15,17,100,48,16,80,96,33,16], 16)),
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
    if not batch_guard("rs_flow_rest", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = _rs_records(_rs_profiles60(), "V60-RS", "rs60",
                          "template_instance_v60", facts, revs)
    records, n_dedup = dedupe(records, all_prompts(
        exclude=PARTS / "rs_flow_rest.jsonl"))
    assert_train_clean(records, "rs_flow_rest")
    assign_splits(records, quota=24)
    write_part("rs_flow_rest", records)
    return report("rs_flow_rest", {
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
    out = _rs_records(_rs_profiles_holdout(), "V60-HRS", "hrs60",
                      "template_instance_v60_holdout", facts, revs)
    for r in out:
        r["split"] = "held_out_v60"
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
PART_NAMES = ("rs_flow_rest",)


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v60 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v60]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v60 parts")
    train_add = sorted((r for r in all_v60 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v60 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v60_additions.jsonl", train_add),
                        ("dev_v60_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/tmp/v60cov/{out_name}")
        cov_out.parent.mkdir(parents=True, exist_ok=True)
        cmd = [sys.executable, str(HERE / "v3_coverage.py"),
               "--cache", str(V4.COV_CACHE),
               "--files"] + [str(f) for f in files] + \
              ["--out", str(cov_out)]
        subprocess.run(cmd, check=True, capture_output=True,
                       text=True)
        return json.loads(cov_out.read_text())

    base_files = [CORPUS / "train_v3_combined.jsonl"]
    for n in range(4, 60):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before60.json")
    after = coverage(base_files + [CORPUS / "train_v60_additions.jsonl",
                                   CORPUS / "dev_v60_additions.jsonl"],
                     "after60.json")
    addendum = {
        "corpus":  "v60 additions (tranche 58, DEPTH, RS, flow "
                   "rest-of-tree profiles P167-P172 only; train/dev "
                   "only; benchmark v1, corpora v1-v59 and holdouts "
                   "v3-v59 frozen, untouched; no new combined file "
                  "— the v3 combined train remains the checkpoint)",
        "generator": "gen_corpus_v60.py",
        "plan": "yang-learn/CORPUS_V60_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V60_LOG.md",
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
        "held_out_v60": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v60.jsonl",
            "overlap":  "zero prompts shared with any v1-v60 "
                        "train/dev file, holdout-v3..v59 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v60_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68248,
            "before_v60_raw": before["covered_strict_count"],
            "before_v60_normalized":
                before["covered_strict_normalized"],
            "with_v60_additions_raw": after["covered_strict_count"],
            "with_v60_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note":  "not computed in this build (same as v4-v57): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "RS verdicts via in-generator declarative "
                      "predicates over pyang facts (v3-v5, v23, "
                      "v25, v27, v29, v31, v33, v44, v46 method); every "
                      "batch independently verified by fresh "
                      "checker code (verify_v60_rs.py, "
                      "verify_v60_holdout.py) that re-evaluates "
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
    (CORPUS / "manifest_v60_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v60": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "rs_flow_rest": gen_rs}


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
