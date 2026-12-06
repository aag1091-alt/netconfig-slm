#!/usr/bin/env python3
"""Classify candidate conflict-dev generations: format vs
decision (board #264 follow-up, Workstreams 2 and 3).

For each generation on the synthetic dev set:

  envelope flag — the benchmark's own rule (score_netconfeval):
  the first complete JSON object carries a boolean "conflict".
  recovered verdict — when no envelope flag exists, a verdict is
  recovered from the raw text ONLY by these conservative rules,
  in order:
    1. a "conflict": true|false pair anywhere in the text
       (malformed/truncated JSON the extractor rejected);
    2. text starting with "no conflict" -> False;
    3. text starting with "conflict: true" -> True,
       "conflict: false" -> False;
    4. text starting with "conflict" -> True.
  Anything else recovers nothing.

  Categories (mutually exclusive):
    clean_pass       envelope flag present and correct
    format_failure   no envelope flag, recovered verdict correct
                     (the decision was right; the envelope was not)
    decision_failure a verdict (envelope or recovered) that is
                     wrong
    no_verdict       no envelope flag and nothing recoverable

Also emits devconf_source_conflict.jsonl (rows in id order,
"expected" as a JSON string) so the unmodified benchmark scorer
can produce directly comparable aggregates for any dev gens file.

Usage: classify_conflict_dev.py GENS_JSONL [OUT_JSON]
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from score_bench import extract_json  # noqa: E402

PAIR = re.compile(r'"conflict"\s*:\s*(true|false)')
NO_CONF = re.compile(r'^\s*no\s+conflict\b', re.IGNORECASE)
CONF_COLON = re.compile(r'^\s*conflict\s*:\s*(true|false)',
                        re.IGNORECASE)
CONF_BARE = re.compile(r'^\s*conflict\b', re.IGNORECASE)


def recover_verdict(text: str):
    m = PAIR.search(text)
    if m:
        return m.group(1) == "true"
    if NO_CONF.match(text):
        return False
    m = CONF_COLON.match(text)
    if m:
        return m.group(1).lower() == "true"
    if CONF_BARE.match(text):
        return True
    return None


def classify(generated: str, truth: bool) -> dict:
    obj = extract_json(generated)
    flag = None
    envelope_full = False
    if isinstance(obj, dict) and isinstance(
            obj.get("conflict"), bool):
        flag = obj["conflict"]
        envelope_full = isinstance(obj.get("spec"), dict)
    if flag is not None:
        cat = "clean_pass" if flag == truth else "decision_failure"
        return {"category": cat, "verdict": flag,
                "verdict_source": "envelope",
                "envelope_full": envelope_full}
    rec = recover_verdict(generated)
    if rec is None:
        return {"category": "no_verdict", "verdict": None,
                "verdict_source": None, "envelope_full": False}
    cat = "format_failure" if rec == truth else "decision_failure"
    return {"category": cat, "verdict": rec,
            "verdict_source": "recovered",
            "envelope_full": False}


def main() -> int:
    gens_path = Path(sys.argv[1])
    truth = {}
    order = []
    for line in (HERE / "devconf_truth.jsonl").read_text() \
            .splitlines():
        if line.strip():
            t = json.loads(line)
            truth[t["id"]] = t
            order.append(t["id"])
    # benchmark-scorer-compatible source (row order = id number)
    src_path = HERE / "devconf_source_conflict.jsonl"
    with src_path.open("w") as fh:
        for rid in sorted(order,
                          key=lambda x: int(x.split("-")[-1])):
            t = truth[rid]
            fh.write(json.dumps({
                "expected": json.dumps(t["expected"]),
                "conflict_exist": t["conflict_exist"]}) + "\n")
    rows = []
    for line in gens_path.read_text().splitlines():
        if not line.strip():
            continue
        g = json.loads(line)
        t = truth[g["id"]]
        c = classify(g["generated"], t["conflict_exist"])
        rows.append({"id": g["id"],
                     "true_conflict": t["conflict_exist"],
                     "conflict_type": t["conflict_type"],
                     **c,
                     "generated_head": g["generated"][:80]})
    n = len(rows)
    agg = {"n": n}
    for cat in ("clean_pass", "format_failure", "decision_failure",
                "no_verdict"):
        agg[cat] = sum(1 for r in rows if r["category"] == cat)
    agg["envelope_flag_rate"] = round(
        sum(1 for r in rows if r["verdict_source"] == "envelope")
        / n, 4) if n else None
    agg["benchmark_rule_flag_accuracy"] = round(
        agg["clean_pass"] / n, 4) if n else None
    agg["verdict_accuracy_recovered"] = round(
        sum(1 for r in rows if r["verdict"] is not None
            and r["verdict"] == r["true_conflict"]) / n, 4) \
        if n else None
    for label, sub in (("conflict_cases",
                        [r for r in rows if r["true_conflict"]]),
                       ("consistent_cases",
                        [r for r in rows if not r["true_conflict"]])):
        m = len(sub)
        agg[label] = {"n": m, **{
            cat: sum(1 for r in sub if r["category"] == cat)
            for cat in ("clean_pass", "format_failure",
                        "decision_failure", "no_verdict")}}
    print(json.dumps(agg, indent=1))
    if len(sys.argv) > 2:
        Path(sys.argv[2]).write_text(json.dumps(
            {"aggregate": agg, "rows": rows}, indent=1) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
