#!/usr/bin/env python3
"""Build the per-case outcomes file for NetConfEval step 1.

Merges the per-row outputs of score_netconfeval.py (its OUT_JSON
files: scores_nce_{trans,conf}_{base,full}.json) into one JSONL
with one row per (task, item, arm):

  {task, id, arm, accuracy, total_expected, fail, wrong,
   exact_match, format_error, pred_conflict, true_conflict,
   stopped_cleanly, output_tokens}

Covers all step-1 items for both arms: translation 1,665 x 2 and
conflict 1,680 x 2 (full set). Asserts the expected row counts so
a partial scores file cannot silently produce a partial outcomes
file.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXPECT = {("trans", "base"): 1665, ("trans", "full"): 1665,
          ("conf", "base"): 1680, ("conf", "full"): 1680}


def main() -> int:
    out_path = HERE / "step1_percase_outcomes.jsonl"
    n = 0
    with out_path.open("w") as fh:
        for (task, arm), want in sorted(EXPECT.items()):
            src = HERE / f"scores_nce_{task}_{arm}.json"
            data = json.loads(src.read_text())
            rows = data["rows"]
            assert len(rows) == want, \
                f"{src}: {len(rows)} rows, expected {want}"
            ids = [r["id"] for r in rows]
            assert len(set(ids)) == want, f"{src}: duplicate ids"
            for r in rows:
                fh.write(json.dumps({
                    "task": task, "id": r["id"], "arm": arm,
                    "accuracy": r["accuracy"],
                    "total_expected": r["total_expected"],
                    "fail": r["fail"], "wrong": r["wrong"],
                    "exact_match": r["exact_match"],
                    "format_error": r["format_error"],
                    "pred_conflict": r["pred_conflict"],
                    "true_conflict": r["true_conflict"],
                    "stopped_cleanly": r["stopped_cleanly"],
                    "output_tokens": r["output_tokens"],
                }) + "\n")
                n += 1
    print(f"wrote {n} rows -> {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
