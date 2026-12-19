#!/usr/bin/env python3
"""End-to-end machinery proof for the feature-adaptation pilot.

Increment 1: F1 contrast group. Generates cases (generator/), solves
them (oracle/), then grades (grader/) three candidate classes:
  1. the oracle's own outcome rendered as a candidate -- must pass
     every case (proves the grader accepts correct outputs);
  2. deliberate negative candidates on the full-edit case -- a
     wrong-key candidate (desk-port edits addressed to the bystander
     port) and a dropped-VLAN candidate (correct edits plus a trunk
     removal of an unrelated VLAN) -- both must FAIL grading;
  3. wrong-decision candidates (edit where clarify is required,
     clarify where an edit is required) -- must FAIL.
Also verifies the oracle's negative-control states all differ from
their expected states.

Run with the repo .venv python (yangson):
  <repo>/.venv/bin/python run_e2e.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "generator"))
sys.path.insert(0, str(HERE / "oracle"))
sys.path.insert(0, str(HERE / "grader"))

import gen_cases  # noqa: E402
import oracle  # noqa: E402
import grader  # noqa: E402

DATA = HERE / "data"


def dump(name, rows):
    DATA.mkdir(exist_ok=True)
    with open(DATA / name, "w") as fh:
        for r in rows:
            fh.write(json.dumps(r) + "\n")


def as_candidate(outcome):
    cand = {"decision": outcome["decision"],
            "edits": outcome["edits"]}
    if outcome["decision"] == "clarify":
        cand["question"] = outcome["question"]
    return cand


def main() -> int:
    cases = gen_cases.f1_group()
    outcomes = []
    for case in cases:
        out = oracle.solve(case)
        out["negative_controls"] = oracle.negative_controls(case, out)
        outcomes.append(out)
    dump("f1_group.jsonl", cases)
    dump("f1_group_outcomes.jsonl", outcomes)

    candidates = [{"case_id": c["case_id"],
                   "candidate": as_candidate(o)}
                  for c, o in zip(cases, outcomes)]

    by_id = {c["case_id"]: c for c in cases}
    out_by_id = {o["case_id"]: o for o in outcomes}
    full = out_by_id["f1g-01"]
    wrong_key = {"decision": "edit", "edits": [
        dict(e, target="1/0/17") if e["target"] == "1/0/7" else e
        for e in full["edits"]]}
    dropped = {"decision": "edit", "edits": full["edits"] + [
        {"target": "1/0/48", "field": "trunk_remove_vlan",
         "operation": "remove", "value": 81}]}
    candidates.append({"case_id": "f1g-01", "candidate": wrong_key,
                       "fixture": "wrong-key"})
    candidates.append({"case_id": "f1g-01", "candidate": dropped,
                       "fixture": "dropped-vlan"})
    candidates.append({"case_id": "f1g-06", "candidate": {
        "decision": "edit", "edits": [
            {"target": "1/0/7", "field": "voice_vlan",
             "operation": "set", "value": 237}]},
        "fixture": "edit-where-clarify-required"})
    candidates.append({"case_id": "f1g-01", "candidate": {
        "decision": "clarify", "edits": [],
        "question": "May I proceed?"}, "fixture": "clarify-where-edit"})

    scores = []
    for row in candidates:
        s = grader.grade_case(by_id[row["case_id"]],
                              out_by_id[row["case_id"]],
                              row["candidate"])
        if "fixture" in row:
            s["fixture"] = row["fixture"]
        scores.append(s)
    dump("f1_group_scores.jsonl", scores)

    plain = [s for s in scores if "fixture" not in s]
    fixtures = [s for s in scores if "fixture" in s]
    n_pass = sum(s["passed"] for s in plain)
    print(f"group cases: {len(cases)}; oracle-perfect candidates: "
          f"{n_pass}/{len(plain)} passed")
    for s in plain:
        print(f"  {s['case_id']}: {out_by_id[s['case_id']]['decision']}"
              f" -> {'PASS' if s['passed'] else 'FAIL ' + str(s.get('failure_class'))}")
    ok = n_pass == len(plain)
    for s in fixtures:
        caught = not s["passed"]
        ok &= caught
        print(f"  fixture {s['fixture']}: "
              f"{'CAUGHT (grading failed as required)' if caught else 'NOT CAUGHT -- BUG'}"
              f" class={s.get('failure_class')}")
    n_controls = 0
    for o in outcomes:
        for c in o["negative_controls"]:
            n_controls += 1
            assert grader._canon(c["state"]) != grader._canon(
                o["expected_state"])
    print(f"oracle negative controls: {n_controls} (all differ from "
          f"expected; validity reported per control in outcomes file)")
    groups = grader.group_summary(plain)
    for g, v in groups.items():
        print(f"  group {g}: {'ALL PASS' if v['all_pass'] else 'FAIL'} "
              f"({v['n']})")
        ok &= v["all_pass"]
    print("E2E:", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
