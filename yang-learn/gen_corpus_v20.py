#!/usr/bin/env python3
"""Corpus v20 generator — BREADTH tranche 18 (PM-focused,
interface-only).

Plan: yang-learn/CORPUS_V20_PLAN.md. Corpus v1–v19 files are FROZEN:
this file never writes to any earlier corpus file. New artifacts
only: corpus/parts_v20/*.jsonl, corpus/holdout_v20.jsonl,
corpus/train_v20_additions.jsonl, corpus/dev_v20_additions.jsonl,
corpus/manifest_v20_addendum.json.

Facts ONLY from pyang (wide load, via gen_corpus_v4.wide_facts);
PM records need no yangson arbitration and the scoped library is
UNMODIFIED (blocker B1 stands: BGP/RIP are PM-only — and moot here:
v6 exhausted train-eligible non-interface breadth, so v20 is
interface-only). Holdout-v20 reservations (plan §2) are fixed in
this file's constants and the holdout is generated BEFORE the
train part.
"""
from __future__ import annotations

import hashlib
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "coverage"))
import gen_corpus_v4 as V4          # noqa: E402
import gen_corpus_v5 as V5          # noqa: E402
import gen_corpus_v6 as V6          # noqa: E402
import gen_corpus_v19 as V19        # noqa: E402
from gen_corpus_v2 import if_family, norm_path  # noqa: E402

CORPUS = HERE / "corpus"
PARTS = CORPUS / "parts_v20"
HOLDOUT_FILE = CORPUS / "holdout_v20.jsonl"

load_jsonl = V4.load_jsonl

PRIOR_FILES = (list(V19.PRIOR_FILES)
    + [CORPUS / n for n in (
        "train_v19_additions.jsonl", "dev_v19_additions.jsonl",
        "holdout_v19.jsonl")]
    + sorted((CORPUS / "parts_v19").glob("*.jsonl")))

# Carried from v14/v15/v16/v17/v18/v19: both ambiguous ATM load-interval paths (the v5
# ATM-subinterface path and the v12-found /native/interface/ATM/
# load-interval) — both excluded, never arbitrated by hand.
AMBIGUOUS_PATHS = set(V19.AMBIGUOUS_PATHS)
MARKERS = V19.MARKERS


def part_files() -> list[Path]:
    return sorted(PARTS.glob("*.jsonl")) if PARTS.exists() else []


def all_files(exclude: Path | None = None) -> list[Path]:
    files = list(PRIOR_FILES) + part_files()
    if HOLDOUT_FILE.exists():
        files.append(HOLDOUT_FILE)
    return [f for f in files if exclude is None or f != exclude]


def all_prompts(exclude: Path | None = None) -> set[str]:
    out = set()
    for fn in all_files(exclude):
        for r in load_jsonl(fn):
            out.add(r["prompt"])
    return out


def pm_used_paths() -> set[str]:
    out = set()
    for fn in all_files():
        for r in load_jsonl(fn):
            if r["family"] == "path_meaning":
                p = r["fact"].get("path")
                if p:
                    out.add(p)
    return out


def write_part(name: str, records: list[dict]) -> Path:
    PARTS.mkdir(parents=True, exist_ok=True)
    out = PARTS / f"{name}.jsonl"
    with out.open("w") as fh:
        for r in records:
            fh.write(json.dumps(r) + "\n")
    return out


def report(name: str, stats: dict) -> dict:
    print(f"{name}:", json.dumps(stats))
    return stats


# ------------------------------------------------------------ reservations
HO20_LISTS = {"TwentyFiveGigE", "BD-VIF"}
NO_TRAIN_LISTS20 = V19.NO_TRAIN_LISTS19 | HO20_LISTS


def assert_train_clean20(records, where: str) -> None:
    for r in records:
        blob = r["prompt"] + "\n" + r["completion"]
        for marker in MARKERS:
            if marker in blob:
                raise SystemExit(f"RESERVATION VIOLATION in {where}: "
                                 f"marker {marker} in {r['id']}")
        p = r["fact"].get("path") or ""
        parts = p.split("/")
        if len(parts) > 3 and parts[2] == "interface":
            if parts[3] in NO_TRAIN_LISTS20:
                raise SystemExit(f"RESERVATION VIOLATION in {where}: "
                                 f"reserved list {parts[3]} in {r['id']}")
        elif V5.reserved_fact(p) or V6.reserved6_fact(p):
            raise SystemExit(f"RESERVATION VIOLATION in {where}: "
                             f"reserved-hash path in {r['id']}")


def _pm_rec20(fact: dict, rid: str, revs: dict, origin: str) -> dict:
    r = V5._pm_rec5(fact, rid, revs, origin=origin)
    r["scenario_group"] = f"pm20:{fact['path']}"
    return r


# ------------------------------------------------------------ holdout-v20
def gen_holdout(force: bool = False) -> dict:
    if HOLDOUT_FILE.exists() and not force:
        print(f"holdout: file exists "
              f"({len(load_jsonl(HOLDOUT_FILE))} records) — skipping")
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    used = pm_used_paths()
    out: list[dict] = []

    # PM at holdout-v20 interface lists — per list (plan §2: 45 per
    # list so both reserved lists are represented), all child
    # segments, one new concrete path per (segment, normalized
    # fact, type) group
    for ho_list in sorted(HO20_LISTS):
        groups: dict[tuple, list[dict]] = defaultdict(list)
        for f in facts.values():
            if f["source"]["module"].endswith("-obsolete"):
                continue
            if f["path"] in used or f["path"] in AMBIGUOUS_PATHS:
                continue
            if if_family(f["path"]) == ho_list:
                groups[(V5._iface_child(f["transp"]),
                        norm_path(f["transp"]), f["type"])].append(f)
        picked = []
        for _key, group in sorted(groups.items()):
            group.sort(key=lambda f: hashlib.sha256(
                f["path"].encode()).hexdigest())
            picked.append(group[0])
        picked.sort(key=lambda f: (V5._prio(f), f["path"]))
        for f in picked[:45]:
            r = _pm_rec20(f, f"V20-HPM-{len(out) + 1:03d}", revs,
                         origin="generated_fact_v20_holdout")
            r["scenario_group"] = f"hpm20:{f['path']}"
            r["split"] = "held_out_v20"
            out.append(r)

    prompts = all_prompts(exclude=HOLDOUT_FILE)
    kept, n_overlap = V4.dedupe(out, prompts)
    if n_overlap:
        raise SystemExit(f"holdout overlap: {n_overlap} prompts "
                         f"collide with prior files")
    HOLDOUT_FILE.write_text(
        "".join(json.dumps(r) + "\n" for r in kept))
    return report("holdout", {
        "final": len(kept),
        "by_family": dict(Counter(r["family"] for r in kept)),
        "overlap_dropped": n_overlap})


# ------------------------------------------------------------ PM breadth
def gen_pm(force: bool = False) -> dict:
    own = PARTS / "pm.jsonl"
    if own.exists() and not force:
        print(f"batch pm: part file exists "
              f"({len(load_jsonl(own))} records) — skipping "
              f"(use --force to regenerate)")
        return {"skipped": True}
    facts = V4.wide_facts()
    revs = V4.mod_revisions()
    used = pm_used_paths()
    prompts = all_prompts(exclude=own)
    if own.exists():
        for r in load_jsonl(own):
            if r["family"] == "path_meaning":
                used.discard(r["fact"].get("path"))

    iface_groups: dict[tuple, list[dict]] = defaultdict(list)
    for f in facts.values():
        if f["source"]["module"].endswith("-obsolete"):
            continue
        if f["path"] in used:
            continue
        if f["path"] in AMBIGUOUS_PATHS:
            continue
        if not f["transp"].startswith("/native/interface/"):
            continue  # v20 is interface-only (plan §1: non-interface
            # train breadth exhausted; the rest is reserved slices)
        if if_family(f["path"]) in NO_TRAIN_LISTS20:
            continue
        iface_groups[(V5._iface_child(f["transp"]),
                      norm_path(f["transp"]), f["type"])].append(f)

    selected: list[dict] = []
    train_lists = V4.TRAIN_LISTS + V4.TRAIN_LISTS_EXTRA
    for (_child, _nt, _ty), group in sorted(iface_groups.items()):
        group.sort(key=lambda f: (
            0 if if_family(f["path"]) == "GigabitEthernet" else 1,
            hashlib.sha256(f["path"].encode()).hexdigest()))
        picked = [f for f in group
                  if if_family(f["path"]) in train_lists][:2]
        if len(picked) < 2:
            picked += [f for f in group
                       if f not in picked][:2 - len(picked)]
        selected.extend(picked)
    selected.sort(key=lambda f: (f["transp"], f["path"]))

    records = [_pm_rec20(f, f"V20-PM-{i:04d}", revs,
                        origin="generated_fact_v20")
               for i, f in enumerate(selected, 1)]
    records, n_dedup = V4.dedupe(records, prompts)
    assert_train_clean20(records, "pm")
    V4.assign_splits(records, quota=160)
    write_part("pm", records)
    by_class = Counter()
    for f in selected:
        by_class[f"iface/{V5._iface_child(f['transp'])}"] += 1
    return report("pm", {
        "generated": len(selected), "deduped": n_dedup,
        "final": len(records), "by_class": dict(by_class),
        "distinct_paths": len({r["fact"]["path"] for r in records}),
        "splits": dict(Counter(r["split"] for r in records))})


# ------------------------------------------------------------ finalize
def gen_finalize() -> dict:
    import subprocess
    p = PARTS / "pm.jsonl"
    if not p.exists():
        raise SystemExit(f"missing part file {p}")
    part = load_jsonl(p)
    ids = [r["id"] for r in part]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids in v20 part")
    train_add = sorted((r for r in part if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in part if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v20_additions.jsonl", train_add),
                        ("dev_v20_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/tmp/v20cov/{out_name}")
        cov_out.parent.mkdir(parents=True, exist_ok=True)
        cmd = [sys.executable, str(HERE / "v3_coverage.py"),
               "--cache", str(V4.COV_CACHE),
               "--files"] + [str(f) for f in files] + \
              ["--out", str(cov_out)]
        subprocess.run(cmd, check=True, capture_output=True, text=True)
        return json.loads(cov_out.read_text())

    base_files = [CORPUS / "train_v3_combined.jsonl",
                  CORPUS / "train_v4_additions.jsonl",
                  CORPUS / "dev_v4_additions.jsonl",
                  CORPUS / "train_v5_additions.jsonl",
                  CORPUS / "dev_v5_additions.jsonl",
                  CORPUS / "train_v6_additions.jsonl",
                  CORPUS / "dev_v6_additions.jsonl",
                  CORPUS / "train_v7_additions.jsonl",
                  CORPUS / "dev_v7_additions.jsonl",
                  CORPUS / "train_v8_additions.jsonl",
                  CORPUS / "dev_v8_additions.jsonl",
                  CORPUS / "train_v9_additions.jsonl",
                  CORPUS / "dev_v9_additions.jsonl",
                  CORPUS / "train_v10_additions.jsonl",
                  CORPUS / "dev_v10_additions.jsonl",
                  CORPUS / "train_v11_additions.jsonl",
                  CORPUS / "dev_v11_additions.jsonl",
                  CORPUS / "train_v12_additions.jsonl",
                  CORPUS / "dev_v12_additions.jsonl",
                  CORPUS / "train_v13_additions.jsonl",
                  CORPUS / "dev_v13_additions.jsonl",
                  CORPUS / "train_v14_additions.jsonl",
                  CORPUS / "dev_v14_additions.jsonl",
                  CORPUS / "train_v15_additions.jsonl",
                  CORPUS / "dev_v15_additions.jsonl",
                  CORPUS / "train_v16_additions.jsonl",
                  CORPUS / "dev_v16_additions.jsonl",
                  CORPUS / "train_v17_additions.jsonl",
                  CORPUS / "dev_v17_additions.jsonl",
                  CORPUS / "train_v18_additions.jsonl",
                  CORPUS / "dev_v18_additions.jsonl",
                  CORPUS / "train_v19_additions.jsonl",
                  CORPUS / "dev_v19_additions.jsonl"]
    before = coverage(base_files, "before20.json")
    after = coverage(base_files + [CORPUS / "train_v20_additions.jsonl",
                                   CORPUS / "dev_v20_additions.jsonl"],
                     "after20.json")
    addendum = {
        "corpus": "v20 additions (tranche 18, BREADTH, PM-only, "
                  "interface-only; train/dev only; benchmark v1, "
                  "corpora v1-v19 and holdouts v3/v4/v5/v6/v7/v8/v9/v10/v11/v12/v13/v14/v15/v16/v17/v18/v19 frozen, "
                  "untouched; no new combined file — the v3 "
                  "combined train remains the checkpoint)",
        "generator": "gen_corpus_v20.py",
        "plan": "yang-learn/CORPUS_V20_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V20_LOG.md",
        "splits": {
            "train_additions": {
                "total": len(train_add),
                "by_family": dict(Counter(
                    r["family"] for r in train_add)),
                "by_part": {"pm": len(train_add)}},
            "dev_additions": {
                "total": len(dev_add),
                "by_family": dict(Counter(
                    r["family"] for r in dev_add)),
                "by_part": {"pm": len(dev_add)}}},
        "held_out_v20": {
            "total": len(holdout),
            "by_family": dict(Counter(r["family"] for r in holdout)),
            "file": "holdout_v20.jsonl",
            "overlap": "zero prompts shared with any v1-v20 "
                       "train/dev file, holdout-v3, holdout-v4, "
                       "holdout-v5, holdout-v6, holdout-v7, holdout-v8, "
                       "holdout-v9, holdout-v10, holdout-v11, "
                       "holdout-v12, holdout-v13, holdout-v14, holdout-v15, holdout-v16, holdout-v17, holdout-v18, holdout-v19 "
                       "or benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v20_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": after["denominator"],
            "denominator_normalized": after["normalized_denominator"],
            "before_v20_raw": before["covered_strict_count"],
            "before_v20_normalized": before["covered_strict_normalized"],
            "with_v20_additions_raw": after["covered_strict_count"],
            "with_v20_additions_normalized": after[
                "covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note": "not computed in this build (same as "
                    "v4/v5/v6/v7/v8/v9/v10/v11/v12/v13/v14/v15/v16/v17/v18/v19): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "PM facts via pyang (wide load) only — PM "
                      "needs no yangson verdict; the scoped library "
                      "was not modified and no instance was "
                      "arbitrated in this tranche; every batch "
                      "independently verified by fresh checker code "
                      "(verify_v20_pm.py, verify_v20_holdout.py); all "
                      "additions prompt-deduped against every "
                      "earlier split, part and holdout",
        "blockers": [
            "B1: Cisco-IOS-XE-bgp (and Cisco-IOS-XE-rip) are "
            "absent from the scoped yangson library, so no BGP/RIP "
            "instance could be arbitrated; BGP/RIP appear in v20 "
            "as PM facts only. Extending the library requires "
            "re-validating all prior verdicts and was NOT done.",
            "VRF_DEF_MUST: static routes under ip/route/vrf "
            "require a full /native/vrf definition subtree to "
            "satisfy a cross-tree must; VRF route variants remain "
            "out of IV/SR/TE scope.",
            "NO_RENDERER: no deterministic CLI renderer exists "
            "for the new families, so PV was skipped for them."],
    }
    (CORPUS / "manifest_v20_addendum.json").write_text(
        json.dumps(addendum, indent=1) + "\n")
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "held_out_v20": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "pm": gen_pm}


def main() -> int:
    args = sys.argv[1:]
    force = "--force" in args
    names = [a for a in args if not a.startswith("--")]
    if not names or names == ["all"]:
        names = list(BATCHES) + ["finalize"]
    for name in names:
        if name == "finalize":
            gen_finalize()
        else:
            BATCHES[name](force=force)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
