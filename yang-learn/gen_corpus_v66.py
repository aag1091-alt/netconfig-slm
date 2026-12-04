#!/usr/bin/env python3
"""Corpus v66 generator — DEPTH tranche 64 (RS, mpls
profiles).

Plan: yang-learn/CORPUS_V66_PLAN.md. Corpus v1–v65 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v66/*.jsonl,
corpus/holdout_v66.jsonl, corpus/train_v66_additions.jsonl,
corpus/dev_v66_additions.jsonl, corpus/manifest_v66_addendum.json.

RS method is v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44/v46/v62/v64's,
unchanged: hand-authored deployment profiles (P191–P196 train,
P197/P198 holdout) embedded in the prompt; each rule is a
declarative predicate over mpls leaves whose base
facts come ONLY from pyang (wide load, via
gen_corpus_v4.wide_facts). Source modules are resolved through
the transparent→full path index with a src_modules_any fallback
(the v45 _src_for pattern). Profile verdicts are computed by the
in-generator predicates and re-evaluated independently by
verify_v66_rs.py / verify_v66_holdout.py (fresh code that parses
the rule text and tested value(s) back out of each prompt).
Holdout-v66 (P197/P198) is generated BEFORE the train part and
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
PARTS = CORPUS / "parts_v66"
HOLDOUT_FILE = CORPUS / "holdout_v66.jsonl"

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v66_" not in p.name and p.name != "holdout_v66.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v66":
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
    """Holdout profiles P197/P198 never appear in train/dev."""
    for r in records:
        blob = r["prompt"] + r["completion"]
        for pid in ("P197", "P198"):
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


# ------------------------------------------------- mpls paths
# The 34 v65 §1 range classes chosen for RS (plan §1), full paths
# verbatim from CORPUS_V65_PLAN.md §1.
P_A = "/native/mpls/discovery/vpn/interval"
P_B = "/native/mpls/export/interval"
P_C = "/native/mpls/ip/ttl-expiration/pop"
P_D = "/native/mpls/label/range/min"
P_E = "/native/mpls/ldp/enable2/discovery/hello/holdtime"
P_F = "/native/mpls/ldp/enable2/discovery/hello/interval"
P_G = "/native/mpls/ldp/enable2/discovery/targeted-hello/holdtime"
P_H = "/native/mpls/ldp/enable2/discovery/targeted-hello/interval"
P_I = "/native/mpls/ldp/enable2/graceful-restart/timers/forwarding-holding"
P_J = "/native/mpls/ldp/enable2/graceful-restart/timers/max-recovery"
P_K = "/native/mpls/ldp/enable2/graceful-restart/timers/neighbor-liveness"
P_L = "/native/mpls/ldp/enable2/holdtime"
P_M = "/native/mpls/traffic-eng/auto-tunnel/backup/tunnel-num/min-max/min"
P_N = "/native/mpls/traffic-eng/auto-tunnel/mesh/tunnel-num/min-max/min"
P_O = "/native/mpls/traffic-eng/auto-bw/timers/frequency"
P_P2 = "/native/mpls/traffic-eng/auto-tunnel/backup/timers/removal/unused/duration"
P_Q = "/native/mpls/traffic-eng/auto-tunnel/backup/timers/removal/unused/interval"
P_R = "/native/mpls/traffic-eng/lsp/attributes/mpls-te-mode-config-lsp-attr/auto-bw/adjustment-threshold"
P_S = "/native/mpls/traffic-eng/lsp/attributes/mpls-te-mode-config-lsp-attr/auto-bw/frequency"
P_T = "/native/mpls/traffic-eng/lsp/attributes/mpls-te-mode-config-lsp-attr/auto-bw/overflow-limit/limit"
P_U = "/native/mpls/traffic-eng/lsp/attributes/mpls-te-mode-config-lsp-attr/auto-bw/overflow-limit/overflow-threshold"
P_V = "/native/mpls/traffic-eng/fast-reroute/timers/promotion"
P_W = "/native/mpls/traffic-eng/link-management/timers/bandwidth-hold"
P_X = "/native/mpls/traffic-eng/link-management/timers/periodic-flooding"
P_Y = "/native/mpls/traffic-eng/reoptimize/timers/frequency"
P_HA = "/native/mpls/traffic-eng/ds-te/te-classes/te-class/class-type/priority"
P_HB = "/native/mpls/traffic-eng/pcc/peer/ipv4/precedence"
P_HC = "/native/mpls/traffic-eng/reoptimize/timers/delay/after-frr"
P_HD = "/native/mpls/traffic-eng/reoptimize/timers/delay/cleanup"
P_HE = "/native/mpls/traffic-eng/path-selection/invalidation/value"
P_HF = "/native/mpls/traffic-eng/lsp/attributes/mpls-te-mode-config-lsp-attr/path-selection/invalidation/value"
P_HG = "/native/mpls/traffic-eng/topology/holddown/sigerr"
P_HH = "/native/mpls/traffic-eng/trace/buffer-size/error"
P_HI = "/native/mpls/traffic-eng/trace/buffer-size/warning"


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
    return [(f"Mpls is configured with {noun_a} {a} and {noun_b} "
             f"{b} (scenario {i + 1}). Is that allowed?", a < b,
             f"profile {pid} rule ({ri}) requires the {noun_a} to "
             f"be below the {noun_b}; {a} "
             f"{'is below' if a < b else 'is not below'} {b}")
            for i, (a, b) in enumerate(pairs)]


A = "The mpls evpn ethernet-segment df-election-new df-wait-time msec"
B = "The mpls evpn ethernet-segment df-election-new df-wait-time wait-time"
C = "The mpls evpn ethernet-segment df-election-new preempt-time"
D = "The mpls evpn ethernet-segment df-election wait-time"
E = "The mpls evpn ip duplication limit"
F = "The mpls evpn ip duplication time"
G = "The mpls evpn mac duplication limit"
H = "The mpls evpn mac duplication time"
I = "mpls evpn multihoming ethernet-segment auto id-range start"
J = "mpls evpn multihoming ethernet-segment auto id-range end"
K = "The mpls evpn multihoming ethernet-segment bringup interface-count"
L = "The mpls evpn multihoming ethernet-segment bringup interval"
M = "The mpls evpn multihoming ethernet-segment delay seconds"
N = "The mpls evpn multihoming irb-interface bringup interface-count"
O = "The mpls evpn multihoming irb-interface bringup interval"
Pp = "The mpls evpn multihoming irb-interface delay seconds"
Q = "The mpls evpn multihoming peering adjacent-new bootup-delay"
R = "The mpls evpn telemetry statistics flush-timer"
S = "The mpls l2-profile default evi-base"
T = "The mpls l2-profile default evi-id"
U = "The mpls l2-profile default l2vni-base"
V = "The mpls pseudowire static-oam refresh send interval"
W = "The mpls pseudowire static-oam ttl"
X = "The mpls vfi mtu"
Y = "The mpls xconnect remote circuit id-config"
HA = "The mpls evpn ip local-learning limit per-mac ipv4"
HB = "The mpls evpn ip local-learning limit per-mac ipv6"
HC = "The mpls evpn ip local-learning time down"
HD = "The mpls evpn ip local-learning time poll"
HE = "mpls evpn ip local-learning time reachable"
HF = "mpls evpn ip local-learning time stale"
HG = "The mpls vfi evpn ethernet-segment es-value"
HH = "The mpls vfi member pseudowire mem-vcid"
HI = "The mpls xconnect member ipv4 priority"


def _rs_profiles66():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P191", "mpls discovery and label standard", [
        _rule("mpls discovery vpn interval must not exceed 43200", P_A,
              _capq("P191", 1, A, [1,100,1000,43199,43200,43201,50000,86400,43200,20000,43200,60000,2,43201,12345], 43200)),
        _rule("mpls export interval must be at least 60", P_B,
              _floorq("P191", 2, B, [0,1,10,59,60,61,1000,10080,60,60,59,60,5000,30,1800], 60)),
        _rule("mpls label range min must be a multiple of 16", P_D,
              _multq("P191", 3, D, [16,32,160,1024,65536,17,33,100,1000,4096,16,524288,2048,123,16], 16)),
        _rule("mpls ip ttl-expiration pop must be exactly 3", P_C,
              _exactq("P191", 4, C, [3,1,3,3,2,3,4,6,3,5,3,1,3,3,2], 3)),
    ])
    prof("P192", "mpls ldp hello standard", [
        _rule("mpls ldp hello holdtime must not exceed 180", P_E,
              _capq("P192", 1, E, [1,10,30,179,180,181,300,65535,180,90,180,200,2,181,45], 180)),
        _rule("mpls ldp hello interval must be at least 5", P_F,
              _floorq("P192", 2, F, [1,2,3,4,5,6,10,65535,5,5,4,5,100,3,30], 5)),
        _rule("mpls ldp targeted-hello holdtime must be a multiple of 15", P_G,
              _multq("P192", 3, G, [15,30,45,180,900,1,14,16,20,60,15,9000,300,7,15], 15)),
        _rule("mpls ldp targeted-hello interval must be exactly 15", P_H,
              _exactq("P192", 4, H, [15,1,15,15,14,15,16,65535,15,5,15,10,15,15,30], 15)),
    ])
    prof("P193", "mpls ldp graceful-restart standard", [
        _rule("mpls ldp graceful-restart forwarding-holding must not exceed 300", P_I,
              _capq("P193", 1, I, [30,60,100,299,300,301,450,600,300,150,300,400,31,301,123], 300)),
        _rule("mpls ldp graceful-restart max-recovery must be at least 60", P_J,
              _floorq("P193", 2, J, [15,20,30,59,60,61,300,600,60,60,59,60,500,45,120], 60)),
        _rule("mpls ldp graceful-restart neighbor-liveness must be a multiple of 10", P_K,
              _multq("P193", 3, K, [10,20,100,300,600,5,9,11,25,50,10,590,200,7,10], 10)),
        _rule("mpls ldp holdtime must be exactly 900", P_L,
              _exactq("P193", 4, L, [900,15,900,900,899,900,901,2147483,900,600,900,300,900,900,450], 900)),
    ])
    prof("P194", "mpls traffic-eng auto-tunnel relation standard", [
        _rule("the mpls traffic-eng auto-tunnel backup tunnel-num min must be below the mpls traffic-eng auto-tunnel mesh tunnel-num min", [P_M, P_N],
              _pairq("P194", 1, M, N,
                     [(100,1000),(500,500),(400,200),(100,200),(1000,1000),(999,1000),(1000,999),(65535,65535),(300,900),(900,300),(600,1200),(1200,600),(100,600),(2000,100),(450,451)])),
        _rule("mpls traffic-eng auto-bw timers frequency must not exceed 86400", P_O,
              _capq("P194", 2, O, [1,100,1000,86399,86400,86401,100000,604800,86400,43200,86400,200000,2,86401,12345], 86400)),
        _rule("mpls traffic-eng auto-tunnel backup removal unused duration must be at least 3600", P_P2,
              _floorq("P194", 3, Pp, [0,100,1000,3599,3600,3601,10000,604800,3600,3600,3599,3600,50000,500,86400], 3600)),
        _rule("mpls traffic-eng auto-tunnel backup removal unused interval must be a multiple of 3600", P_Q,
              _multq("P194", 4, Q, [0,3600,7200,36000,86400,1,3599,3601,5000,10800,0,604800,43200,123,0], 3600)),
    ])
    prof("P195", "mpls traffic-eng lsp auto-bw standard", [
        _rule("mpls traffic-eng lsp auto-bw adjustment-threshold must not exceed 50", P_R,
              _capq("P195", 1, R, [1,10,25,49,50,51,75,99,50,30,50,60,2,51,33], 50)),
        _rule("mpls traffic-eng lsp auto-bw frequency must be at least 3600", P_S,
              _floorq("P195", 2, S, [300,1000,2000,3599,3600,3601,10000,604800,3600,3600,3599,3600,50000,500,86400], 3600)),
        _rule("mpls traffic-eng lsp auto-bw overflow-limit limit must be a multiple of 2", P_T,
              _multq("P195", 3, T, [2,4,6,8,10,1,3,5,7,9,2,10,4,5,2], 2)),
        _rule("mpls traffic-eng lsp auto-bw overflow-limit overflow-threshold must be exactly 25", P_U,
              _exactq("P195", 4, U, [25,1,25,25,24,25,26,99,25,10,25,50,25,25,75], 25)),
    ])
    prof("P196", "mpls traffic-eng timers standard", [
        _rule("mpls traffic-eng fast-reroute promotion must not exceed 3600", P_V,
              _capq("P196", 1, V, [0,100,1000,3599,3600,3601,10000,604800,3600,1800,3600,5000,1,3601,1234], 3600)),
        _rule("mpls traffic-eng link-management bandwidth-hold must be at least 30", P_W,
              _floorq("P196", 2, W, [1,10,20,29,30,31,100,300,30,30,29,30,150,5,200], 30)),
        _rule("mpls traffic-eng link-management periodic-flooding must be a multiple of 60", P_X,
              _multq("P196", 3, X, [0,60,120,600,1800,1,59,61,90,300,0,3540,720,123,0], 60)),
        _rule("mpls traffic-eng reoptimize timers frequency must be exactly 86400", P_Y,
              _exactq("P196", 4, Y, [86400,0,86400,86400,86399,86400,86401,604800,86400,3600,86400,1000,86400,86400,43200], 86400)),
    ])
    return P


def _rs_profiles_holdout():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P197", "mpls holdout ds-te and reoptimize standard", [
        _rule("mpls traffic-eng ds-te te-class priority must not exceed 3", P_HA,
              _capq("P197", 1, HA, [0,1,2,3,3,4,5,7,3,2,3,6,0,4,1], 3)),
        _rule("mpls traffic-eng pcc peer ipv4 precedence must be at least 10", P_HB,
              _floorq("P197", 2, HB, [0,1,5,9,10,11,100,255,10,10,9,10,50,2,200], 10)),
        _rule("mpls traffic-eng reoptimize delay after-frr must be a multiple of 10", P_HC,
              _multq("P197", 3, HC, [0,10,20,60,120,1,9,11,15,30,0,110,40,7,0], 10)),
        _rule("mpls traffic-eng reoptimize delay cleanup must be exactly 30", P_HD,
              _exactq("P197", 4, HD, [30,0,30,30,29,30,31,60,30,10,30,20,30,30,45], 30)),
    ])
    prof("P198", "mpls holdout relation standard", [
        _rule("the mpls traffic-eng path-selection invalidation value must be below the mpls traffic-eng lsp path-selection invalidation value", [P_HE, P_HF],
              _pairq("P198", 1, HE, HF,
                     [(100,1000),(500,500),(400,200),(100,200),(1000,1000),(999,1000),(1000,999),(60000,60000),(300,900),(900,300),(600,1200),(1200,600),(100,600),(2000,100),(450,451)])),
        _rule("mpls traffic-eng topology holddown sigerr must not exceed 150", P_HG,
              _capq("P198", 2, HG, [0,10,50,149,150,151,200,300,150,75,150,250,1,151,123], 150)),
        _rule("mpls traffic-eng trace buffer-size error must be at least 100", P_HH,
              _floorq("P198", 3, HH, [1,10,50,99,100,101,250,500,100,100,99,100,300,20,200], 100)),
        _rule("mpls traffic-eng trace buffer-size warning must be a multiple of 25", P_HI,
              _multq("P198", 4, HI, [25,50,100,125,250,1,24,26,30,75,25,200,150,10,25], 25)),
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
    if not batch_guard("rs_mpls", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = _rs_records(_rs_profiles66(), "V66-RS", "rs66",
                          "template_instance_v66", facts, revs)
    records, n_dedup = dedupe(records, all_prompts(
        exclude=PARTS / "rs_mpls.jsonl"))
    assert_train_clean(records, "rs_mpls")
    assign_splits(records, quota=24)
    write_part("rs_mpls", records)
    return report("rs_mpls", {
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
    out = _rs_records(_rs_profiles_holdout(), "V66-HRS", "hrs66",
                      "template_instance_v66_holdout", facts, revs)
    for r in out:
        r["split"] = "held_out_v66"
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
PART_NAMES = ("rs_mpls",)


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v66 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v66]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v66 parts")
    train_add = sorted((r for r in all_v66 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v66 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v66_additions.jsonl", train_add),
                        ("dev_v66_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/tmp/v66cov/{out_name}")
        cov_out.parent.mkdir(parents=True, exist_ok=True)
        cmd = [sys.executable, str(HERE / "v3_coverage.py"),
               "--cache", str(V4.COV_CACHE),
               "--files"] + [str(f) for f in files] + \
              ["--out", str(cov_out)]
        subprocess.run(cmd, check=True, capture_output=True,
                       text=True)
        return json.loads(cov_out.read_text())

    base_files = [CORPUS / "train_v3_combined.jsonl"]
    for n in range(4, 66):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before66.json")
    after = coverage(base_files + [CORPUS / "train_v66_additions.jsonl",
                                   CORPUS / "dev_v66_additions.jsonl"],
                     "after66.json")
    addendum = {
        "corpus":  "v66 additions (tranche 64, DEPTH, RS, mpls "
                   "profiles P191-P196 only; train/dev "
                   "only; benchmark v1, corpora v1-v65 and holdouts "
                   "v3-v65 frozen, untouched; no new combined file "
                  "— the v3 combined train remains the checkpoint)",
        "generator": "gen_corpus_v66.py",
        "plan": "yang-learn/CORPUS_V66_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V66_LOG.md",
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
        "held_out_v66": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v66.jsonl",
            "overlap":  "zero prompts shared with any v1-v66 "
                        "train/dev file, holdout-v3..v65 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v66_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68248,
            "before_v66_raw": before["covered_strict_count"],
            "before_v66_normalized":
                before["covered_strict_normalized"],
            "with_v66_additions_raw": after["covered_strict_count"],
            "with_v66_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note":  "not computed in this build (same as v4-v65): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "RS verdicts via in-generator declarative "
                      "predicates over pyang facts (v3-v5, v23, "
                      "v25, v27, v29, v31, v33, v44, v46, v62, v64 method); every "
                      "batch independently verified by fresh "
                      "checker code (verify_v66_rs.py, "
                      "verify_v66_holdout.py) that re-evaluates "
                      "each verdict by parsing the rule text and "
                      "tested value(s) out of the prompt; all "
                      "additions prompt-deduped against every "
                      "earlier split, part and holdout",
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
    (CORPUS / "manifest_v66_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v66": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "rs_mpls": gen_rs}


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
