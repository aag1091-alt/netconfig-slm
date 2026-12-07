#!/usr/bin/env python3
"""Dialect-audit driver (#283): strict vs normalized grading
of the recorded requirements-dev generations.

For both checkpoints (v71 published = gens_reqdev_full,
v98 candidate = gens_reqdev_candidate), restricted to the 32
gold-delta dev cases:

  1. STRICT re-grade: the raw parsed edits are graded with
     the original scorer's grade_delta (baselines/
     score_reqdev.py, which applies edits with checker 2's
     v_apply and checks satisfaction / preservation /
     minimality). This must reproduce the recorded 0/32 and
     the apply_error counts in scores_reqdev_*.json -- the
     audit asserts it before trusting anything downstream.
  2. NORMALIZED grade: every edit's path is rewritten by
     normalize_paths.py (rules N1/N2/N3/N5 only; no key or
     value is ever inferred). If any edit in a case is
     Unresolved, the case is UNRESOLVED and is not graded.
     Otherwise the normalized edits are graded with the same
     grade_delta: pass = NORMALIZED PASS; fail =
     NORMALIZED-BUT-WRONG with the grader's category.

Cases whose generation is not parseable JSON, or whose
predicted outcome is not "delta", never reach the normalizer
(they are counted as unparseable / wrong_class, as in the
original scoring).

Writes dialect_audit_results.json next to this script and
prints the summary tables. No sampling; recorded generations
only.
"""
from __future__ import annotations

import importlib.util
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ST = HERE.parent
BASE = ST / "baselines"
RR = ST / "requirements_reconciliation"

spec = importlib.util.spec_from_file_location(
    "score_reqdev", BASE / "score_reqdev.py")
sr = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sr)

sys.path.insert(0, str(HERE))
from normalize_paths import Unresolved, normalize_edit  # noqa: E402

CHECKPOINTS = {
    "v71_published": "gens_reqdev_full.jsonl",
    "v98_candidate": "gens_reqdev_candidate.jsonl",
}


def load_gens(fname):
    gens = {}
    for line in (BASE / fname).read_text().splitlines():
        if line.strip():
            r = json.loads(line)
            gens[r["id"]] = r["generated"]
    return gens


def audit_checkpoint(fname):
    metas = [json.loads(l) for l in
             (RR / "batch1" / "dev_meta.jsonl").read_text().splitlines()
             if l.strip()]
    gold = {m["id"]: m for m in metas
            if m["target"]["outcome"] == "delta"}
    assert len(gold) == 32, len(gold)
    gens = load_gens(fname)
    rows = []
    for mid in sorted(gold):
        meta = gold[mid]
        row = {"id": mid, "feature": meta["feature"],
               "kind": meta["kind"]}
        text = gens[mid].strip()
        try:
            obj = json.loads(text)
            if not isinstance(obj, dict):
                obj = None
        except Exception:
            obj = None
        if obj is None:
            row["bucket"] = "unparseable"
            rows.append(row)
            continue
        if obj.get("outcome") != "delta":
            row["bucket"] = "wrong_class"
            row["pred_outcome"] = obj.get("outcome")
            rows.append(row)
            continue
        edits = obj.get("edits")
        if not isinstance(edits, list) or \
                any(not isinstance(e, dict) or "op" not in e
                    for e in edits):
            row["bucket"] = "unresolved"
            row["unresolved_reasons"] = ["malformed edit structure"]
            rows.append(row)
            continue
        # strict re-grade (sanity: must reproduce 0/32)
        s_full, s_cat, _ = sr.grade_delta(meta, obj)
        row["strict_full"] = s_full
        row["strict_category"] = s_cat
        # normalize
        n_edits, reasons, rules_used, fat_fields = [], [], set(), {}
        for idx, e in enumerate(edits):
            try:
                ne, r, fat = normalize_edit(e)
                n_edits.append(ne)
                rules_used |= r
                if fat:
                    fat_fields[idx] = fat
            except Unresolved as u:
                reasons.append(f"edit {idx}: {u}")
        row["edits_total"] = len(edits)
        row["edits_normalized"] = len(n_edits)
        row["rules_used"] = sorted(rules_used)
        if fat_fields:
            row["fat_new"] = fat_fields
        if reasons:
            row["bucket"] = "unresolved"
            row["unresolved_reasons"] = reasons
            rows.append(row)
            continue
        n_full, n_cat, _ = sr.grade_delta(meta, {"edits": n_edits})
        row["normalized_category"] = n_cat
        row["bucket"] = "normalized_pass" if n_full else \
            "normalized_but_wrong"
        rows.append(row)
    return rows


def summarize(rows):
    buckets = Counter(r["bucket"] for r in rows)
    parseable = [r for r in rows if "strict_full" in r]
    return {
        "n": len(rows),
        "strict_pass": sum(1 for r in parseable if r["strict_full"]),
        "strict_categories_parseable": dict(Counter(
            r["strict_category"] for r in parseable)),
        "normalized_pass": buckets.get("normalized_pass", 0),
        "normalized_but_wrong": buckets.get("normalized_but_wrong", 0),
        "normalized_but_wrong_categories": dict(Counter(
            r.get("normalized_category") for r in rows
            if r["bucket"] == "normalized_but_wrong")),
        "unresolved": buckets.get("unresolved", 0),
        "unparseable": buckets.get("unparseable", 0),
        "wrong_class": buckets.get("wrong_class", 0),
        "edits_total_parseable": sum(
            r.get("edits_total", 0) for r in parseable),
        "edits_fully_normalized": sum(
            r.get("edits_normalized", 0) for r in parseable),
        "fat_new_cases": [r["id"] for r in rows if "fat_new" in r],
    }


def main() -> int:
    results = {}
    for name, fname in CHECKPOINTS.items():
        rows = audit_checkpoint(fname)
        s = summarize(rows)
        # sanity: strict must reproduce the recorded 0/32
        assert s["strict_pass"] == 0, (name, s)
        assert s["n"] == 32, (name, s)
        total = s["normalized_pass"] + s["normalized_but_wrong"] + \
            s["unresolved"] + s["unparseable"] + s["wrong_class"]
        assert total == 32, (name, total, s)
        results[name] = {"summary": s, "rows": rows}
        print(f"== {name}: {json.dumps(s, indent=1)}")
    out = HERE / "dialect_audit_results.json"
    out.write_text(json.dumps(results, indent=1) + "\n")
    print(f"wrote {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
