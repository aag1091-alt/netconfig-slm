#!/usr/bin/env python3
"""Corpus v6 generator — BREADTH tranche 4 (PM-focused).

Plan: yang-learn/CORPUS_V6_PLAN.md. Corpus v1–v5 files are FROZEN:
this file never writes to any earlier corpus file. New artifacts
only: corpus/parts_v6/*.jsonl, corpus/holdout_v6.jsonl,
corpus/train_v6_additions.jsonl, corpus/dev_v6_additions.jsonl,
corpus/manifest_v6_addendum.json.

Facts ONLY from pyang (wide load, via gen_corpus_v4.wide_facts);
PM records need no yangson arbitration and the scoped library is
UNMODIFIED (blocker B1 stands: BGP/RIP are PM-only). Holdout-v6
reservations (plan §2) are fixed in this file's constants and the
holdout is generated BEFORE the train part.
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
from gen_corpus_v2 import if_family, norm_path  # noqa: E402

CORPUS = HERE / "corpus"
PARTS = CORPUS / "parts_v6"
HOLDOUT_FILE = CORPUS / "holdout_v6.jsonl"

load_jsonl = V4.load_jsonl

PRIOR_FILES = (
    [CORPUS / f"{n}.jsonl" for n in ("train", "dev", "test",
                                     "benchmark")]
    + [CORPUS / n for n in (
        "train_v2_additions.jsonl", "dev_v2_additions.jsonl",
        "train_v3_additions.jsonl", "dev_v3_additions.jsonl",
        "train_v3_combined.jsonl", "held_out_v3.jsonl",
        "train_v4_additions.jsonl", "dev_v4_additions.jsonl",
        "holdout_v4.jsonl",
        "train_v5_additions.jsonl", "dev_v5_additions.jsonl",
        "holdout_v5.jsonl")]
    + [HERE / "held_out.jsonl", HERE / "records.jsonl"]
    + sorted((CORPUS / "parts_v4").glob("*.jsonl"))
    + sorted((CORPUS / "parts_v5").glob("*.jsonl")))

AMBIGUOUS_PATH = ("/native/interface/ATM-subinterface/ATM/"
                  "load-interval")
MARKERS = ("198.51.100.", "203.0.113.", "2001:db8")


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
HO6_LISTS = {"TwentyFiveGigE", "HundredGigE"}
NO_TRAIN_LISTS6 = V5.NO_TRAIN_LISTS | HO6_LISTS


def reserved6_fact(path: str) -> bool:
    """Plan §2: sha256(path) mod 23 == 0 and mod 17 != 0 facts are
    holdout-v6-reserved for non-interface PM."""
    return (int(hashlib.sha256(path.encode()).hexdigest(), 16) % 23 == 0
            and not V5.reserved_fact(path))


def assert_train_clean6(records, where: str) -> None:
    for r in records:
        blob = r["prompt"] + "\n" + r["completion"]
        for marker in MARKERS:
            if marker in blob:
                raise SystemExit(f"RESERVATION VIOLATION in {where}: "
                                 f"marker {marker} in {r['id']}")
        p = r["fact"].get("path") or ""
        parts = p.split("/")
        if len(parts) > 3 and parts[2] == "interface":
            if parts[3] in NO_TRAIN_LISTS6:
                raise SystemExit(f"RESERVATION VIOLATION in {where}: "
                                 f"reserved list {parts[3]} in {r['id']}")
        elif V5.reserved_fact(p) or reserved6_fact(p):
            raise SystemExit(f"RESERVATION VIOLATION in {where}: "
                             f"reserved-hash path in {r['id']}")


def _pm_rec6(fact: dict, rid: str, revs: dict, origin: str) -> dict:
    r = V5._pm_rec5(fact, rid, revs, origin=origin)
    r["scenario_group"] = f"pm6:{fact['path']}"
    return r


# ------------------------------------------------------------ holdout-v6
def gen_holdout(force: bool = False) -> dict:
    if HOLDOUT_FILE.exists() and not force:
        print(f"holdout: file exists "
              f"({len(load_jsonl(HOLDOUT_FILE))} records) — skipping")
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    used = pm_used_paths()
    out: list[dict] = []

    # (a) PM at holdout-v6 interface lists — all child segments, one
    # new concrete path per (segment, normalized fact, type) group
    groups: dict[tuple, list[dict]] = defaultdict(list)
    for f in facts.values():
        if f["source"]["module"].endswith("-obsolete"):
            continue
        if f["path"] in used or f["path"] == AMBIGUOUS_PATH:
            continue
        if if_family(f["path"]) in HO6_LISTS:
            groups[(V5._iface_child(f["transp"]), norm_path(f["transp"]),
                    f["type"])].append(f)
    picked = []
    for _key, group in sorted(groups.items()):
        group.sort(key=lambda f: hashlib.sha256(
            f["path"].encode()).hexdigest())
        picked.append(group[0])
    picked.sort(key=lambda f: (V5._prio(f), f["path"]))
    for f in picked[:90]:
        r = _pm_rec6(f, f"V6-HPM-{len(out) + 1:03d}", revs,
                     origin="generated_fact_v6_holdout")
        r["scenario_group"] = f"hpm6:{f['path']}"
        r["split"] = "held_out_v6"
        out.append(r)

    # (b) PM from reserved non-interface facts (mod-23 slice)
    singles: dict[str, list[dict]] = defaultdict(list)
    for f in facts.values():
        if f["source"]["module"].endswith("-obsolete"):
            continue
        if f["path"] in used or not reserved6_fact(f["path"]):
            continue
        cls = V5.class5(f)
        if cls is not None:
            singles[cls].append(f)
    n_b = 0
    for cls, group in sorted(singles.items()):
        group.sort(key=lambda f: (V5._prio(f), f["path"]))
        for f in group[:6]:
            if n_b >= 72:
                break
            r = _pm_rec6(f, f"V6-HPM-{len(out) + 1:03d}", revs,
                         origin="generated_fact_v6_holdout")
            r["scenario_group"] = f"hpm6:{f['path']}"
            r["split"] = "held_out_v6"
            out.append(r)
            n_b += 1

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
    singles: dict[str, list[dict]] = defaultdict(list)
    for f in facts.values():
        if f["source"]["module"].endswith("-obsolete"):
            continue
        if f["path"] in used:
            continue
        if f["path"] == AMBIGUOUS_PATH:
            continue
        if f["transp"].startswith("/native/interface/"):
            if if_family(f["path"]) in NO_TRAIN_LISTS6:
                continue
            iface_groups[(V5._iface_child(f["transp"]),
                          norm_path(f["transp"]), f["type"])].append(f)
        else:
            if V5.reserved_fact(f["path"]) or reserved6_fact(f["path"]):
                continue
            cls = V5.class5(f)
            if cls is None:
                continue
            singles[cls].append(f)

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
    for cls, group in sorted(singles.items()):
        group.sort(key=lambda f: (V5._prio(f), f["path"]))
        selected.extend(group)  # v6: v5 caps lifted, all remaining
    selected.sort(key=lambda f: (f["transp"], f["path"]))

    records = [_pm_rec6(f, f"V6-PM-{i:04d}", revs,
                        origin="generated_fact_v6")
               for i, f in enumerate(selected, 1)]
    records, n_dedup = V4.dedupe(records, prompts)
    assert_train_clean6(records, "pm")
    V4.assign_splits(records, quota=160)
    write_part("pm", records)
    by_class = Counter()
    for f in selected:
        if f["transp"].startswith("/native/interface/"):
            by_class[f"iface/{V5._iface_child(f['transp'])}"] += 1
        else:
            by_class[V5.class5(f) or "?"] += 1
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
        raise SystemExit("duplicate record ids in v6 part")
    train_add = sorted((r for r in part if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in part if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v6_additions.jsonl", train_add),
                        ("dev_v6_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/tmp/v6cov/{out_name}")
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
                  CORPUS / "dev_v5_additions.jsonl"]
    before = coverage(base_files, "before6.json")
    after = coverage(base_files + [CORPUS / "train_v6_additions.jsonl",
                                   CORPUS / "dev_v6_additions.jsonl"],
                     "after6.json")
    addendum = {
        "corpus": "v6 additions (tranche 4, BREADTH, PM-only; "
                  "train/dev only; benchmark v1, corpora v1-v5 and "
                  "holdouts v3/v4/v5 frozen, untouched; no new "
                  "combined file — the v3 combined train remains "
                  "the checkpoint)",
        "generator": "gen_corpus_v6.py",
        "plan": "yang-learn/CORPUS_V6_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V6_LOG.md",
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
        "held_out_v6": {
            "total": len(holdout),
            "by_family": dict(Counter(r["family"] for r in holdout)),
            "file": "holdout_v6.jsonl",
            "overlap": "zero prompts shared with any v1-v6 "
                       "train/dev file, holdout-v3, holdout-v4, "
                       "holdout-v5 or benchmark v1 (gated "
                       "in-generator; independently verified by "
                       "verify_v6_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": after["denominator"],
            "denominator_normalized": after["normalized_denominator"],
            "before_v6_raw": before["covered_strict_count"],
            "before_v6_normalized": before["covered_strict_normalized"],
            "with_v6_additions_raw": after["covered_strict_count"],
            "with_v6_additions_normalized": after[
                "covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note": "not computed in this build (same as v4/v5): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "PM facts via pyang (wide load) only — PM "
                      "needs no yangson verdict; the scoped library "
                      "was not modified and no instance was "
                      "arbitrated in this tranche; every batch "
                      "independently verified by fresh checker code "
                      "(verify_v6_pm.py, verify_v6_holdout.py); all "
                      "additions prompt-deduped against every "
                      "earlier split, part and holdout",
        "blockers": [
            "B1: Cisco-IOS-XE-bgp (and Cisco-IOS-XE-rip) are "
            "absent from the scoped yangson library, so no BGP/RIP "
            "instance could be arbitrated; BGP/RIP appear in v6 "
            "as PM facts only. Extending the library requires "
            "re-validating all prior verdicts and was NOT done.",
            "VRF_DEF_MUST: static routes under ip/route/vrf "
            "require a full /native/vrf definition subtree to "
            "satisfy a cross-tree must; VRF route variants remain "
            "out of IV/SR/TE scope.",
            "NO_RENDERER: no deterministic CLI renderer exists "
            "for the new families, so PV was skipped for them."],
    }
    (CORPUS / "manifest_v6_addendum.json").write_text(
        json.dumps(addendum, indent=1) + "\n")
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "held_out_v6": len(holdout),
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
