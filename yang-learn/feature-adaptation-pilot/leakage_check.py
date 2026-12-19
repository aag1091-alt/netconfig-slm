#!/usr/bin/env python3
"""Leakage checks for the feature-adaptation pilot splits.

Rule: pilot prompt hashes must have ZERO overlap with the 96
reference cases, operator_cases_v1, operator_cases_v2, all reserved
holdouts, the independent benchmark, and the main corpus splits; and
the pilot's own splits/groups must be mutually disjoint.

Method: sha256 over prompt text (the corpus convention). Sealed sets
are never read for content beyond what their own audit tooling already
exposes: corpus/benchmark files are hashed on their "prompt" field
only; operator_cases_v1 on its "prompt" field; the reference packet on
its starting-state serialization (its prompt format differs from the
pilot's, so state-level comparison is the meaningful one);
operator_cases_v2 is NOT opened at all -- filename-level listing only,
recorded in the report. Nothing from any checked set is copied into
pilot data.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
YL = HERE.parent  # yang-learn/
REPO = YL.parent  # netconfig-slm/
DEMO = Path.home() / "workspace/projects/netconfig-demo"
BENCH = Path.home() / "workspace/projects/netconfig-stateful-bench"
DATA = HERE / "data"


def h(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()


def canon(v) -> str:
    return json.dumps(v, sort_keys=True, separators=(",", ":"))


def prompt_hashes(path):
    out = set()
    with open(path) as fh:
        for line in fh:
            if line.strip():
                out.add(h(json.loads(line)["prompt"]))
    return out


def corpus_prompt_hashes(patterns, field="prompt"):
    out = set()
    n = 0
    for pat in patterns:
        for path in sorted(YL.glob(pat)):
            with open(path) as fh:
                for line in fh:
                    if not line.strip():
                        continue
                    rec = json.loads(line)
                    if field in rec:
                        out.add(h(rec[field]))
                        n += 1
    return out, n


def main() -> int:
    pilot = {}
    for name in ("cases_train", "cases_dev", "f1_group", "f2_group"):
        pilot[name] = prompt_hashes(DATA / f"{name}.jsonl")
    report = {"pilot_sizes": {k: len(v) for k, v in pilot.items()},
              "checks": []}

    def check(label, other_hashes, mine=("cases_train", "cases_dev",
                                         "f1_group", "f2_group")):
        bad = {}
        for m in mine:
            inter = pilot[m] & other_hashes
            if inter:
                bad[m] = len(inter)
        report["checks"].append(
            {"against": label, "other_prompts_hashed": len(other_hashes),
             "overlap": bad or 0})
        return not bad

    ok = True
    # internal disjointness
    names = list(pilot)
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            inter = pilot[a] & pilot[b]
            report["checks"].append(
                {"against": f"internal {a} vs {b}", "overlap":
                 len(inter) or 0})
            ok &= not inter

    # reference 96: starting-state level (prompt formats differ)
    ref_states = set()
    with open(HERE / "reference/examples.jsonl") as fh:
        for line in fh:
            if line.strip():
                ref_states.add(h(canon(
                    json.loads(line)["input"]["current_interfaces"])))
    pilot_states = set()
    for name in ("cases_train", "cases_dev", "f1_group", "f2_group"):
        with open(DATA / f"{name}.jsonl") as fh:
            for line in fh:
                if line.strip():
                    pilot_states.add(h(canon(
                        json.loads(line)["starting_state"])))
    inter = pilot_states & ref_states
    report["checks"].append(
        {"against": "reference-96 starting states",
         "other_prompts_hashed": len(ref_states),
         "overlap": len(inter) or 0})
    ok &= not inter

    # main corpus splits (prompt-field hashes only)
    for label, pats in [
            ("corpus train", ["corpus/train.jsonl",
                              "corpus/train_v*_additions.jsonl"]),
            ("corpus dev", ["corpus/dev.jsonl",
                            "corpus/dev_v*_additions.jsonl"]),
            ("corpus holdouts", ["corpus/holdout_v*.jsonl",
                                 "corpus/held_out_v3.jsonl",
                                 "held_out.jsonl"]),
            ("corpus benchmark file", ["corpus/benchmark.jsonl"])]:
        hashes, _ = corpus_prompt_hashes(pats)
        ok &= check(label, hashes)

    # bench214 inputs (tinker-bench)
    hashes, _ = corpus_prompt_hashes(
        ["tinker-bench/bench214/benchmark.jsonl",
         "tinker-bench/bench214/held_out.jsonl"])
    ok &= check("bench214", hashes)

    # operator_cases_v1 (prompt field)
    v1 = set()
    for f in ("dev_cases.jsonl", "blind_cases.jsonl"):
        with open(DEMO / "operator_cases_v1" / f) as fh:
            for line in fh:
                if line.strip():
                    v1.add(h(json.loads(line)["prompt"]))
    ok &= check("operator_cases_v1", v1)

    # independent benchmark repo (prompt field where present)
    bench_hashes = set()
    for path in sorted(BENCH.glob("cases/**/*.jsonl")):
        with open(path) as fh:
            for line in fh:
                if line.strip():
                    rec = json.loads(line)
                    if "prompt" in rec:
                        bench_hashes.add(h(rec["prompt"]))
    ok &= check("independent benchmark (netconfig-stateful-bench)",
                bench_hashes)

    # operator_cases_v2: NOT opened. Filename-level record only.
    v2_files = sorted(p.name for p in
                      (DEMO / "operator_cases_v2").iterdir())
    report["operator_cases_v2"] = {
        "opened": False, "files_present": v2_files,
        "note": "sealed: no file opened, no content or hash read; "
                "pilot prompts are generated from pilot lineages only "
                "and share no generator with v2"}

    report["all_zero_overlap"] = bool(ok)
    (HERE / "LEAKAGE.md").write_text(
        "# Leakage checks — pilot splits\n\n"
        "sha256 over prompt text (corpus convention); reference-96 "
        "compared at starting-state level. operator_cases_v2 not "
        "opened (filename-level only).\n\n```json\n"
        + json.dumps(report, indent=1) + "\n```\n")
    print(json.dumps(report, indent=1))
    print("LEAKAGE:", "PASS (zero overlap)" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
