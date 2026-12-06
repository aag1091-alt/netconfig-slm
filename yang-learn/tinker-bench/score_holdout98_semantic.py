#!/usr/bin/env python3
"""Semantic state-application scoring for the holdout_v98 paired
comparison (board #264 follow-up, Workstream 1).

Replaces the strict grade_te headline (deep-equal of the edits
array, which the v98 schema revision — the `keys` echo — makes
unreachable for the v71-schema arm) with state semantics:

  for each case, take the arm's recorded generation, extract its
  edits, and apply them to the case's stored before-instance with
  the project's deterministic applier (verify_v98.apply_mine —
  the independent verifier's applier, which reproduced all 568
  v98 after-instances at tranche time). Grade:

  (a) intended change achieved — the applied state canonically
      equals the stored gold after-instance. The `keys` echo
      lives in the edit objects, not the state, and the applier
      ignores it: state grading is inherently modulo that one
      documented schema difference, and nothing else.
  (b) preservation — the leaf diff before->applied removes
      nothing and touches only leaf paths in the gold intended
      diff (verify_v98.intended_mine from the gold edits).

  Failure categories are reported, never folded into silence:
    unparseable    — no JSON object with an edits list extracted
    unsupported_op — an edit whose op is not add_entry/set
                     (the only ops the gold schema and applier
                     define)
    invalid_edit   — a structurally malformed edit (missing
                     path/target/new) or one the applier rejects
                     (target entry or path does not resolve)
  A case with any bad edit is categorized (priority:
  unparseable > unsupported_op > invalid_edit) and not applied.

Usage: score_holdout98_semantic.py ARM=GENS_JSONL [ARM=GENS ...]
Writes scores_holdout98_semantic.json next to this script and
prints the aggregate table.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from score_bench import extract_json  # noqa: E402
from verify_v98 import apply_mine, diff_mine, intended_mine  # noqa: E402

CORPUS = HERE.parent / "corpus"
SUPPORTED_OPS = ("add_entry", "set")


def canon(obj) -> str:
    return json.dumps(obj, sort_keys=True)


def validate_edits(edits):
    """Returns (category, detail). category None = structurally
    applicable."""
    for i, e in enumerate(edits):
        if not isinstance(e, dict):
            return "invalid_edit", f"edit {i}: not an object"
        op = e.get("op")
        if op not in SUPPORTED_OPS:
            return "unsupported_op", f"edit {i}: op={op!r}"
        if not isinstance(e.get("path"), str) or not e["path"]:
            return "invalid_edit", f"edit {i}: missing path"
        tgt = e.get("target")
        if not isinstance(tgt, dict) or not isinstance(
                tgt.get("key"), dict):
            return "invalid_edit", f"edit {i}: missing target.key"
        if "new" not in e:
            return "invalid_edit", f"edit {i}: missing new"
        if op == "add_entry" and not isinstance(e["new"], dict):
            return "invalid_edit", f"edit {i}: add_entry new not object"
    return None, ""


def grade_case(rec, generated):
    before = json.loads((CORPUS / rec["fact"]["before_file"])
                        .read_text())
    after = json.loads((CORPUS / rec["fact"]["after_file"])
                       .read_text())
    target = rec["fact"]["composition"]["target_interface"]
    i_added, _i_removed, i_modified = intended_mine(
        rec["fact"]["edits"], target)
    intended_paths = ({p for p, _ in i_added}
                      | {p for p, _, _ in i_modified})
    row = {"id": rec["id"], "category": None, "detail": "",
           "applied": False, "intended_achieved": False,
           "preservation_ok": False, "semantic_pass": False,
           "n_edits": 0, "changed_paths": None,
           "removed_paths": None}
    obj = extract_json(generated)
    if obj is None or not isinstance(obj.get("edits"), list):
        row["category"] = "unparseable"
        row["detail"] = "no JSON object with an edits list"
        return row
    edits = obj["edits"]
    row["n_edits"] = len(edits)
    cat, detail = validate_edits(edits)
    if cat is not None:
        row["category"] = cat
        row["detail"] = detail
        return row
    try:
        applied = apply_mine(before, edits)
    except Exception as exc:  # noqa: BLE001
        row["category"] = "invalid_edit"
        row["detail"] = f"applier rejected: {type(exc).__name__}: {exc}"
        return row
    row["applied"] = True
    row["category"] = "applied"
    row["intended_achieved"] = canon(applied) == canon(after)
    d_added, d_removed, d_modified = diff_mine(before, applied)
    changed = ({p for p, _ in d_added}
               | {p for p, _, _ in d_modified})
    removed = {p for p, _ in d_removed}
    row["changed_paths"] = sorted(changed)
    row["removed_paths"] = sorted(removed)
    row["preservation_ok"] = (not removed
                              and changed <= intended_paths)
    row["semantic_pass"] = (row["intended_achieved"]
                            and row["preservation_ok"])
    return row


def aggregate(rows):
    n = len(rows)
    agg = {"n": n}
    for cat in ("unparseable", "unsupported_op", "invalid_edit",
                "applied"):
        agg[cat] = sum(1 for r in rows if r["category"] == cat)
    applied = [r for r in rows if r["applied"]]
    agg["intended_achieved"] = sum(
        1 for r in applied if r["intended_achieved"])
    agg["preservation_ok"] = sum(
        1 for r in applied if r["preservation_ok"])
    agg["semantic_pass"] = sum(
        1 for r in rows if r["semantic_pass"])
    agg["semantic_pass_pct"] = round(
        100 * agg["semantic_pass"] / n, 1) if n else None
    # among applied: the 2x2 of intended x preservation
    agg["applied_intended_and_preserved"] = sum(
        1 for r in applied if r["intended_achieved"]
        and r["preservation_ok"])
    agg["applied_intended_not_preserved"] = sum(
        1 for r in applied if r["intended_achieved"]
        and not r["preservation_ok"])
    agg["applied_preserved_not_intended"] = sum(
        1 for r in applied if not r["intended_achieved"]
        and r["preservation_ok"])
    agg["applied_neither"] = sum(
        1 for r in applied if not r["intended_achieved"]
        and not r["preservation_ok"])
    return agg


def main() -> int:
    refs = {}
    for line in (CORPUS / "holdout_v98.jsonl").read_text().splitlines():
        if line.strip():
            r = json.loads(line)
            refs[r["id"]] = r
    out = {"arms": {}}
    for spec in sys.argv[1:]:
        arm, _, path = spec.partition("=")
        gens = {}
        for line in Path(path).read_text().splitlines():
            if line.strip():
                g = json.loads(line)
                gens[g["id"]] = g["generated"]
        rows = [grade_case(refs[rid], gens[rid])
                for rid in sorted(refs)]
        out["arms"][arm] = {"aggregate": aggregate(rows),
                            "rows": rows}
        a = out["arms"][arm]["aggregate"]
        print(f"{arm}: n={a['n']} semantic_pass={a['semantic_pass']} "
              f"({a['semantic_pass_pct']}%) "
              f"intended={a['intended_achieved']} "
              f"preserved={a['preservation_ok']} "
              f"unparseable={a['unparseable']} "
              f"unsupported_op={a['unsupported_op']} "
              f"invalid_edit={a['invalid_edit']}")
    out_path = HERE / "scores_holdout98_semantic.json"
    out_path.write_text(json.dumps(out, indent=1) + "\n")
    print(f"wrote {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
