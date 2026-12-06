#!/usr/bin/env python3
"""Score NetConfEval step-1 generations with the paper's verifier
approach.

The shipped HF dataset contains no scoring code. This implements
the authors' verifier semantics from RedHatResearch/NetConfEval
(netconfeval/common/utils.py `compare_result`, retrieved
2026-12-05), applied to single-turn JSON generations:

  * The generated spec is the first complete JSON object in the
    generation (string-aware scan, same extractor as
    score_bench.py). For the conflict subset the object is
    {"conflict": bool, "spec": {...}} and the spec is taken from
    "spec" (falling back to the object itself if it has the three
    spec keys at top level).
  * Before comparison, spaces are stripped from the result's
    waypoint/loadbalancing keys, exactly as the authors' main
    script does (expected keys are "(source,subnet)" with no
    space).
  * compare_result counting, mirrored faithfully:
      total_expected = # expected reachability (router,subnet)
        pairs + # waypoint keys + # loadbalancing keys
      fail = expected entries absent from the result
      success = total_expected - fail
      wrong = result entries absent from the expected (a result
        reachability entry whose (router,subnet) is an expected
        waypoint key is NOT counted wrong -- the authors'
        exemption)
      item accuracy = success / total_expected
    One authors' quirk is preserved: their waypoint membership
    test contains an always-truthy generator expression, so in
    effect only the waypoint KEY's presence is checked, not its
    switch list. Mirrored as key-presence so numbers stay
    comparable to the paper's.
  * Aggregates reported: mean per-item accuracy (the paper's
    headline), summed success/total_expected, summed wrong,
    format errors (no JSON object extracted), and a whole-spec
    exact-match rate (order-insensitive deep equality after the
    same key normalization) as a secondary stat.
  * Conflict subset additionally: conflict-flag accuracy
    (predicted "conflict" vs the row's conflict_exist; a missing
    or unparseable flag counts as wrong), with the confusion
    counts.

Usage: score_netconfeval.py GENS_JSONL SOURCE_JSONL [OUT_JSON]
where SOURCE is the original step_1_*.jsonl (row order = the
numeric suffix of the generation ids).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from score_bench import extract_json  # noqa: E402


def check_reach(router, subnet, spec):
    return subnet in spec.get("reachability", {}).get(router, [])


def check_waypoint_key(key, spec):
    # Authors' check_value_exists_in_waypoint reduces to key
    # presence (their generator expression is always truthy).
    return key in spec.get("waypoint", {})


def check_lb(key, num, spec):
    lb = spec.get("loadbalancing", {})
    if key not in lb:
        return False
    try:
        return int(lb[key]) == int(num)
    except (TypeError, ValueError):
        return False


def compare_result(expected, result):
    """Returns (total_expected, fail, wrong) with the authors'
    counting."""
    total_expected = 0
    fail = 0
    wrong = 0
    for router, subnets in expected.get("reachability", {}).items():
        for subnet in subnets:
            total_expected += 1
            if not check_reach(router, subnet, result):
                fail += 1
    for key in expected.get("waypoint", {}):
        total_expected += 1
        if not check_waypoint_key(key, result):
            fail += 1
    for key, num in expected.get("loadbalancing", {}).items():
        total_expected += 1
        if not check_lb(key, num, result):
            fail += 1
    for router, subnets in result.get("reachability", {}).items():
        for subnet in subnets:
            if not check_reach(router, subnet, expected):
                if f"({router},{subnet})" not in \
                        expected.get("waypoint", {}):
                    wrong += 1
    for key in result.get("waypoint", {}):
        if not check_waypoint_key(key, expected):
            wrong += 1
    for key, num in result.get("loadbalancing", {}).items():
        if not check_lb(key, num, expected):
            wrong += 1
    return total_expected, fail, wrong


def normalize_spec(spec):
    """Strip spaces from waypoint/loadbalancing keys (authors'
    main-script normalization)."""
    out = dict(spec)
    for field in ("waypoint", "loadbalancing"):
        if field in out and isinstance(out[field], dict):
            out[field] = {k.replace(" ", ""): v
                          for k, v in out[field].items()}
    return out


def deep_norm(obj):
    if isinstance(obj, dict):
        return {k: deep_norm(obj[k]) for k in sorted(obj)}
    if isinstance(obj, list):
        return sorted((deep_norm(x) for x in obj),
                      key=lambda x: json.dumps(x, sort_keys=True))
    return obj


def main() -> int:
    gens_path, src_path = Path(sys.argv[1]), Path(sys.argv[2])
    src = [json.loads(l) for l in src_path.read_text().splitlines()
           if l.strip()]
    is_conflict = "conflict" in src_path.name
    rows = []
    for line in gens_path.read_text().splitlines():
        if not line.strip():
            continue
        g = json.loads(line)
        idx = int(g["id"].split("-")[-1])
        srow = src[idx]
        expected = json.loads(srow["expected"])
        obj = extract_json(g["generated"])
        fmt_error = obj is None
        spec = None
        pred_conflict = None
        if obj is not None:
            if is_conflict:
                pred_conflict = obj.get("conflict")
                spec = obj.get("spec")
                if not isinstance(spec, dict) and \
                        "reachability" in obj:
                    spec = obj
            else:
                spec = obj
        if not isinstance(spec, dict):
            spec = {}
            fmt_error = True
        spec = normalize_spec(spec)
        total_expected, fail, wrong = compare_result(expected, spec)
        acc = (total_expected - fail) / total_expected \
            if total_expected else 0.0
        rows.append({
            "id": g["id"], "accuracy": round(acc, 4),
            "total_expected": total_expected, "fail": fail,
            "wrong": wrong, "format_error": fmt_error,
            "exact_match": deep_norm(spec) == deep_norm(expected),
            "pred_conflict": pred_conflict,
            "true_conflict": srow.get("conflict_exist"),
            "stopped_cleanly": g.get("stopped_cleanly"),
            "output_tokens": g.get("output_tokens"),
        })
    n = len(rows)
    agg = {
        "n": n,
        "mean_accuracy": round(
            sum(r["accuracy"] for r in rows) / n, 4) if n else None,
        "total_expected": sum(r["total_expected"] for r in rows),
        "success": sum(r["total_expected"] - r["fail"]
                       for r in rows),
        "wrong": sum(r["wrong"] for r in rows),
        "format_errors": sum(r["format_error"] for r in rows),
        "exact_match": sum(r["exact_match"] for r in rows),
        "stopped_cleanly": sum(1 for r in rows
                               if r["stopped_cleanly"]),
    }
    agg["micro_accuracy"] = round(
        agg["success"] / agg["total_expected"], 4) \
        if agg["total_expected"] else None
    if is_conflict:
        scored = [r for r in rows]
        correct = sum(1 for r in scored
                      if r["pred_conflict"] is not None
                      and bool(r["pred_conflict"])
                      == bool(r["true_conflict"]))
        agg["conflict_flag"] = {
            "n": n, "correct": correct,
            "accuracy": round(correct / n, 4) if n else None,
            "tp": sum(1 for r in scored
                      if r["pred_conflict"] and r["true_conflict"]),
            "fp": sum(1 for r in scored
                      if r["pred_conflict"] and not r["true_conflict"]),
            "tn": sum(1 for r in scored
                      if r["pred_conflict"] is not None
                      and not r["pred_conflict"]
                      and not r["true_conflict"]),
            "fn": sum(1 for r in scored
                      if not r["pred_conflict"] and r["true_conflict"]),
            "missing_flag": sum(1 for r in scored
                                if r["pred_conflict"] is None),
        }
    print(json.dumps(agg, indent=1))
    if len(sys.argv) > 3:
        Path(sys.argv[3]).write_text(
            json.dumps({"aggregate": agg, "rows": rows}, indent=1)
            + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
