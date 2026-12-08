#!/usr/bin/env python3
"""Strict bench-grade scoring for composition DEV generations.

Minimal adapter in the exact style of tinker-bench/score_holdout98.py:
imports the bench grading functions from yang-learn/score_bench.py
verbatim (every composition-dev record is family "typed_edit",
graded by grade_te: the extracted JSON's "edits" array must
deep-equal fact.edits) and reads references from
skill-tranche/composition_dev/dev.jsonl instead of the bench files.
The established composition-dev headline is the semantic
state-application score (score_compdev_semantic.py); this strict
grade is reported alongside it, the same pairing PAIRED_COMPARISON.md
used for the v98 composition holdout (strict + semantic).

Usage: score_compdev_strict.py GENERATIONS_JSONL [OUT_JSON]
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent.parent))
from score_bench import GRADERS  # noqa: E402


def main() -> int:
    gens_path = Path(sys.argv[1])
    refs = {}
    for line in (HERE.parent / "dev.jsonl").read_text().splitlines():
        if line.strip():
            r = json.loads(line)
            refs[r["id"]] = r
    rows = []
    for line in gens_path.read_text().splitlines():
        if not line.strip():
            continue
        g = json.loads(line)
        rec = refs[g["id"]]
        ok, node_hit = GRADERS[rec["family"]](rec, g["generated"])
        rows.append({"id": g["id"], "family": rec["family"],
                     "scenario_group": rec.get("scenario_group"),
                     "pass": ok, "node_hit": node_hit,
                     "stopped_cleanly": g["stopped_cleanly"],
                     "output_tokens": g.get("output_tokens")})

    def agg(rs):
        n = len(rs)
        p = sum(r["pass"] for r in rs)
        return {"n": n, "pass": p,
                "pct": round(100 * p / n, 1) if n else None}

    out = {"overall": agg(rows), "by_family": {}}
    for fam in sorted({r["family"] for r in rows}):
        out["by_family"][fam] = agg([r for r in rows
                                      if r["family"] == fam])
    for label, rs in (("stopped", [r for r in rows
                                   if r["stopped_cleanly"]]),
                      ("not_stopped", [r for r in rows
                                       if not r["stopped_cleanly"]])):
        out[f"pass_when_{label}"] = agg(rs)
    out["rows"] = rows
    print(json.dumps({k: v for k, v in out.items() if k != "rows"},
                     indent=1))
    if len(sys.argv) > 2:
        Path(sys.argv[2]).write_text(json.dumps(out, indent=1) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
