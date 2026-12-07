#!/usr/bin/env python3
"""Score requirements-reconciliation dev generations (#278).

Grades each generation on the pinned dev set
(requirements_reconciliation/batch1/dev.jsonl, sha256 c0fedcd1...)
on two levels:

  * outcome-class accuracy -- the predicted "outcome"
    (delta / no-op / clarify) vs the gold target's outcome;
  * full correctness, graded semantically with checker 2's own
    machinery (verify_batch: v_apply, satisfies, v_flatten,
    v_assertions):
      - gold delta: model edits apply cleanly, the resulting
        state satisfies every requirement, the leaf diff is
        exactly the touched paths (preservation), and dropping
        any single edit breaks satisfaction (minimality);
      - gold no-op: model emits no-op with no edits;
      - gold clarify: model emits clarify with the gold reason
        and the gold detail leaf.

Per-gold-class breakdowns and delta failure categories
(wrong_class, unparseable, apply_error, unsatisfied,
preservation, non_minimal) are reported. Edit-set identity with
the gold edits is recorded as a secondary statistic only --
semantic equivalence is the grade.
"""
from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
RR = HERE.parent / "requirements_reconciliation"
BATCH = RR / "batch1"

spec = importlib.util.spec_from_file_location(
    "rr_verify", RR / "verify_batch.py")
vb = importlib.util.module_from_spec(spec)
spec.loader.exec_module(vb)


def canon(e):
    return json.dumps(e, sort_keys=True)


def touched_paths(model_edits, entries):
    touched = set()
    for e in model_edits:
        if e.get("op") == "set":
            touched.add(e["path"])
        elif e.get("op") == "add_entry":
            hit = None
            for ep, (lp, key) in entries.items():
                if lp == e["path"] and key == e.get("key"):
                    hit = ep
                    break
            if hit is None:
                base = e["path"].rstrip("/").split("/")[-1]
                fields = vb.KEYMAP.get(base, list(e.get("key", {})))
                hit = e["path"] + "[" + ",".join(
                    str(e["key"][f]) for f in fields) + "]"
            touched.add(hit)
        else:
            touched.add(f"<bad-op:{e.get('op')}>")
    return touched


def grade_delta(meta, obj):
    """Returns (full_correct, category, edit_exact)."""
    gold_edits = meta["target"]["edits"]
    edits = obj.get("edits")
    if not isinstance(edits, list) or \
            any(not isinstance(e, dict) or "op" not in e
                for e in edits):
        return False, "malformed_edits", False
    edit_exact = [canon(e) for e in edits] == \
        [canon(e) for e in gold_edits]
    reqs = meta["requirements"]
    try:
        s2 = vb.v_apply(meta["state"], edits)
    except Exception:
        return False, "apply_error", edit_exact
    if not all(vb.satisfies(s2, r) for r in reqs):
        return False, "unsatisfied", edit_exact
    pairs, entries, missing = [], {}, []
    for r in reqs:
        p, e, m = vb.v_assertions(r)
        pairs.extend(p)
        entries.update(e)
        missing.extend(m)
    f0, f1 = vb.v_flatten(meta["state"]), vb.v_flatten(s2)
    changed = {p for p in set(f0) | set(f1) if f0.get(p) != f1.get(p)}
    if changed != touched_paths(edits, entries):
        return False, "preservation", edit_exact
    for i in range(len(edits)):
        sub = edits[:i] + edits[i + 1:]
        try:
            s3 = vb.v_apply(meta["state"], sub)
            still = all(vb.satisfies(s3, r) for r in reqs)
        except Exception:
            still = False
        if still:
            return False, "non_minimal", edit_exact
    return True, "clean", edit_exact


def main() -> int:
    gens_path = Path(sys.argv[1])
    metas = [json.loads(l) for l in
             (BATCH / "dev_meta.jsonl").read_text().splitlines()
             if l.strip()]
    gold = {m["id"]: m for m in metas}
    gens = {}
    for l in gens_path.read_text().splitlines():
        if l.strip():
            r = json.loads(l)
            gens[r["id"]] = r["generated"]
    assert set(gens) == set(gold), \
        f"id mismatch: missing {sorted(set(gold) - set(gens))}"

    rows = []
    for mid in sorted(gold):
        meta = gold[mid]
        target = meta["target"]
        gclass = target["outcome"]
        text = gens[mid].strip()
        try:
            obj = json.loads(text)
            if not isinstance(obj, dict):
                obj = None
        except Exception:
            obj = None
        pclass = obj.get("outcome") if obj else None
        if pclass not in ("delta", "no-op", "clarify"):
            pclass = "unparseable" if obj is None else "other"
        class_ok = pclass == gclass
        full, cat, edit_exact = False, None, False
        if obj is None:
            cat = "unparseable"
        elif not class_ok:
            cat = "wrong_class"
        elif gclass == "delta":
            full, cat, edit_exact = grade_delta(meta, obj)
        elif gclass == "no-op":
            full = obj.get("edits") in ([], None)
            cat = "clean" if full else "noop_with_edits"
        elif gclass == "clarify":
            full = obj.get("reason") == target["reason"] and \
                obj.get("detail") == target["detail"]
            if full:
                cat = "clean"
            elif obj.get("reason") != target["reason"]:
                cat = "clarify_wrong_reason"
            else:
                cat = "clarify_wrong_detail"
        rows.append({"id": mid, "feature": meta["feature"],
                     "gold_class": gclass, "pred_class": pclass,
                     "class_ok": class_ok, "full_correct": full,
                     "category": cat, "edit_exact": edit_exact,
                     "generated": gens[mid]})

    def agg(rs):
        n = len(rs)
        return {
            "n": n,
            "class_correct": sum(1 for r in rs if r["class_ok"]),
            "class_accuracy": round(
                sum(1 for r in rs if r["class_ok"]) / n, 4) if n
            else None,
            "full_correct": sum(1 for r in rs if r["full_correct"]),
            "full_accuracy": round(
                sum(1 for r in rs if r["full_correct"]) / n, 4)
            if n else None,
            "categories": {c: sum(1 for r in rs
                                  if r["category"] == c)
                           for c in sorted({r["category"]
                                            for r in rs})},
        }

    summary = {"overall": agg(rows), "by_gold_class": {}}
    for gc in ("delta", "no-op", "clarify"):
        sub = [r for r in rows if r["gold_class"] == gc]
        a = agg(sub)
        a["edit_exact"] = sum(1 for r in sub if r["edit_exact"])
        summary["by_gold_class"][gc] = a
    summary["confusion"] = {}
    for r in rows:
        k = f"{r['gold_class']}->{r['pred_class']}"
        summary["confusion"][k] = summary["confusion"].get(k, 0) + 1
    print(json.dumps(summary, indent=1))
    out = gens_path.with_name(
        gens_path.name.replace("gens_", "scores_"))
    out.write_text(json.dumps(
        {"summary": summary, "rows": rows}, indent=1) + "\n")
    print(f"wrote {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
