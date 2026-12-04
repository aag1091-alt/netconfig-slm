#!/usr/bin/env python3
"""Corpus v51 generator — DEPTH tranche 49 (IV, policy application
headroom).

Plan: yang-learn/CORPUS_V51_PLAN.md. Corpus v1–v50 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v51/*.jsonl, corpus/instances_v51/,
corpus/holdout_v51.jsonl, corpus/train_v51_additions.jsonl,
corpus/dev_v51_additions.jsonl, corpus/manifest_v51_addendum.json.

Facts ONLY from pyang (wide load, via gen_corpus_v4.wide_facts);
verdicts ONLY from yangson against the scoped library
(scoped-library.json, unmodified — blocker B1 stands: BGP/RIP are
PM-only). Intended labels yangson disagrees with are DROPPED,
never relabeled. Holdout-v51 reservations (plan §2) are fixed in
this file's constants and the holdout is generated BEFORE the
train part.

The 144 classes are derived programmatically from the v49 sip
application templates (gen_corpus_v49.CLASSES): the 12 headroom
families share the sip shapes exactly — same chains with the
family segment substituted, same enumeration type texts, same
bad/valid value domains (plan §1, re-probed fresh 2026-12-03:
288 instances, all 144 classes GO). State building reuses
gen_corpus_v49.build_state (the chain-driven builder the v49
probes arbitrated). The classes are list-key vendor-conf leaves,
so this tranche is IV-only (v49 §1/§3 precedent).
"""
from __future__ import annotations

import copy
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "coverage"))
import gen_corpus_v4 as V4          # noqa: E402
import gen_corpus_v49 as M49        # noqa: E402  (templates + builder)

CORPUS = HERE / "corpus"
PARTS = CORPUS / "parts_v51"
INST = CORPUS / "instances_v51"
HOLDOUT_FILE = CORPUS / "holdout_v51.jsonl"
ROOT = V4.ROOT
MODEL = V4.MODEL
V4.INST = INST  # validate4 writes instance files under instances_v51

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v51_" not in p.name and p.name != "holdout_v51.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v51":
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


# ------------------------------------------------------------ reservations
# Plan §2: train names are the v26/v47/v49 TRAIN names; holdout names
# are NEW HOLDOUT51 names — never in any train record.
CM_CORE, CM_EDGE = "CM-CORE", "CM-EDGE"
PM_CORE, PM_EDGE = "PM-CORE", "PM-EDGE"
CM_HO, PM_HO = "CM-HOLDOUT51", "PM-HOLDOUT51"
HOLDOUT_MARKERS = ("HOLDOUT51",)


def assert_train_clean(records, where: str) -> None:
    for r in records:
        blob = r["prompt"] + r["completion"]
        for marker in HOLDOUT_MARKERS:
            if marker in blob:
                raise SystemExit(
                    f"{where}: record {r['id']} uses holdout "
                    f"marker {marker}")


# ------------------------------------------------------------ class table
# Derived from the v49 sip application templates (plan §1): the 12
# headroom families x both sides (match, match/not) x the 6 sip
# shapes = 144 classes. Every derived path was re-checked in the
# wide pyang supply (present, type identical, must/when-free) and
# re-probed with yangson before this generator was written.
HEADROOM_FAMILIES = (
    "citrix", "ip-camera", "jabber", "rtp",
    "surveillance-distribution", "telepresence-control",
    "telepresence-data", "telepresence-media", "vmware-view",
    "webex-meeting", "wyze-zero-client", "xmpp-client")


def _derive_classes() -> list[dict]:
    sip = [c for c in M49.CLASSES
           if c["app"] and "/sip-conf/" in c["rel"]]
    assert len(sip) == 12, len(sip)
    out = []
    for fam in HEADROOM_FAMILIES:
        fu = fam.replace("-", "_")
        for c in sip:
            d = copy.deepcopy(c)
            for k in ("cls", "transp", "full", "rel", "noun"):
                d[k] = d[k].replace("sip_conf_sip",
                                    f"{fu}_conf_{fu}") \
                           .replace("/sip-conf/sip/",
                                    f"/{fam}-conf/{fam}/")
            d["chain"] = [
                seg.replace("container:sip-conf",
                            f"container:{fam}-conf")
                   .replace("container:sip", f"container:{fam}")
                for seg in c["chain"]]
            d["cls"] = d["cls"].replace("policy49_", "policy51_")
            out.append(d)
    assert len(out) == 144, len(out)
    assert len({c["cls"] for c in out}) == 144
    return out


CLASSES = _derive_classes()
CLS_BY_NAME = {c["cls"]: c for c in CLASSES}

build_state = M49.build_state


def _pretty(state) -> str:
    return json.dumps(state, indent=1)


# ------------------------------------------------------------ IV records
def _iv_rec51(rid, cls, label, state, intended, violated, facts, revs,
              group, inst_subdir, origin) -> dict:
    return {
        "id": rid, "family": "instance_validity",
        "origin": origin,
        "scenario_group": group,
        "prompt": (f"Is this configuration instance valid against "
                   f"{MODEL}? Answer valid or invalid, and if invalid "
                   f"name the single rule it breaks.\n\n"
                   f"Instance ({label}):\n{_pretty(state)}"),
        "completion": ("Valid." if intended == "valid"
                       else f"Invalid — {violated}."),
        "fact": {"instance_ref": rid, "intended_verdict": intended,
                 "violated_rule": violated,
                 "expected_node": cls["node"],
                 "constraint_class": cls["cls"],
                 "instance_file": (f"instances_v51/{inst_subdir}/"
                                   f"{rid}-inst.json"),
                 "path": cls["transp"]},
        "source": M49._src_for(cls["transp"], facts, revs),
        "validation": None,
        "_instance": state}


def _fmt(v) -> str:
    return str(v)


def _iv_cases(cls, bad_values, valid_values, ctx):
    cases = []
    for bad in bad_values:
        cases.append((cls, f"policy with {cls['noun']} {_fmt(bad)}",
                      build_state(cls, bad, ctx), "invalid",
                      f"policy {cls['noun']} is {cls['type_text']}; "
                      f"{_fmt(bad)} is outside the constraint"))
    for good in valid_values:
        cases.append((cls, f"policy with {cls['noun']} {_fmt(good)}",
                      build_state(cls, good, ctx), "valid", None))
    return cases


def _iv_cases_train():
    cases = []
    for cls in CLASSES:
        # one bad + one valid per class (the v49 application sizing)
        cases += _iv_cases(cls, cls["train_bad"][:1],
                           cls["train_valid"][:1],
                           {"cm": CM_CORE, "pm": PM_CORE})
    return cases


def _iv_cases_holdout():
    cases = []
    for cls in CLASSES:
        cases += _iv_cases(cls, cls["holdout_bad"],
                           cls["holdout_valid"],
                           {"cm": CM_HO, "pm": PM_HO})
    return cases


# ------------------------------------------------------------ batches
def gen_iv(force: bool = False) -> dict:
    if not batch_guard("iv_policy_headroom", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = []
    for cls, label, state, intended, violated in _iv_cases_train():
        rid = f"V51-IV-{len(records) + 1:04d}"
        records.append(_iv_rec51(
            rid, cls, label, state, intended, violated, facts, revs,
            f"iv51:{cls['cls']}", "iv51", "template_instance_v51"))
    kept, drops = V4.validate4(records, "iv51")
    kept, n_dedup = dedupe(kept, all_prompts(
        exclude=PARTS / "iv_policy_headroom.jsonl"))
    assert_train_clean(kept, "iv_policy_headroom")
    assign_splits(kept, quota=16)
    write_part("iv_policy_headroom", kept)
    return report("iv_policy_headroom", {
        "generated": len(records), "yangson_drops": drops,
        "deduped": n_dedup, "final": len(kept),
        "verdicts": dict(Counter(
            r["fact"]["intended_verdict"] for r in kept)),
        "splits": dict(Counter(r["split"] for r in kept))})


# ------------------------------------------------------------ holdout-v51
def gen_holdout(force: bool = False) -> dict:
    if HOLDOUT_FILE.exists() and not force:
        print(f"holdout: file exists "
              f"({len(load_jsonl(HOLDOUT_FILE))} records) — skipping")
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    iv_recs = []
    for cls, label, state, intended, violated in _iv_cases_holdout():
        rid = f"V51-HIV-{len(iv_recs) + 1:03d}"
        r = _iv_rec51(rid, cls, label, state, intended, violated,
                      facts, revs, f"hiv51:{cls['cls']}",
                      "iv51_holdout", "template_instance_v51_holdout")
        r["split"] = "held_out_v51"
        iv_recs.append(r)
    iv_kept, iv_drops = V4.validate4(iv_recs, "iv51_holdout")
    prompts = all_prompts(exclude=HOLDOUT_FILE)
    kept, n_overlap = dedupe(iv_kept, prompts)
    if n_overlap:
        raise SystemExit(f"holdout overlap: {n_overlap} prompts "
                         f"collide with prior files")
    HOLDOUT_FILE.write_text(
        "".join(json.dumps(r) + "\n" for r in kept))
    return report("holdout", {
        "final": len(kept),
        "by_family": dict(Counter(r["family"] for r in kept)),
        "iv_drops": iv_drops, "overlap_dropped": n_overlap})


# ------------------------------------------------------------ finalize
PART_NAMES = ("iv_policy_headroom",)


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v51 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v51]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v51 parts")
    train_add = sorted((r for r in all_v51 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v51 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v51_additions.jsonl", train_add),
                        ("dev_v51_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/tmp/v51cov/{out_name}")
        cov_out.parent.mkdir(parents=True, exist_ok=True)
        cmd = [sys.executable, str(HERE / "v3_coverage.py"),
               "--cache", str(V4.COV_CACHE),
               "--files"] + [str(f) for f in files] + \
              ["--out", str(cov_out)]
        subprocess.run(cmd, check=True, capture_output=True,
                       text=True)
        return json.loads(cov_out.read_text())

    base_files = [CORPUS / "train_v3_combined.jsonl"]
    for n in range(4, 51):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before51.json")
    after = coverage(base_files + [CORPUS / "train_v51_additions.jsonl",
                                   CORPUS / "dev_v51_additions.jsonl"],
                     "after51.json")
    addendum = {
        "corpus": "v51 additions (tranche 49, DEPTH, IV only, "
                  "policy application headroom only; train/dev "
                  "only; benchmark v1, corpora v1-v50 and holdouts "
                  "v3-v50 frozen, untouched; no new combined file "
                  "— the v3 combined train remains the checkpoint)",
        "generator": "gen_corpus_v51.py",
        "plan": "yang-learn/CORPUS_V51_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V51_LOG.md",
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
        "held_out_v51": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v51.jsonl",
            "overlap": "zero prompts shared with any v1-v51 "
                       "train/dev file, holdout-v3..v50 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v51_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68248,
            "before_v51_raw": before["covered_strict_count"],
            "before_v51_normalized":
                before["covered_strict_normalized"],
            "with_v51_additions_raw": after["covered_strict_count"],
            "with_v51_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note": "not computed in this build (same as v4-v50): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "verdicts via yangson against the scoped "
                      "library (unmodified) for every IV record; "
                      "every batch independently verified by fresh "
                      "checker code (verify_v51_holdout.py, "
                      "verify_v51_iv.py); all additions "
                      "prompt-deduped against every earlier split, "
                      "part and holdout",
        "blockers": [
            "B1: Cisco-IOS-XE-bgp (and Cisco-IOS-XE-rip) are "
            "absent from the scoped yangson library, so no "
            "BGP/RIP instance could be arbitrated; BGP/RIP remain "
            "PM-only. Extending the library requires "
            "re-validating all prior verdicts and was NOT done. "
            "The same applies to Cisco-IOS-XE-isg: the 9 "
            "isg-class candidates in the v49 probe set were "
            "NO-GO (RawMemberError at /isg-class).",
            "VRF_DEF_MUST: static routes under ip/route/vrf "
            "require a full /native/vrf definition subtree to "
            "satisfy a cross-tree must; VRF route variants remain "
            "out of IV/SR/TE scope.",
            "NO_RENDERER: no deterministic CLI renderer exists "
            "for the new families, so PV was skipped for them. "
            "SR/TE and RS were also skipped in v51 by design: "
            "the application classes are list-key leaves (SR/TE "
            "needs keyed-entry edits, the v49 precedent) and RS "
            "targets numeric predicates only (enumeration classes "
            "excluded at plan time, the v50 precedent)."]}
    (CORPUS / "manifest_v51_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v51": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "iv_policy_headroom": gen_iv}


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
