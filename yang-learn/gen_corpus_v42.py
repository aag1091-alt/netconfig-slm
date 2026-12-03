#!/usr/bin/env python3
"""Corpus v42 generator — DEPTH tranche 40 (RS, SNMP rest-of-tree
profiles).

Plan: yang-learn/CORPUS_V42_PLAN.md. Corpus v1–v41 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v42/*.jsonl,
corpus/holdout_v42.jsonl, corpus/train_v42_additions.jsonl,
corpus/dev_v42_additions.jsonl, corpus/manifest_v42_addendum.json.

RS method is v23/v25/v27/v29/v31/v33/v36/v38/v40's, unchanged:
hand-authored deployment profiles (P103–P108 train, P109/P110
holdout) embedded in the prompt; each rule is a declarative
predicate over SNMP rest-of-tree leaves whose base facts come
ONLY from pyang (wide load, via gen_corpus_v4.wide_facts). The
v41 §1 paths are TRANSPARENT paths (choice/case segments elided);
source modules are resolved through the transparent→full path
index (the v41 _src_for pattern). Profile verdicts are computed
by the in-generator predicates and re-evaluated independently
by verify_v42_rs.py / verify_v42_holdout.py (fresh code that
parses the rule text and tested value(s) back out of each
prompt). Holdout-v42 (P109/P110) is generated BEFORE the train
part and its profile ids never appear in train/dev (asserted).
Every profile targets at least four DISTINCT leaves (the v23
P32 collision lesson).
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
PARTS = CORPUS / "parts_v42"
HOLDOUT_FILE = CORPUS / "holdout_v42.jsonl"

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v42_" not in p.name and p.name != "holdout_v42.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v42":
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
    """Holdout profiles P109/P110 never appear in train/dev."""
    for r in records:
        blob = r["prompt"] + r["completion"]
        for pid in ("P109", "P110"):
            if f"profile {pid}" in blob:
                raise SystemExit(
                    f"{where}: record {r['id']} uses holdout "
                    f"profile {pid}")


# ------------------------------------------------- source resolution
_TRANSP_INDEX: dict = {}


def _src_for(paths, facts, revs):
    """Resolve transparent paths to full schema paths (v41
    pattern), then take their source modules."""
    if not _TRANSP_INDEX:
        for full, f in facts.items():
            _TRANSP_INDEX.setdefault(f["transp"], full)
    fulls = []
    for p in paths:
        full = _TRANSP_INDEX.get(p)
        if full is None:
            return {"modules": V4.src_modules_any([p], revs)}
        fulls.append(full)
    return {"modules": V4.src_modules(fulls, facts, revs)}


# ------------------------------------------------------------ SNMP paths
# The 18 v41 §1 range classes, transparent paths verbatim from
# gen_corpus_v41.py's RANGE_SPECS (plan §1).
P_GCFG_ACL = ("/native/snmp-server/group/v3/security-level-list-config"
              "/access-config/standard-acl")
P_GCTX_ACL = ("/native/snmp-server/group/v3/security-level-list-context"
              "/access-config/standard-acl")
P_GLIST_ACL = ("/native/snmp-server/group/v3/security-level-list"
               "/access-config/standard-acl")
P_UAUTH_ACL = ("/native/snmp-server/user/names/v3/auth-config"
               "/access-config/standard-acl")
P_UAES_ACL = ("/native/snmp-server/user/names/v3/auth-config"
              "/priv-config/aes/access-config/standard-acl")
P_EAUTH_ACL = ("/native/snmp-server/user/names/v3/encrypted"
               "/auth-config/access-config/standard-acl")
P_EACL = ("/native/snmp-server/user/names/v3/encrypted"
          "/access-config/standard-acl")
P_EAES_ACL = ("/native/snmp-server/user/names/v3/encrypted"
              "/auth-config/priv-config/aes/access-config/standard-acl")
P_SIL = "/native/snmp-server/source-interface/informs/Loopback"
P_SIM = "/native/snmp-server/source-interface/informs/MFR"
P_SIC = "/native/snmp-server/source-interface/informs/CEM-ACR"
P_STL = "/native/snmp-server/source-interface/traps/Loopback"
P_STM = "/native/snmp-server/source-interface/traps/MFR"
P_STC = "/native/snmp-server/source-interface/traps/CEM-ACR"
P_TL = "/native/snmp-server/trap-source/Loopback"
P_TM = "/native/snmp-server/trap-source/MFR"
P_TC = "/native/snmp-server/trap-source/CEM-ACR"
P_TV = "/native/snmp-server/trap-source/Vlan"


def _rule(text, paths, questions):
    if isinstance(paths, str):
        paths = [paths]
    return {"text": text, "paths": paths, "questions": questions}


def _capq(pid, ri, noun, vals, cap):
    return [(f"{noun} is set to {v} (scenario {i + 1}). Is that "
             f"allowed?", v <= cap,
             f"profile {pid} rule ({ri}) caps {noun[4:]} at {cap}; "
             f"{v} {'is within the cap' if v <= cap else 'exceeds it'}")
            for i, v in enumerate(vals)]


def _floorq(pid, ri, noun, vals, floor):
    return [(f"{noun} is set to {v} (scenario {i + 1}). Is that "
             f"allowed?", v >= floor,
             f"profile {pid} rule ({ri}) requires {noun[4:]} of at "
             f"least {floor}; {v} "
             f"{'meets it' if v >= floor else 'is below it'}")
            for i, v in enumerate(vals)]


def _multq(pid, ri, noun, vals, mult):
    return [(f"{noun} is set to {v} (scenario {i + 1}). Is that "
             f"allowed?", v % mult == 0,
             f"profile {pid} rule ({ri}) requires {noun[4:]} to be "
             f"a multiple of {mult}; {v} "
             f"{'is one' if v % mult == 0 else 'is not one'}")
            for i, v in enumerate(vals)]


def _exactq(pid, ri, noun, vals, target):
    return [(f"{noun} is set to {v} (scenario {i + 1}). Is that "
             f"allowed?", v == target,
             f"profile {pid} rule ({ri}) requires {noun[4:]} of "
             f"exactly {target}; {v} "
             f"{'is ' + str(target) if v == target else 'is not ' + str(target)}")
            for i, v in enumerate(vals)]


def _pairq(pid, ri, noun_a, noun_b, pairs):
    return [(f"SNMP is configured with {noun_a} {a} and {noun_b} "
             f"{b} (scenario {i + 1}). Is that allowed?", a < b,
             f"profile {pid} rule ({ri}) requires the {noun_a} to "
             f"be below the {noun_b}; {a} "
             f"{'is below' if a < b else 'is not below'} {b}")
            for i, (a, b) in enumerate(pairs)]


GC = "The snmp-server group config standard-acl"
GX = "The snmp-server group context standard-acl"
GL = "The snmp-server group list standard-acl"
UA = "The snmp-server user auth-config standard-acl"
UE = "The snmp-server user aes standard-acl"
EA = "The snmp-server user encrypted auth-config standard-acl"
ET = "The snmp-server user encrypted standard-acl"
EE = "The snmp-server user encrypted aes standard-acl"
SIL = "The snmp-server source-interface informs Loopback"
SIM = "The snmp-server source-interface informs MFR"
SIC = "The snmp-server source-interface informs CEM-ACR"
STL = "The snmp-server source-interface traps Loopback"
STM = "The snmp-server source-interface traps MFR"
STC = "The snmp-server source-interface traps CEM-ACR"
TL = "The snmp-server trap-source Loopback"
TM = "The snmp-server trap-source MFR"
TC = "The snmp-server trap-source CEM-ACR"
TV = "The snmp-server trap-source Vlan"


def _rs_profiles42():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P103", "snmp rest group standard", [
        _rule("snmp-server group config standard-acl must not exceed 50", P_GCFG_ACL,
              _capq("P103", 1, GC, [1,5,10,25,49,50,51,60,75,99,50,49,50,80,51], 50)),
        _rule("snmp-server group context standard-acl must be at least 10", P_GCTX_ACL,
              _floorq("P103", 2, GX, [1,2,5,9,10,11,25,50,99,10,10,9,10,75,3], 10)),
        _rule("snmp-server group list standard-acl must not exceed 75", P_GLIST_ACL,
              _capq("P103", 3, GL, [1,10,25,50,74,75,76,80,90,99,75,75,74,75,85], 75)),
        _rule("snmp-server trap-source Vlan must not exceed 1000", P_TV,
              _capq("P103", 4, TV, [1,10,100,500,999,1000,1001,2000,4094,1000,500,1000,1500,2,1001], 1000)),
    ])
    prof("P104", "snmp rest user standard", [
        _rule("snmp-server user auth-config standard-acl must not exceed 50", P_UAUTH_ACL,
              _capq("P104", 1, UA, [2,6,12,30,48,50,52,65,80,99,50,48,50,70,52], 50)),
        _rule("snmp-server user aes standard-acl must be at least 20", P_UAES_ACL,
              _floorq("P104", 2, UE, [1,5,10,19,20,21,30,50,99,20,20,19,20,60,15], 20)),
        _rule("snmp-server user encrypted auth-config standard-acl must not exceed 60", P_EAUTH_ACL,
              _capq("P104", 3, EA, [1,10,20,40,59,60,61,70,90,99,60,60,59,60,75], 60)),
        _rule("snmp-server user encrypted standard-acl must be at least 5", P_EACL,
              _floorq("P104", 4, ET, [1,2,3,4,5,6,10,25,99,5,5,4,5,50,2], 5)),
    ])
    prof("P105", "snmp rest encrypted source standard", [
        _rule("snmp-server user encrypted aes standard-acl must not exceed 40", P_EAES_ACL,
              _capq("P105", 1, EE, [1,5,10,20,39,40,41,50,75,99,40,40,39,40,60], 40)),
        _rule("snmp-server source-interface informs Loopback must not exceed 100", P_SIL,
              _capq("P105", 2, SIL, [0,1,5,10,99,100,101,500,1000,2147483647,100,50,100,200,101], 100)),
        _rule("snmp-server source-interface informs MFR must be at least 10", P_SIM,
              _floorq("P105", 3, SIM, [0,1,5,9,10,11,50,100,2147483647,10,10,9,10,500,3], 10)),
        _rule("snmp-server source-interface informs CEM-ACR must not exceed 100", P_SIC,
              _capq("P105", 4, SIC, [0,1,5,10,99,100,101,150,200,255,100,50,100,120,101], 100)),
    ])
    prof("P106", "snmp rest traps standard", [
        _rule("snmp-server source-interface traps Loopback must be at least 100", P_STL,
              _floorq("P106", 1, STL, [0,1,10,50,99,100,101,500,1000,2147483647,100,100,99,100,250], 100)),
        _rule("snmp-server source-interface traps MFR must not exceed 500", P_STM,
              _capq("P106", 2, STM, [0,1,10,100,499,500,501,1000,5000,2147483647,500,250,500,750,501], 500)),
        _rule("snmp-server source-interface traps CEM-ACR must be at least 10", P_STC,
              _floorq("P106", 3, STC, [0,1,5,9,10,11,50,100,255,10,10,9,10,200,3], 10)),
        _rule("snmp-server trap-source Loopback must not exceed 1000", P_TL,
              _capq("P106", 4, TL, [0,1,10,100,999,1000,1001,5000,100000,2147483647,1000,500,1000,2000,1001], 1000)),
    ])
    prof("P107", "snmp rest trap-source standard", [
        _rule("snmp-server trap-source MFR must be at least 50", P_TM,
              _floorq("P107", 1, TM, [0,1,10,25,49,50,51,100,1000,2147483647,50,50,49,50,500], 50)),
        _rule("snmp-server trap-source CEM-ACR must not exceed 200", P_TC,
              _capq("P107", 2, TC, [0,1,10,50,199,200,201,220,255,200,100,200,210,5,201], 200)),
        _rule("snmp-server group config standard-acl must be at least 25", P_GCFG_ACL,
              _floorq("P107", 3, GC, [1,5,10,24,25,26,50,75,99,25,25,24,25,60,15], 25)),
        _rule("snmp-server user auth-config standard-acl must be a multiple of 5", P_UAUTH_ACL,
              _multq("P107", 4, UA, [5,10,15,25,50,95,1,2,3,7,5,20,9,40,99], 5)),
    ])
    prof("P108", "snmp rest relation standard", [
        _rule("the snmp-server trap-source Loopback must be below the snmp-server trap-source Vlan", [P_TL, P_TV],
              _pairq("P108", 1, "snmp-server trap-source Loopback", "snmp-server trap-source Vlan",
                     [(0,4094),(100,100),(50,10),(0,1),(10,10),(10,11),(11,10),(1000,1000),(5,500),(500,5),(100,200),(200,100),(0,2048),(2048,0),(42,43)])),
        _rule("snmp-server group list standard-acl must be a multiple of 3", P_GLIST_ACL,
              _multq("P108", 2, GL, [3,6,9,12,99,1,2,4,5,7,3,15,8,30,98], 3)),
        _rule("snmp-server user encrypted aes standard-acl must be at least 15", P_EAES_ACL,
              _floorq("P108", 3, EE, [1,5,10,14,15,16,25,50,99,15,15,14,15,60,7], 15)),
        _rule("snmp-server source-interface traps Loopback must be exactly 42", P_STL,
              _exactq("P108", 4, STL, [42,0,42,42,41,42,43,100,42,1,42,2147483647,42,42,1000], 42)),
    ])
    return P


def _rs_profiles_holdout():
    P = []
    def prof(pid, title, rules):
        P.append({"pid": pid, "title": title, "rules": rules})
    prof("P109", "snmp rest reserved standard", [
        _rule("snmp-server group context standard-acl must not exceed 30", P_GCTX_ACL,
              _capq("P109", 1, GX, [1,5,10,20,29,30,31,50,75,99,30,30,29,30,45], 30)),
        _rule("snmp-server user aes standard-acl must not exceed 45", P_UAES_ACL,
              _capq("P109", 2, UE, [1,5,10,25,44,45,46,60,80,99,45,45,44,45,70], 45)),
        _rule("snmp-server source-interface informs MFR must not exceed 250", P_SIM,
              _capq("P109", 3, SIM, [0,1,10,100,249,250,251,500,1000,2147483647,250,125,250,300,251], 250)),
        _rule("snmp-server trap-source MFR must be at least 200", P_TM,
              _floorq("P109", 4, TM, [0,1,10,100,199,200,201,500,1000,2147483647,200,200,199,200,750], 200)),
    ])
    prof("P110", "snmp rest holdout relation standard", [
        _rule("the snmp-server source-interface informs Loopback must be below the snmp-server source-interface traps Loopback", [P_SIL, P_STL],
              _pairq("P110", 1, "snmp-server source-interface informs Loopback", "snmp-server source-interface traps Loopback",
                     [(0,2147483647),(100,100),(50,10),(0,1),(10,10),(10,11),(11,10),(1000,1000),(5,500),(500,5),(100,200),(200,100),(0,4242),(4242,0),(7,8)])),
        _rule("snmp-server user encrypted standard-acl must not exceed 35", P_EACL,
              _capq("P110", 2, ET, [1,5,10,20,34,35,36,50,75,99,35,35,34,35,55], 35)),
        _rule("snmp-server group list standard-acl must be at least 40", P_GLIST_ACL,
              _floorq("P110", 3, GL, [1,5,10,39,40,41,50,75,99,40,40,39,40,60,20], 40)),
        _rule("snmp-server trap-source CEM-ACR must be a multiple of 10", P_TC,
              _multq("P110", 4, TC, [10,20,50,100,250,0,1,5,9,15,10,40,7,60,99], 10)),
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
    if not batch_guard("rs_snmp_rest", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = _rs_records(_rs_profiles42(), "V42-RS", "rs42",
                          "template_instance_v42", facts, revs)
    records, n_dedup = dedupe(records, all_prompts(
        exclude=PARTS / "rs_snmp_rest.jsonl"))
    assert_train_clean(records, "rs_snmp_rest")
    assign_splits(records, quota=24)
    write_part("rs_snmp_rest", records)
    return report("rs_snmp_rest", {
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
    out = _rs_records(_rs_profiles_holdout(), "V42-HRS", "hrs42",
                      "template_instance_v42_holdout", facts, revs)
    for r in out:
        r["split"] = "held_out_v42"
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
PART_NAMES = ("rs_snmp_rest",)


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v42 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v42]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v42 parts")
    train_add = sorted((r for r in all_v42 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v42 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v42_additions.jsonl", train_add),
                        ("dev_v42_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/tmp/v42cov/{out_name}")
        cov_out.parent.mkdir(parents=True, exist_ok=True)
        cmd = [sys.executable, str(HERE / "v3_coverage.py"),
               "--cache", str(V4.COV_CACHE),
               "--files"] + [str(f) for f in files] + \
              ["--out", str(cov_out)]
        subprocess.run(cmd, check=True, capture_output=True,
                       text=True)
        return json.loads(cov_out.read_text())

    base_files = [CORPUS / "train_v3_combined.jsonl"]
    for n in range(4, 42):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before42.json")
    after = coverage(base_files + [CORPUS / "train_v42_additions.jsonl",
                                   CORPUS / "dev_v42_additions.jsonl"],
                     "after42.json")
    addendum = {
        "corpus":  "v42 additions (tranche 40, DEPTH, RS, SNMP "
                   "rest-of-tree profiles P103-P108 only; train/dev "
                   "only; benchmark v1, corpora v1-v41 and holdouts "
                    "v3-v41 frozen, untouched; no new combined file "
                  "— the v3 combined train remains the checkpoint)",
        "generator": "gen_corpus_v42.py",
        "plan": "yang-learn/CORPUS_V42_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V42_LOG.md",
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
        "held_out_v42": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v42.jsonl",
            "overlap":  "zero prompts shared with any v1-v42 "
                        "train/dev file, holdout-v3..v41 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v42_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68248,
            "before_v42_raw": before["covered_strict_count"],
            "before_v42_normalized":
                before["covered_strict_normalized"],
            "with_v42_additions_raw": after["covered_strict_count"],
            "with_v42_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note":  "not computed in this build (same as v4-v41): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "RS verdicts via in-generator declarative "
                      "predicates over pyang facts (v3-v5, v23, "
                      "v25, v27, v29, v31, v33, v40 method); every "
                      "batch independently verified by fresh "
                      "checker code (verify_v42_rs.py, "
                      "verify_v42_holdout.py) that re-evaluates "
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
    (CORPUS / "manifest_v42_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v42": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "rs_snmp_rest": gen_rs}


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
