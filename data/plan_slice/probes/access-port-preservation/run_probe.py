#!/usr/bin/env python3
"""Access-port preservation probe: mechanical leaf diff + comparison.

Measurement only (the lab-check rule: a diff is a measurement, not a
transformation). This script flattens the two authored raw-JSON states
(state_S.json, state_Sprime.json) to leaf paths, computes the actual
diff, and compares it against the PRE-REGISTERED expected_diff.json,
which was hand-written from the pinned schema before any validation
run. It never modifies the states, the expected diff, or the library.

The yangson verdicts of record come from the project's own
yang-learn/validate_instances.py (unmodified), run separately; see
yangson_verdict.jsonl in this directory.

Usage (from the repo root):
  .venv/bin/python \
    data/plan_slice/probes/access-port-preservation/run_probe.py
Writes actual_diff.json and comparison.json next to this script.
Exit code 0 iff actual diff == expected diff exactly.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

# Key leaf used to index each list in the flattened path convention.
LIST_KEYS = ("name", "vlan-id")


def flatten(node, prefix: str, out: dict) -> None:
    if isinstance(node, dict):
        if not node:  # empty object = presence leaf
            out[prefix] = {}
            return
        for key in sorted(node):
            flatten(node[key], f"{prefix}/{key}" if prefix else key, out)
    elif isinstance(node, list):
        for i, elem in enumerate(node):
            tag = None
            if isinstance(elem, dict):
                for k in LIST_KEYS:
                    if k in elem and not isinstance(elem[k], (dict, list)):
                        tag = str(elem[k])
                        break
            flatten(elem, f"{prefix}[{tag if tag is not None else i}]", out)
    else:
        out[prefix] = node


def leaf_map(state: dict) -> dict:
    out: dict = {}
    flatten(state, "", out)
    return out


def compute_diff(before: dict, after: dict) -> dict:
    b, a = leaf_map(before), leaf_map(after)
    added = [{"path": p, "value": a[p]} for p in sorted(a) if p not in b]
    removed = [{"path": p, "value": b[p]} for p in sorted(b) if p not in a]
    modified = [{"path": p, "from": b[p], "to": a[p]}
                for p in sorted(a) if p in b and a[p] != b[p]]
    return {"added": added, "removed": removed, "modified": modified}


def norm(entries: list) -> set:
    return {(e["path"], json.dumps(e.get("value"), sort_keys=True))
            for e in entries}


def main() -> int:
    before = json.loads((HERE / "state_S.json").read_text())
    after = json.loads((HERE / "state_Sprime.json").read_text())
    expected = json.loads((HERE / "expected_diff.json").read_text())
    actual = compute_diff(before, after)
    (HERE / "actual_diff.json").write_text(
        json.dumps(actual, indent=1, sort_keys=True) + "\n")

    mismatches = []
    for section in ("added", "removed"):
        exp, act = norm(expected[section]), norm(actual[section])
        for p, v in sorted(exp - act):
            mismatches.append({"section": section, "kind": "expected_missing",
                               "path": p, "value": json.loads(v)})
        for p, v in sorted(act - exp):
            mismatches.append({"section": section, "kind": "unexpected_present",
                               "path": p, "value": json.loads(v)})
    if actual["modified"] or expected["modified"]:
        mismatches.append({"section": "modified",
                           "kind": "modified_leaves_present",
                           "actual": actual["modified"],
                           "expected": expected["modified"]})
    comparison = {
        "probe": "access-port-preservation",
        "preservation": "PASS" if not mismatches else "FAIL",
        "actual_counts": {k: len(v) for k, v in actual.items()},
        "expected_counts": {k: len(expected[k])
                            for k in ("added", "removed", "modified")},
        "mismatches": mismatches,
    }
    (HERE / "comparison.json").write_text(
        json.dumps(comparison, indent=1, sort_keys=True) + "\n")
    print(json.dumps(comparison, indent=1, sort_keys=True))
    return 0 if not mismatches else 1


if __name__ == "__main__":
    raise SystemExit(main())
