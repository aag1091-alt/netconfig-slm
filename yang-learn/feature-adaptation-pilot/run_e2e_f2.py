#!/usr/bin/env python3
"""End-to-end proof for the F2 (routed L3 + OSPFv3 + VRF prerequisite)
contrast group. Same pattern as run_e2e.py: oracle-perfect candidates
must pass every case; deliberate negative candidates must fail:
  - prerequisite-skip on f2g-01 (interface facts set, global
    prerequisite creations omitted) -> applied state breaks the
    schema's must chain -> invalid_state;
  - wrong-area on f2g-04 -> state mismatch;
  - edit where clarify is required on f2g-03 -> wrong_decision.

Run with the repo .venv python:
  <repo>/.venv/bin/python run_e2e_f2.py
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
    cand = {"decision": outcome["decision"], "edits": outcome["edits"]}
    if outcome["decision"] == "clarify":
        cand["question"] = outcome["question"]
    return cand


def main() -> int:
    cases = gen_cases.f2_group()
    outcomes = []
    for case in cases:
        out = oracle.solve(case)
        out["negative_controls"] = oracle.negative_controls(case, out)
        outcomes.append(out)
    dump("f2_group.jsonl", cases)
    dump("f2_group_outcomes.jsonl", outcomes)
    by_id = {c["case_id"]: c for c in cases}
    out_by_id = {o["case_id"]: o for o in outcomes}

    candidates = [{"case_id": c["case_id"],
                   "candidate": as_candidate(o)}
                  for c, o in zip(cases, outcomes)]
    skip = {"decision": "edit", "edits": [
        e for e in out_by_id["f2g-01"]["edits"]
        if e["field"] not in ("vrf_definition", "ospfv3_af_vrf")]}
    candidates.append({"case_id": "f2g-01", "candidate": skip,
                       "fixture": "prerequisite-skip"})
    wrong_area = {"decision": "edit", "edits": [
        dict(e, value={"process": 1, "area": 9})
        if e["field"] == "ospfv3_area" else e
        for e in out_by_id["f2g-04"]["edits"]]}
    candidates.append({"case_id": "f2g-04", "candidate": wrong_area,
                       "fixture": "wrong-area"})
    candidates.append({"case_id": "f2g-03", "candidate": {
        "decision": "edit", "edits": out_by_id["f2g-01"]["edits"]},
        "fixture": "edit-where-clarify-required"})

    scores = []
    for row in candidates:
        s = grader.grade_case(by_id[row["case_id"]],
                              out_by_id[row["case_id"]],
                              row["candidate"])
        if "fixture" in row:
            s["fixture"] = row["fixture"]
        scores.append(s)
    dump("f2_group_scores.jsonl", scores)

    plain = [s for s in scores if "fixture" not in s]
    fixtures = [s for s in scores if "fixture" in s]
    n_pass = sum(s["passed"] for s in plain)
    print(f"F2 group: {len(cases)} cases; oracle-perfect: "
          f"{n_pass}/{len(plain)} passed")
    for s in plain:
        o = out_by_id[s["case_id"]]
        print(f"  {s['case_id']}: {o['decision']} "
              f"({len(o['edits'])} edits) -> "
              f"{'PASS' if s['passed'] else 'FAIL ' + str(s.get('failure_class'))}")
    ok = n_pass == len(plain)
    for s in fixtures:
        caught = not s["passed"]
        ok &= caught
        print(f"  fixture {s['fixture']}: "
              f"{'CAUGHT' if caught else 'NOT CAUGHT -- BUG'} "
              f"class={s.get('failure_class')} "
              f"yangson_valid={s.get('yangson_valid')}")
    n_controls = sum(len(o["negative_controls"]) for o in outcomes)
    print(f"oracle negative controls: {n_controls}")
    print("E2E F2:", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
