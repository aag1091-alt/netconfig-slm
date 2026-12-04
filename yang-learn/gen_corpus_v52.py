#!/usr/bin/env python3
"""Corpus v52 generator — DEPTH tranche 50 (SR/TE, policy SR/TE
headroom).

Plan: yang-learn/CORPUS_V52_PLAN.md. Corpus v1–v51 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v52/*.jsonl, corpus/instances_v52/,
corpus/holdout_v52.jsonl, corpus/train_v52_additions.jsonl,
corpus/dev_v52_additions.jsonl, corpus/manifest_v52_addendum.json.

Facts ONLY from pyang (wide load, via gen_corpus_v4.wide_facts);
verdicts ONLY from yangson against the scoped library
(scoped-library.json, unmodified — blocker B1 stands: BGP/RIP are
PM-only). SR/TE records are validated at generation by the
transparent-path applier (gen_corpus_v4.apply_edit). Intended
labels yangson disagrees with are DROPPED, never relabeled.
Holdout-v52 reservations (plan §2) are fixed in this file's
constants and the holdout is generated BEFORE the train part.

The 26 classes are the v49 generation classes that pass the
v49 §3 SR/TE eligibility filter (plain, non-key, non-choice,
excluding the event activate precedence class) and were NOT used
by v49 SR/TE (plan §1, measured 2026-12-03; all 26 probed
apply-clean on set/add/unset pre-generation). State building,
value pools and the companion/remove-leaf helpers are reused
from gen_corpus_v49 (the chain-driven builder the v49 probes
arbitrated).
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
import gen_corpus_v49 as M49        # noqa: E402  (classes + builders)

CORPUS = HERE / "corpus"
PARTS = CORPUS / "parts_v52"
INST = CORPUS / "instances_v52"
HOLDOUT_FILE = CORPUS / "holdout_v52.jsonl"
ROOT = V4.ROOT
MODEL = V4.MODEL
V4.INST = INST  # validate4 writes instance files under instances_v52

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v52_" not in p.name and p.name != "holdout_v52.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v52":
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
# are NEW HOLDOUT52 names — never in any train record.
CM_CORE, CM_EDGE = "CM-CORE", "CM-EDGE"
PM_CORE, PM_EDGE = "PM-CORE", "PM-EDGE"
CM_HO, PM_HO = "CM-HOLDOUT52", "PM-HOLDOUT52"
HOLDOUT_MARKERS = ("HOLDOUT52",)


def assert_train_clean(records, where: str) -> None:
    for r in records:
        blob = r["prompt"] + r["completion"]
        for marker in HOLDOUT_MARKERS:
            if marker in blob:
                raise SystemExit(
                    f"{where}: record {r['id']} uses holdout "
                    f"marker {marker}")


# ------------------------------------------------------------ class table
# Plan §1: the 26 remaining SR/TE-eligible plain v49 classes, in
# gen_corpus_v49.CLASSES order. Op rotation by index: 0=set,
# 1=add, 2=unset (9 set / 9 add / 8 unset).
_USED49 = set(M49.SET_RELS + M49.ADD_RELS + M49.UNSET_RELS)


def _derive_classes() -> list[dict]:
    out = []
    for c in M49.CLASSES:
        if c["app"] or c.get("key_target") or c.get("choice_form"):
            continue
        if "activate/service-template-config/precedence" in c["rel"]:
            continue
        if c["rel"] in _USED49:
            continue
        out.append(c)
    assert len(out) == 26, len(out)
    return out


CLASSES = _derive_classes()
OPS = {c["rel"]: ("set", "add", "unset")[i % 3]
       for i, c in enumerate(CLASSES)}

build_state = M49.build_state
CMQ = M49.CMQ
P_CM = M49.P_CM


def _pretty(state) -> str:
    return json.dumps(state, indent=1)


def _fmt(v) -> str:
    return str(v)


def _wrap(cls, v):
    return [v] if cls["kind"] == "leaf-list" else v


# ------------------------------------------------------------ SR/TE pairs
def _srte_pair52(sr_id, te_id, template, variant, sentence, before,
                 after, edits, edited_full, facts, revs,
                 inst_subdir, origin, group_prefix):
    group = f"{group_prefix}:{template}:v{variant}"
    state_txt = _pretty(before)
    bmap, amap = V4._leaf_map(before), V4._leaf_map(after)
    changed = sorted(p for p in set(bmap) | set(amap)
                     if bmap.get(p) != amap.get(p))
    preserved = sorted(p for p in bmap
                       if p in amap and bmap[p] == amap[p])
    src = M49._src_for(edited_full, facts, revs)
    sr = {
        "id": sr_id, "family": "state_reconstruction",
        "origin": origin, "task_form": "full_state",
        "executable_on_device": False, "scenario_group": group,
        "prompt": (f"Apply this edit to the configuration state and "
                   f"return the full resulting state. Preserve every "
                   f"value the edit does not change.\n\nEdit: "
                   f"{sentence}\n\nState:\n{state_txt}"),
        "completion": _pretty(after),
        "fact": {"edited_path": edited_full,
                 "changed_paths": changed,
                 "preserved_paths": preserved,
                 "schema_only_reason": None,
                 "edits": edits,
                 "before_file": (f"instances_v52/{inst_subdir}/"
                                 f"{sr_id}-before.json"),
                 "after_file": (f"instances_v52/{inst_subdir}/"
                                f"{sr_id}-after.json")},
        "source": src, "validation": None,
        "_before": before, "_after": after}
    te = {
        "id": te_id, "family": "typed_edit",
        "origin": origin, "task_form": "edit_spec",
        "executable_on_device": False, "scenario_group": group,
        "prompt": (f"Return the typed edit that transforms the state "
                   f"below as instructed — the edit operations only, "
                   f"not the full state. Each edit names its target "
                   f"list and key. Preserve every value the edit does "
                   f"not touch.\n\nEdit: {sentence}\n\nState:\n"
                   f"{state_txt}"),
        "completion": _pretty({"edits": edits}),
        "fact": {"edits": edits, "edited_path": edited_full,
                 "before_file": (f"instances_v52/{inst_subdir}/"
                                 f"{te_id}-before.json"),
                 "after_file": (f"instances_v52/{inst_subdir}/"
                                f"{te_id}-after.json")},
        "source": src, "validation": None,
        "_before": before, "_after": after}
    return sr, te


def _scenario(cls, op, variant, ctx, old, new):
    """One (template, variant, sentence, before, after, edits,
    edited) tuple — the v49 _scenarios shapes, pol52 names."""
    tag = cls["cls"].split("_", 1)[1]
    keys = {P_CM: {"name": ctx["cm"]}}
    if op == "set":
        before = build_state(cls, old, ctx)
        after = build_state(cls, new, ctx)
        if variant >= 2:
            before = M49._companion(before)
            after = M49._companion(after)
        return (f"pol52_set_{tag}", variant,
                f"Set the {cls['noun']} from {_fmt(old)} to "
                f"{_fmt(new)}. Change nothing else.",
                before, after,
                [V4._edit(cls["transp"], "set", P_CM,
                          {"name": ctx["cm"]}, keys,
                          old=_wrap(cls, old), new=_wrap(cls, new))],
                cls["transp"])
    if op == "add":
        before = {ROOT: {"policy": {CMQ: [
            {"name": ctx["cm"], "prematch": "match-all"}]}}}
        after = build_state(cls, new, ctx)
        return (f"pol52_add_{tag}", variant,
                f"Configure the {cls['noun']} to {_fmt(new)}. "
                f"Change nothing else.",
                before, after,
                [V4._edit(cls["transp"], "set", P_CM,
                          {"name": ctx["cm"]}, keys,
                          new=_wrap(cls, new))],
                cls["transp"])
    before = build_state(cls, old, ctx)
    after = M49._remove_leaf(build_state(cls, old, ctx), cls)
    return (f"pol52_unset_{tag}", variant,
            f"Remove the {cls['noun']} setting (currently "
            f"{_fmt(old)}) so it returns to its default. "
            f"Change nothing else.",
            before, after,
            [V4._edit(cls["transp"], "unset", P_CM,
                      {"name": ctx["cm"]}, keys,
                      old=_wrap(cls, old))],
            cls["transp"])


VARIANT_CTXS = [
    {"cm": CM_CORE, "pm": PM_CORE},
    {"cm": CM_EDGE, "pm": PM_EDGE},
    {"cm": CM_CORE, "pm": PM_CORE},
    {"cm": CM_EDGE, "pm": PM_EDGE},
]


def _train_scenarios():
    out = []
    for cls in CLASSES:
        pool = M49._srte_pool(cls)
        op = OPS[cls["rel"]]
        for v in range(4):
            if op == "set":
                out.append(_scenario(cls, op, v, VARIANT_CTXS[v],
                                     pool[v], pool[v + 1]))
            elif op == "add":
                out.append(_scenario(cls, op, v, VARIANT_CTXS[v],
                                     None, pool[v]))
            else:
                out.append(_scenario(cls, op, v, VARIANT_CTXS[v],
                                     pool[v], None))
    return out


def _holdout_scenarios():
    out = []
    ctx = {"cm": CM_HO, "pm": PM_HO}
    for cls in CLASSES:
        pool = M49._srte_pool(cls)
        op = OPS[cls["rel"]]
        if op == "set":
            out.append(_scenario(cls, op, 0, ctx,
                                 pool[3], pool[0]))
        elif op == "add":
            out.append(_scenario(cls, op, 0, ctx, None, pool[4]))
        else:
            out.append(_scenario(cls, op, 0, ctx, pool[4], None))
    return out


# ------------------------------------------------------------ batches
def gen_srte(force: bool = False) -> dict:
    if not batch_guard("srte_policy_headroom", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = []
    for template, variant, sentence, before, after, edits, edited in \
            _train_scenarios():
        sr, te = _srte_pair52(
            f"V52-SR-{len(records) + 1:04d}",
            f"V52-TE-{len(records) + 2:04d}",
            template, variant, sentence, before, after, edits,
            edited, facts, revs, "srte52",
            "template_instance_v52", "scen52")
        records += [sr, te]
    kept, drops = V4.validate4(records, "srte52",
                               applier=V4.apply_edit)
    kept, n_dedup = dedupe(kept, all_prompts(
        exclude=PARTS / "srte_policy_headroom.jsonl"))
    assert_train_clean(kept, "srte_policy_headroom")
    assign_splits(kept, quota=26)
    write_part("srte_policy_headroom", kept)
    return report("srte_policy_headroom", {
        "generated": len(records), "yangson_drops": drops,
        "deduped": n_dedup, "final": len(kept),
        "families": dict(Counter(r["family"] for r in kept)),
        "splits": dict(Counter(r["split"] for r in kept))})


# ------------------------------------------------------------ holdout-v52
def gen_holdout(force: bool = False) -> dict:
    if HOLDOUT_FILE.exists() and not force:
        print(f"holdout: file exists "
              f"({len(load_jsonl(HOLDOUT_FILE))} records) — skipping")
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = []
    for template, variant, sentence, before, after, edits, edited in \
            _holdout_scenarios():
        sr, te = _srte_pair52(
            f"V52-HSR-{len(records) + 1:03d}",
            f"V52-HTE-{len(records) + 2:03d}",
            template, variant, sentence, before, after, edits,
            edited, facts, revs, "srte52_holdout",
            "template_instance_v52_holdout", "hscen52")
        for r in (sr, te):
            r["split"] = "held_out_v52"
        records += [sr, te]
    kept, drops = V4.validate4(records, "srte52_holdout",
                               applier=V4.apply_edit)
    prompts = all_prompts(exclude=HOLDOUT_FILE)
    kept, n_overlap = dedupe(kept, prompts)
    if n_overlap:
        raise SystemExit(f"holdout overlap: {n_overlap} prompts "
                         f"collide with prior files")
    HOLDOUT_FILE.write_text(
        "".join(json.dumps(r) + "\n" for r in kept))
    return report("holdout", {
        "final": len(kept),
        "by_family": dict(Counter(r["family"] for r in kept)),
        "yangson_drops": drops, "overlap_dropped": n_overlap})


# ------------------------------------------------------------ finalize
PART_NAMES = ("srte_policy_headroom",)


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v52 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v52]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v52 parts")
    train_add = sorted((r for r in all_v52 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v52 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v52_additions.jsonl", train_add),
                        ("dev_v52_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/tmp/v52cov/{out_name}")
        cov_out.parent.mkdir(parents=True, exist_ok=True)
        cmd = [sys.executable, str(HERE / "v3_coverage.py"),
               "--cache", str(V4.COV_CACHE),
               "--files"] + [str(f) for f in files] + \
              ["--out", str(cov_out)]
        subprocess.run(cmd, check=True, capture_output=True,
                       text=True)
        return json.loads(cov_out.read_text())

    base_files = [CORPUS / "train_v3_combined.jsonl"]
    for n in range(4, 52):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before52.json")
    after = coverage(base_files + [CORPUS / "train_v52_additions.jsonl",
                                   CORPUS / "dev_v52_additions.jsonl"],
                     "after52.json")
    addendum = {
        "corpus": "v52 additions (tranche 50, DEPTH, SR/TE only, "
                  "policy SR/TE headroom only; train/dev only; "
                  "benchmark v1, corpora v1-v51 and holdouts "
                  "v3-v51 frozen, untouched; no new combined file "
                  "— the v3 combined train remains the checkpoint)",
        "generator": "gen_corpus_v52.py",
        "plan": "yang-learn/CORPUS_V52_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V52_LOG.md",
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
        "held_out_v52": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v52.jsonl",
            "overlap": "zero prompts shared with any v1-v52 "
                       "train/dev file, holdout-v3..v51 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v52_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68248,
            "before_v52_raw": before["covered_strict_count"],
            "before_v52_normalized":
                before["covered_strict_normalized"],
            "with_v52_additions_raw": after["covered_strict_count"],
            "with_v52_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note": "not computed in this build (same as v4-v51): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "SR/TE states validated via yangson against "
                      "the scoped library (unmodified) and "
                      "apply-checked via the transparent-path "
                      "applier for every record; every batch "
                      "independently verified by fresh checker "
                      "code (verify_v52_holdout.py, "
                      "verify_v52_srte.py); all additions "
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
            "IV was not generated in v52 (every class already "
            "has v49 IV depth) and RS was not generated (v50 "
            "completed RS over the v49 range classes)."]}
    (CORPUS / "manifest_v52_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v52": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "srte_policy_headroom": gen_srte}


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
