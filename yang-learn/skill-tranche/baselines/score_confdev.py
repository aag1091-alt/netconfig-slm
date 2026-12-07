#!/usr/bin/env python3
"""Score conflict-order dev generations (board #278 baselines).

Grades each generation on the pinned dev set
(conflict_order/batch1/dev.jsonl, sha256 2e1e4f08...) on:

  * envelope compliance -- the whole output is one JSON object
    with exactly the keys {"conflict", "contradictions"},
    conflict a bool, and every contradiction an object with
    exactly {"earlier": int, "later": int,
    "winner": "allow"|"forbid", "overlap": "full"|"partial"};
  * verdict accuracy -- the parsed "conflict" bool vs the gold
    label (over all cases, and over envelope-compliant cases);
  * full exact -- the parsed object deep-equals the gold label.

Failure classes: unparseable, envelope_broken (JSON parsed but
shape wrong / verdict unreadable), verdict_wrong,
detail_wrong (verdict right, contradictions differ), clean.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
BATCH = HERE.parent / "conflict_order" / "batch1"


def envelope_ok(obj) -> bool:
    if not isinstance(obj, dict):
        return False
    if set(obj) != {"conflict", "contradictions"}:
        return False
    if not isinstance(obj["conflict"], bool):
        return False
    if not isinstance(obj["contradictions"], list):
        return False
    for c in obj["contradictions"]:
        if not isinstance(c, dict):
            return False
        if set(c) != {"earlier", "later", "winner", "overlap"}:
            return False
        if not isinstance(c["earlier"], int) or \
                not isinstance(c["later"], int):
            return False
        if c["winner"] not in ("allow", "forbid"):
            return False
        if c["overlap"] not in ("full", "partial"):
            return False
    return True


def main() -> int:
    gens_path = Path(sys.argv[1])
    metas = [json.loads(l) for l in
             (BATCH / "dev_meta.jsonl").read_text().splitlines()
             if l.strip()]
    gold = {m["id"]: m["label"] for m in metas}
    fam = {m["id"]: m["family"] for m in metas}
    gens = {}
    for l in gens_path.read_text().splitlines():
        if l.strip():
            r = json.loads(l)
            gens[r["id"]] = r["generated"]
    assert set(gens) == set(gold), \
        f"id mismatch: missing {sorted(set(gold) - set(gens))}"

    rows = []
    for mid in sorted(gold):
        text = gens[mid].strip()
        cls, verdict, exact = None, None, False
        try:
            obj = json.loads(text)
        except Exception:
            obj = None
            cls = "unparseable"
        if obj is not None:
            if isinstance(obj, dict) and \
                    isinstance(obj.get("conflict"), bool):
                verdict = obj["conflict"]
            if not envelope_ok(obj):
                cls = "envelope_broken"
            elif verdict != gold[mid]["conflict"]:
                cls = "verdict_wrong"
            elif obj != gold[mid]:
                cls = "detail_wrong"
            else:
                cls, exact = "clean", True
        rows.append({"id": mid, "family": fam[mid], "class": cls,
                     "verdict": verdict,
                     "gold_conflict": gold[mid]["conflict"],
                     "exact": exact, "generated": gens[mid]})

    n = len(rows)
    env = [r for r in rows if r["class"] not in
           ("unparseable", "envelope_broken")]
    summary = {
        "n": n,
        "envelope_compliant": len(env),
        "envelope_rate": round(len(env) / n, 4),
        "verdict_correct_all": sum(
            1 for r in rows if r["verdict"] is not None
            and r["verdict"] == r["gold_conflict"]),
        "verdict_accuracy_all": round(sum(
            1 for r in rows if r["verdict"] is not None
            and r["verdict"] == r["gold_conflict"]) / n, 4),
        "verdict_accuracy_envelope": round(sum(
            1 for r in env
            if r["verdict"] == r["gold_conflict"]) / len(env), 4)
        if env else None,
        "full_exact": sum(1 for r in rows if r["exact"]),
        "full_exact_rate": round(
            sum(1 for r in rows if r["exact"]) / n, 4),
        "classes": {},
        "confusion": {
            "gold_true_pred_true": sum(
                1 for r in rows if r["gold_conflict"]
                and r["verdict"] is True),
            "gold_true_pred_false": sum(
                1 for r in rows if r["gold_conflict"]
                and r["verdict"] is False),
            "gold_false_pred_true": sum(
                1 for r in rows if not r["gold_conflict"]
                and r["verdict"] is True),
            "gold_false_pred_false": sum(
                1 for r in rows if not r["gold_conflict"]
                and r["verdict"] is False),
            "no_verdict": sum(
                1 for r in rows if r["verdict"] is None),
        },
    }
    for r in rows:
        summary["classes"][r["class"]] = \
            summary["classes"].get(r["class"], 0) + 1
    print(json.dumps(summary, indent=1))
    out = gens_path.with_name(
        gens_path.name.replace("gens_", "scores_"))
    out.write_text(json.dumps(
        {"summary": summary, "rows": rows}, indent=1) + "\n")
    print(f"wrote {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
