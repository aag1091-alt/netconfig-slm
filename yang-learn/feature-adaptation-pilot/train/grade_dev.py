#!/usr/bin/env python3
"""Grade sampled dev generations with the independent grader.

Usage:
  <repo>/.venv/bin/python grade_dev.py \
      gens_base.jsonl gens_v71.jsonl gens_bwd.jsonl gens_fwd.jsonl
Each gens file is named gens_<arm>.jsonl; scores land in
scores_<arm>.jsonl and a summary table is printed (and written to
DEV_RESULTS.md when run with --write-md).

Candidate extraction: the generation must contain one JSON object;
the first {...} span is parsed. Anything else grades as
unparseable_candidate -- an honest failure, not a silent skip.
"""
from __future__ import annotations

import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
PILOT = HERE.parent
sys.path.insert(0, str(PILOT / "grader"))
import grader  # noqa: E402

DATA = PILOT / "data"


def extract_candidate(text):
    if not text:
        return None
    try:
        obj = json.loads(text)
        if isinstance(obj, dict):
            return obj
    except Exception:  # noqa: BLE001
        pass
    m = re.search(r"\{.*\}", text, re.DOTALL)
    if m:
        try:
            obj = json.loads(m.group(0))
            if isinstance(obj, dict):
                return obj
        except Exception:  # noqa: BLE001
            return None
    return None


def summarize(arm, scores):
    n = len(scores)
    passed = sum(s["passed"] for s in scores)
    by_family = defaultdict(lambda: [0, 0])
    by_decision = defaultdict(lambda: [0, 0])
    for s in scores:
        by_family[s["family"]][0] += s["passed"]
        by_family[s["family"]][1] += 1
        by_decision[s["expected_decision"]][0] += s["passed"]
        by_decision[s["expected_decision"]][1] += 1
    dec_acc = sum(bool(s.get("decision_match")) for s in scores)
    edit_scores = [s for s in scores
                   if s["expected_decision"] == "edit"
                   and "unnecessary_edits" in s]
    clarify_scores = [s for s in scores
                      if s["expected_decision"] == "clarify"]
    return {
        "arm": arm, "n": n, "passed": passed,
        "pass_rate": round(passed / n, 3) if n else 0,
        "decision_accuracy": round(dec_acc / n, 3) if n else 0,
        "by_family": {k: f"{a}/{b}" for k, (a, b) in by_family.items()},
        "by_expected_decision": {
            k: f"{a}/{b}" for k, (a, b) in by_decision.items()},
        "mean_unnecessary_edits_edit_cases": (
            round(sum(s["unnecessary_edits"] for s in edit_scores)
                  / len(edit_scores), 2) if edit_scores else None),
        "clarify_cases": len(clarify_scores),
        "clarify_correct": sum(s["passed"] for s in clarify_scores),
        "replan_no_op_rate": (
            round(sum(bool(s.get("replan_no_op")) for s in scores) / n, 3)
            if n else 0),
        "preservation_violations_total": sum(
            s.get("preservation_violations") or 0 for s in scores),
        "failure_classes": dict(Counter(
            s.get("failure_class") for s in scores if not s["passed"])),
    }


def main() -> int:
    write_md = "--write-md" in sys.argv
    files = [a for a in sys.argv[1:] if not a.startswith("--")]
    cases = {json.loads(l)["case_id"]: json.loads(l)
             for l in open(DATA / "cases_dev.jsonl") if l.strip()}
    outcomes = {json.loads(l)["case_id"]: json.loads(l)
                for l in open(DATA / "cases_dev_outcomes.jsonl")
                if l.strip()}
    summaries = []
    for f in files:
        arm = Path(f).stem.replace("gens_", "")
        gens = {json.loads(l)["id"]: json.loads(l)
                for l in open(f) if l.strip()}
        scores = []
        for cid, case in cases.items():
            gen = gens.get(cid, {})
            cand = extract_candidate(gen.get("generated"))
            scores.append(grader.grade_case(case, outcomes[cid], cand))
        out = HERE / f"scores_{arm}.jsonl"
        with open(out, "w") as fh:
            for s in scores:
                fh.write(json.dumps(s) + "\n")
        summaries.append(summarize(arm, scores))
    print(json.dumps(summaries, indent=1))
    if write_md:
        lines = ["# Pilot dev results (free-tier, greedy, seed 1234)",
                 "", "| arm | pass | decision acc | F1 | F2 | edit | "
                 "clarify | no-op | unnec. edits (mean, edit cases) | "
                 "pres. violations |",
                 "|---|---|---|---|---|---|---|---|---|---|"]
        for s in summaries:
            d = s["by_expected_decision"]
            lines.append(
                f"| {s['arm']} | {s['passed']}/{s['n']} | "
                f"{s['decision_accuracy']} | "
                f"{s['by_family'].get('F1')} | "
                f"{s['by_family'].get('F2')} | {d.get('edit')} | "
                f"{d.get('clarify')} | {d.get('no_op')} | "
                f"{s['mean_unnecessary_edits_edit_cases']} | "
                f"{s['preservation_violations_total']} |")
        lines += ["", "Failure classes per arm:"]
        for s in summaries:
            lines.append(f"- {s['arm']}: {s['failure_classes']}")
        (HERE / "DEV_RESULTS.md").write_text("\n".join(lines) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
