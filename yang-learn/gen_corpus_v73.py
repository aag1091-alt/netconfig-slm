#!/usr/bin/env python3
"""Corpus v73 generator — DEPTH tranche 71 (RS, monitor profiles).

Plan: yang-learn/CORPUS_V73_PLAN.md. Corpus v1–v72 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v73/*.jsonl,
corpus/holdout_v73.jsonl, corpus/train_v73_additions.jsonl,
corpus/dev_v73_additions.jsonl, corpus/manifest_v73_addendum.json.

RS method is v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44/v46/v62/
v64/v66/v68/v70's, unchanged: hand-authored deployment profiles
(P215–P220 train, P221/P222 holdout) embedded in the prompt; each
rule is a declarative predicate over monitor leaves whose
base facts come ONLY from pyang (wide load, via
gen_corpus_v4.wide_facts). Source modules are resolved through
the transparent→full path index with a src_modules_any fallback
(the v45 _src_for pattern). Profile verdicts are computed by the
in-generator predicates and re-evaluated independently by
verify_v73_rs.py / verify_v73_holdout.py (fresh code that parses
the rule text and tested value(s) back out of each prompt).
Holdout-v73 (P221/P222) is generated BEFORE the train part and
its profile ids never appear in train/dev (asserted). Every
profile targets at least four DISTINCT leaves (the v23 P32
collision lesson). Supply note (plan §1): the v72 GO set carries
68 range classes, so the 34 chosen leaves are leaf-disjoint — no
leaf is reused anywhere in this tranche. Every profile targets at
least four DISTINCT leaves.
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
PARTS = CORPUS / "parts_v73"
HOLDOUT_FILE = CORPUS / "holdout_v73.jsonl"

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v73_" not in p.name and p.name != "holdout_v73.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v73":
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
    """Holdout profiles P221/P222 never appear in train/dev."""
    for r in records:
        blob = r["prompt"] + r["completion"]
        for pid in ("P221", "P222"):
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


# ------------------------------------------------- monitor paths
# The 34 chosen v72 §1 range classes (plan §1), full paths verbatim
# from CORPUS_V72_PLAN.md §1.
P_A = "/native/monitor/event-trace/crypto/ikev2/error/size"
P_B = "/native/monitor/event-trace/crypto/ikev2/error/stacktrace/depth"
P_C = "/native/monitor/event-trace/crypto/ipsec/event/size"
P_D = "/native/monitor/event-trace/crypto/ikev2/event/stacktrace/depth"
P_E = "/native/monitor/event-trace/dmvpn/crypto-options/crypto/size"
P_F = "/native/monitor/event-trace/dmvpn/nhrp/error-options/error/size"
P_G = "/native/monitor/event-trace/dmvpn/tunnel-options/tunnel/size"
P_H = "/native/monitor/event-trace/flexvpn/crypto-options/crypto/stacktrace/depth"
P_I = "/native/monitor/event-trace/gdoi/coop/size"
P_J = "/native/monitor/event-trace/gdoi/rekey/size"
P_K = "/native/monitor/event-trace/tunnel/tunnel-options/size"
P_L = "/native/monitor/event-trace/tunnel/tunnel-options/stacktrace/depth"
P_M = "/native/monitor/session/id"
P_N = "/native/monitor/session/source/vlan/vlan"
P_O = "/native/monitor/session/type/erspan-source/destination/mtu"
P_P = "/native/monitor/session/type/erspan-source/destination/ip/ttl"
P_Q = "/native/monitor/event-trace/eigrp/perf-events-options/perf-events/size"
P_R = "/native/monitor/event-trace/flexvpn/tunnel-options/tunnel/size"
P_S = "/native/monitor/drop/match/ip/threshold-count"
P_T = "/native/monitor/drop/match/ip/interval"
P_U = "/native/monitor/event-trace/eigrp/perf-events-options/perf-events/rate-limiting"
P_V = "/native/monitor/session/type/erspan-source/destination/erspan-id"
P_W = "/native/monitor/session/type/erspan-destination/source/erspan-id"
P_X = "/native/monitor/session/type/erspan-source/destination/ip/dscp"
P_Y = "/native/monitor/session/type/erspan-source/filter/sgt"
P_Z = "/native/monitor/event-trace/isis/adj-trace/adj/size"
P_AA = "/native/monitor/event-trace/isis/sr-trace/sr/size"
P_AB = "/native/monitor/session/filter/vlan/id"
P_AC = "/native/monitor/session/source/vlan-list/vlan_set"
P_AD = "/native/monitor/event-trace/gdoi/infra/size"
P_AE = "/native/monitor/event-trace/gdoi/registration/size"
P_AF = "/native/monitor/session/type/local/source/vlan/vlan1"
P_AG = "/native/monitor/session/type/erspan-source/source/vlan/vlan1"
P_AH = "/native/monitor/event-trace/crypto/ipsec/exception/stacktrace/depth"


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
    return [(f"Monitor is configured with {noun_a} {a} and "
             f"{noun_b} {b} (scenario {i + 1}). Is that allowed?",
             a < b,
             f"profile {pid} rule ({ri}) requires the {noun_a} to "
             f"be below the {noun_b}; {a} "
             f"{'is below' if a < b else 'is not below'} {b}")
            for i, (a, b) in enumerate(pairs)]


A = "The monitor ikev2 error size"
B = "The monitor ikev2 error stacktrace depth"
C = "The monitor ipsec event size"
D = "The monitor ikev2 event stacktrace depth"
E = "The monitor dmvpn crypto size"
F = "The monitor dmvpn nhrp error size"
G = "The monitor dmvpn tunnel size"
H = "The monitor flexvpn crypto stacktrace depth"
I = "The monitor gdoi coop size"
J = "The monitor gdoi rekey size"
K = "The monitor tunnel-options size"
L = "The monitor tunnel stacktrace depth"
M = "The monitor session id"
N = "The monitor session source vlan"
O = "The monitor erspan-source destination mtu"
Pp = "The monitor erspan-source destination ip ttl"
Q = "monitor event-trace eigrp perf-events size"
R = "monitor event-trace flexvpn tunnel size"
S = "The monitor drop match ip threshold-count"
T = "The monitor drop match ip interval"
U = "The monitor eigrp perf-events rate-limiting"
V = "The monitor erspan-source destination erspan-id"
W = "The monitor erspan-destination source erspan-id"
X = "The monitor erspan-source destination ip dscp"
Y = "The monitor erspan-source filter sgt"
Z = "The monitor isis adj-trace size"
AA = "The monitor isis sr-trace size"
AB = "The monitor session filter vlan id"
AC = "The monitor session source vlan-list vlan-set"
AD = "monitor gdoi infra size"
AE = "monitor gdoi registration size"
AF = "The monitor local source vlan value"
AG = "The monitor erspan-source source vlan value"
AH = "The monitor ipsec exception stacktrace depth"


def _rs_profiles73():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P215", "monitor event-trace crypto standard", [
        _rule("monitor ikev2 error size must not exceed 500000", P_A,
              _capq("P215", 1, A, [1,1000,10000,499999,500000,500001,750000,1000000,500000,250000,500000,600000,2,500001,123456], 500000)),
        _rule("monitor ikev2 error stacktrace depth must be at least 4", P_B,
              _floorq("P215", 2, B, [1,2,3,4,5,8,16,4,4,3,4,12,1,6,10], 4)),
        _rule("monitor ipsec event size must be a multiple of 1000", P_C,
              _multq("P215", 3, C, [1000,2000,10000,100000,1000000,1,999,1001,5000,50000,1000,123000,3000,123,1000], 1000)),
        _rule("monitor ikev2 event stacktrace depth must be exactly 8", P_D,
              _exactq("P215", 4, D, [8,1,8,8,7,8,9,16,8,4,8,12,8,8,2], 8)),
    ])
    prof("P216", "monitor dmvpn and flexvpn standard", [
        _rule("monitor dmvpn crypto size must not exceed 750000", P_E,
              _capq("P216", 1, E, [1,1000,10000,749999,750000,750001,900000,1000000,750000,500000,750000,800000,2,750001,123456], 750000)),
        _rule("monitor dmvpn nhrp error size must be at least 1000", P_F,
              _floorq("P216", 2, F, [1,10,100,999,1000,1001,10000,1000000,1000,1000,999,1000,5000,2,50000], 1000)),
        _rule("monitor dmvpn tunnel size must be a multiple of 10000", P_G,
              _multq("P216", 3, G, [10000,20000,100000,1000000,50000,1,9999,10001,5000,500000,10000,123000,30000,12345,10000], 10000)),
        _rule("monitor flexvpn crypto stacktrace depth must be exactly 12", P_H,
              _exactq("P216", 4, H, [12,1,12,12,11,12,13,16,12,6,12,8,12,12,2], 12)),
    ])
    prof("P217", "monitor gdoi and tunnel standard", [
        _rule("monitor gdoi coop size must not exceed 250000", P_I,
              _capq("P217", 1, I, [1,1000,10000,249999,250000,250001,500000,1000000,250000,100000,250000,300000,2,250001,123456], 250000)),
        _rule("monitor gdoi rekey size must be at least 5000", P_J,
              _floorq("P217", 2, J, [1,100,1000,4999,5000,5001,10000,1000000,5000,5000,4999,5000,50000,10,20000], 5000)),
        _rule("monitor tunnel-options size must be a multiple of 5000", P_K,
              _multq("P217", 3, K, [5000,10000,50000,100000,1000000,1,4999,5001,25000,250000,5000,123000,15000,123,5000], 5000)),
        _rule("monitor tunnel stacktrace depth must be exactly 4", P_L,
              _exactq("P217", 4, L, [4,1,4,4,3,4,5,16,4,2,4,8,4,4,6], 4)),
    ])
    prof("P218", "monitor session standard", [
        _rule("monitor session id must not exceed 32", P_M,
              _capq("P218", 1, M, [1,2,10,31,32,33,50,66,32,16,32,40,3,33,20], 32)),
        _rule("monitor session source vlan must be at least 100", P_N,
              _floorq("P218", 2, N, [1,10,50,99,100,101,1000,4094,100,100,99,100,2000,2,500], 100)),
        _rule("monitor erspan-source destination mtu must be a multiple of 100", P_O,
              _multq("P218", 3, O, [1000,2000,3000,9000,500,176,199,201,1500,5000,1000,6000,700,1234,1000], 100)),
        _rule("monitor erspan-source destination ip ttl must be exactly 64", P_P,
              _exactq("P218", 4, Pp, [64,2,64,64,63,64,65,255,64,32,64,128,64,64,10], 64)),
    ])
    prof("P219", "monitor relation standard", [
        _rule("the monitor event-trace eigrp perf-events size must be below the monitor event-trace flexvpn tunnel size", [P_Q, P_R],
              _pairq("P219", 1, Q, R,
                     [(1,1000),(1000,1000),(500,100),(100,900),(1000000,1000000),(1000,1001),(1001,1000),(1,1000000),(2000,5000),(5000,2000),(300,3000),(3000,300),(250,350),(900000,1000),(4000,4001)])),
        _rule("monitor drop match ip threshold-count must not exceed 1000000", P_S,
              _capq("P219", 2, S, [1,1000,10000,999999,1000000,1000001,5000000,4294967295,1000000,500000,1000000,2000000,2,1000001,123456], 1000000)),
        _rule("monitor drop match ip interval must be at least 10", P_T,
              _floorq("P219", 3, T, [0,1,5,9,10,11,100,4294967295,10,10,9,10,1000,0,500], 10)),
        _rule("monitor eigrp perf-events rate-limiting must be exactly 50", P_U,
              _exactq("P219", 4, U, [50,1,50,50,49,50,51,100,50,25,50,75,50,50,10], 50)),
    ])
    prof("P220", "monitor erspan standard", [
        _rule("monitor erspan-source destination erspan-id must not exceed 512", P_V,
              _capq("P220", 1, V, [1,10,100,511,512,513,1000,1023,512,256,512,600,2,513,300], 512)),
        _rule("monitor erspan-destination source erspan-id must be at least 100", P_W,
              _floorq("P220", 2, W, [1,10,50,99,100,101,500,1023,100,100,99,100,512,2,200], 100)),
        _rule("monitor erspan-source destination ip dscp must be a multiple of 8", P_X,
              _multq("P220", 3, X, [0,8,16,24,32,40,48,56,1,7,9,63,0,8,16], 8)),
        _rule("monitor erspan-source filter sgt must be exactly 1000", P_Y,
              _exactq("P220", 4, Y, [1000,0,1000,1000,999,1000,1001,65535,1000,500,1000,2000,1000,1000,100], 1000)),
    ])
    return P


def _rs_profiles_holdout():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P221", "monitor holdout standard", [
        _rule("monitor isis adj-trace size must not exceed 600000", P_Z,
              _capq("P221", 1, Z, [1,1000,10000,599999,600000,600001,800000,1000000,600000,300000,600000,700000,2,600001,123456], 600000)),
        _rule("monitor isis sr-trace size must be at least 2000", P_AA,
              _floorq("P221", 2, AA, [1,100,1000,1999,2000,2001,10000,1000000,2000,2000,1999,2000,20000,10,5000], 2000)),
        _rule("monitor session filter vlan id must be a multiple of 100", P_AB,
              _multq("P221", 3, AB, [100,200,1000,4000,500,1,99,101,300,2000,100,4094,700,123,100], 100)),
        _rule("monitor session source vlan-list vlan-set must be exactly 2000", P_AC,
              _exactq("P221", 4, AC, [2000,1,2000,2000,1999,2000,2001,4094,2000,1000,2000,3000,2000,2000,100], 2000)),
    ])
    prof("P222", "monitor holdout relation standard", [
        _rule("the monitor gdoi infra size must be below the monitor gdoi registration size", [P_AD, P_AE],
              _pairq("P222", 1, AD, AE,
                     [(1,1000),(1000,1000),(500,100),(100,900),(1000000,1000000),(1000,1001),(1001,1000),(1,1000000),(2000,5000),(5000,2000),(300,3000),(3000,300),(250,350),(900000,1000),(4000,4001)])),
        _rule("monitor local source vlan value must not exceed 2000", P_AF,
              _capq("P222", 2, AF, [1,100,1000,1999,2000,2001,3000,4094,2000,1000,2000,2500,2,2001,1234], 2000)),
        _rule("monitor erspan-source source vlan value must be at least 500", P_AG,
              _floorq("P222", 3, AG, [1,100,400,499,500,501,1000,4094,500,500,499,500,2000,10,750], 500)),
        _rule("monitor ipsec exception stacktrace depth must be exactly 16", P_AH,
              _exactq("P222", 4, AH, [16,1,16,16,15,16,2,8,16,4,16,12,16,16,3], 16)),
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
    if not batch_guard("rs_monitor", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = _rs_records(_rs_profiles73(), "V73-RS", "rs73",
                          "template_instance_v73", facts, revs)
    records, n_dedup = dedupe(records, all_prompts(
        exclude=PARTS / "rs_monitor.jsonl"))
    assert_train_clean(records, "rs_monitor")
    assign_splits(records, quota=24)
    write_part("rs_monitor", records)
    return report("rs_monitor", {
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
    out = _rs_records(_rs_profiles_holdout(), "V73-HRS", "hrs73",
                      "template_instance_v73_holdout", facts, revs)
    for r in out:
        r["split"] = "held_out_v73"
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
PART_NAMES = ("rs_monitor",)


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v73 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v73]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v73 parts")
    train_add = sorted((r for r in all_v73 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v73 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v73_additions.jsonl", train_add),
                        ("dev_v73_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/tmp/v73cov/{out_name}")
        cov_out.parent.mkdir(parents=True, exist_ok=True)
        cmd = [sys.executable, str(HERE / "v3_coverage.py"),
               "--cache", str(V4.COV_CACHE),
               "--files"] + [str(f) for f in files] + \
              ["--out", str(cov_out)]
        subprocess.run(cmd, check=True, capture_output=True,
                       text=True)
        return json.loads(cov_out.read_text())

    base_files = [CORPUS / "train_v3_combined.jsonl"]
    for n in range(4, 73):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before73.json")
    after = coverage(base_files + [CORPUS / "train_v73_additions.jsonl",
                                   CORPUS / "dev_v73_additions.jsonl"],
                     "after73.json")
    addendum = {
        "corpus":  "v73 additions (tranche 71, DEPTH, RS, "
                   "monitor profiles P215-P220 only; "
                   "train/dev only; benchmark v1, corpora v1-v72 "
                   "and holdouts v3-v72 frozen, untouched; no new "
                   "combined file — the v3 combined train remains "
                   "the checkpoint)",
        "generator": "gen_corpus_v73.py",
        "plan": "yang-learn/CORPUS_V73_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V73_LOG.md",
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
        "held_out_v73": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v73.jsonl",
            "overlap":  "zero prompts shared with any v1-v73 "
                        "train/dev file, holdout-v3..v72 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v73_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68248,
            "before_v73_raw": before["covered_strict_count"],
            "before_v73_normalized":
                before["covered_strict_normalized"],
            "with_v73_additions_raw": after["covered_strict_count"],
            "with_v73_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note":  "not computed in this build (same as v4-v72): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "RS verdicts via in-generator declarative "
                      "predicates over pyang facts (v3-v5, v23, "
                      "v25, v27, v29, v31, v33, v44, v46, v62, v64, "
                      "v66, v68, v70 method); every batch independently "
                      "verified by fresh checker code "
                      "(verify_v73_rs.py, verify_v73_holdout.py) "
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
            "(probed 2026-12-04 in v61/v65). Extending the library requires "
            "re-validating all prior verdicts and was NOT done.",
            "VRF_DEF_MUST: static routes under ip/route/vrf "
            "require a full /native/vrf definition subtree to "
            "satisfy a cross-tree must; VRF route variants remain "
            "out of IV/SR/TE scope.",
            "NO_RENDERER: no deterministic CLI renderer exists "
            "for the new families, so PV was skipped for them."]}
    (CORPUS / "manifest_v73_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v73": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "rs_monitor": gen_rs}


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
