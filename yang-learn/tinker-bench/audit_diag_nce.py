#!/usr/bin/env python3
"""Diagnostic audit, Part 1 (board #274): independent re-derivation
of NetConfEval step-1 conflict semantics + stratified paired audit
of scorer expectations vs model outputs.

INDEPENDENT CHECKER: written for this audit from the requirement
language itself. It shares no code with score_netconfeval.py (the
frozen official scorer, unmodified and unimported here). It parses
the English requirements into formal statements with its own
template grammar, then applies first-principles semantics:

  conflict <=> (same (location,prefix) both reachable and
               unreachable)
            OR (same (location,prefix,waypoint) both required
               and forbidden)
            OR (same (location,prefix) given two different
               load-balancing path counts)

The benchmark's expected spec is likewise re-derived: positive
statements only (negations never enter the spec), and for a
load-balancing contradiction the last-stated count is retained.

Outputs (diagnostic only; the benchmark and its frozen scores are
NOT changed):
  audit_diag_nce_sample.jsonl  per-case grades for the sample
  audit_diag_summary.json      strata, official vs diagnostic
                               counts, full-set diagnostic verdict
                               recovery for both arms
"""
from __future__ import annotations

import json
import random
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
NCE = HERE.parent.parent.parent / "benchmarks" / "netconfeval"
SEED = 20261206

# ------------------------------------------------------------------
# Independent requirement parser (this audit's own grammar)
# ------------------------------------------------------------------
PFX = r"(\d+\.\d+\.\d+\.\d+/\d+)"
LOC = r"([a-z]+)"
NUM = r"(one|two|three|four|five|six|seven|eight|nine|ten|\d+)"
NUMMAP = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5,
          "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10}

# (regex, kind, group-order) -- kinds: rp/rn (reach +/-), wp/wn
# (waypoint +/-), lb. Group order "lp" = (loc, pfx, ...),
# "pl" = (pfx, loc, ...).
GRAMMAR = [
    (rf"^{LOC} can reach {PFX}\.$", "rp", "lp"),
    (rf"^Traffic originating from {LOC} can reach the subnet "
     rf"{PFX}\.$", "rp", "lp"),
    (rf"^The subnet {PFX} is reachable from {LOC}\.$", "rp", "pl"),
    (rf"^Connectivity from {LOC} to {PFX} is established\.$",
     "rp", "lp"),
    (rf"^{PFX} is accessible from {LOC}\.$", "rp", "pl"),
    (rf"^{LOC} cannot reach {PFX}\.$", "rn", "lp"),
    (rf"^Routing traffic between {LOC} and {PFX} goes via "
     rf"{LOC}\.$", "wp", "lp"),
    (rf"^To reach {PFX} from {LOC}, traffic is directed through "
     rf"{LOC}\.$", "wp", "pl"),
    (rf"^Traffic from {LOC} to {PFX} passes through {LOC}\.$",
     "wp", "lp"),
    (rf"^The path between {LOC} and {PFX} involves {LOC}\.$",
     "wp", "lp"),
    (rf"^The route from {LOC} to {PFX} includes {LOC}\.$",
     "wp", "lp"),
    (rf"^Traffic from {LOC} to {PFX} should not passes through "
     rf"{LOC}\.$", "wn", "lp"),
    (rf"^The number of paths between {LOC} and {PFX} should be "
     rf"{NUM}\.$", "lb", "lp"),
    (rf"^To reach {PFX} from {LOC}, traffic is balanced on {NUM} "
     rf"paths\.$", "lb", "pl"),
    (rf"^To reach {PFX} from {LOC}, traffic should be split "
     rf"across {NUM} paths\.$", "lb", "pl"),
    (rf"^Traffic from {LOC} to {PFX} is evenly distributed "
     rf"across {NUM} paths\.$", "lb", "lp"),
    (rf"^Traffic from {LOC} to {PFX} should be load-balanced "
     rf"across {NUM} paths\.$", "lb", "lp"),
]
GRAMMAR = [(re.compile(p), k, o) for p, k, o in GRAMMAR]


def parse_requirements(text):
    """Returns dict with reach_pos, reach_neg (sets of (loc,pfx)),
    wp_pos (dict (loc,pfx)->set), wp_neg (set of triples),
    lb_seq (dict (loc,pfx)->list of counts in statement order),
    unparsed (list)."""
    rp, rn, wn = set(), set(), set()
    wp, lb = {}, {}
    unparsed = []
    for raw in text.split("\n"):
        s = raw.strip()
        if not s:
            continue
        hit = None
        for pat, kind, order in GRAMMAR:
            m = pat.match(s)
            if m:
                hit = (kind, order, m.groups())
                break
        if hit is None:
            unparsed.append(s)
            continue
        kind, order, g = hit
        if order == "lp":
            loc, pfx, rest = g[0], g[1], g[2:]
        else:
            pfx, loc, rest = g[0], g[1], g[2:]
        if kind == "rp":
            rp.add((loc, pfx))
        elif kind == "rn":
            rn.add((loc, pfx))
        elif kind == "wp":
            wp.setdefault((loc, pfx), set()).add(rest[0])
        elif kind == "wn":
            wn.add((loc, pfx, rest[0]))
        elif kind == "lb":
            n = NUMMAP.get(rest[0])
            lb.setdefault((loc, pfx), []).append(
                n if n is not None else int(rest[0]))
    return {"reach_pos": rp, "reach_neg": rn, "wp_pos": wp,
            "wp_neg": wn, "lb_seq": lb, "unparsed": unparsed}


def derive(parsed):
    """Independent verdict + witnesses + expected spec."""
    witnesses = []
    for loc, pfx in sorted(parsed["reach_pos"]
                           & parsed["reach_neg"]):
        witnesses.append({"type": "reach", "location": loc,
                          "prefix": pfx})
    for (loc, pfx), ws in sorted(parsed["wp_pos"].items()):
        for w in sorted(ws):
            if (loc, pfx, w) in parsed["wp_neg"]:
                witnesses.append({"type": "waypoint",
                                  "location": loc, "prefix": pfx,
                                  "waypoint": w})
    for (loc, pfx), vals in sorted(parsed["lb_seq"].items()):
        if len(set(vals)) > 1:
            witnesses.append({"type": "loadbalancing",
                              "location": loc, "prefix": pfx,
                              "values": vals})
    spec = {"reachability": {}, "waypoint": {},
            "loadbalancing": {}}
    for loc, pfx in parsed["reach_pos"]:
        spec["reachability"].setdefault(loc, []).append(pfx)
    for k in spec["reachability"]:
        spec["reachability"][k] = sorted(spec["reachability"][k])
    for (loc, pfx), ws in parsed["wp_pos"].items():
        spec["waypoint"][f"({loc},{pfx})"] = sorted(ws)
    for (loc, pfx), vals in parsed["lb_seq"].items():
        spec["loadbalancing"][f"({loc},{pfx})"] = vals[-1]
    return {"conflict": bool(witnesses), "witnesses": witnesses,
            "expected_spec": spec}


# ------------------------------------------------------------------
# Model-output reading (this audit's own extraction)
# ------------------------------------------------------------------
def extract_first_json(text):
    """First balanced {...} object, string-aware. Own code."""
    start = text.find("{")
    if start < 0:
        return None
    depth, in_str, esc = 0, False, False
    for i in range(start, len(text)):
        c = text[i]
        if in_str:
            if esc:
                esc = False
            elif c == "\\":
                esc = True
            elif c == '"':
                in_str = False
        elif c == '"':
            in_str = True
        elif c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if depth == 0:
                try:
                    return json.loads(text[start:i + 1])
                except json.JSONDecodeError:
                    return None
    return None


BARE = {"Conflict.", "No conflict.", "Conflict: true."}


def implied_verdict(text):
    """The verdict the output states or implies, by this audit's
    own reading: envelope flag > embedded "conflict": bool >
    prose verdict phrases. None if no verdict is stated."""
    obj = extract_first_json(text)
    if isinstance(obj, dict) and isinstance(
            obj.get("conflict"), bool):
        return obj["conflict"]
    m = re.search(r'"conflict"\s*:\s*(true|false)', text)
    if m:
        return m.group(1) == "true"
    low = text.lower()
    if re.search(r"\bno conflict\b", low):
        return False
    if re.search(r"\bconflict", low) or re.search(
            r"\bcontradict", low) or "required and forbidden" in low:
        return True
    return None


def envelope_ok(text):
    obj = extract_first_json(text)
    if not isinstance(obj, dict):
        return False
    if not isinstance(obj.get("conflict"), bool):
        return False
    spec = obj.get("spec")
    if not isinstance(spec, dict):
        return False
    return all(isinstance(spec.get(k), dict)
               for k in ("reachability", "waypoint",
                         "loadbalancing"))


def model_spec(text):
    obj = extract_first_json(text)
    if not isinstance(obj, dict):
        return None
    spec = obj.get("spec")
    if isinstance(spec, dict):
        return spec
    if "reachability" in obj:
        return obj
    return None


def norm_spec(spec):
    if not isinstance(spec, dict):
        return None
    out = {"reachability": {}, "waypoint": {},
           "loadbalancing": {}}
    for loc, pfxs in (spec.get("reachability") or {}).items():
        if not isinstance(pfxs, list):
            pfxs = [pfxs]
        out["reachability"][loc] = sorted(
            pfxs, key=lambda x: json.dumps(x, sort_keys=True))
    for k, v in (spec.get("waypoint") or {}).items():
        if not isinstance(v, list):
            v = [v]
        out["waypoint"][k.replace(" ", "")] = sorted(
            v, key=lambda x: json.dumps(x, sort_keys=True))
    for k, v in (spec.get("loadbalancing") or {}).items():
        try:
            out["loadbalancing"][k.replace(" ", "")] = int(v)
        except (TypeError, ValueError):
            out["loadbalancing"][k.replace(" ", "")] = v
    return out


def evidence_grade(derived, text):
    """Does the output supply the evidence in the required form
    (the spec)? For a conflict: every witness's positive entry
    present. For no conflict: spec equals the derived expected
    spec. Returns (ok, detail)."""
    spec = norm_spec(model_spec(text))
    if spec is None:
        return False, "no spec object in output"
    if not derived["conflict"]:
        ok = spec == derived["expected_spec"]
        return ok, ("spec equals derived expected spec" if ok
                    else "spec differs from derived expected spec")
    missing = []
    for w in derived["witnesses"]:
        key = f"({w['location']},{w['prefix']})"
        if w["type"] == "reach":
            if w["prefix"] not in spec["reachability"].get(
                    w["location"], []):
                missing.append(f"reach {w['location']}->{w['prefix']}")
        elif w["type"] == "waypoint":
            if w["waypoint"] not in spec["waypoint"].get(key, []):
                missing.append(f"waypoint {key} via {w['waypoint']}")
        elif w["type"] == "loadbalancing":
            if spec["loadbalancing"].get(key) != w["values"][-1]:
                missing.append(f"loadbalancing {key}")
    if missing:
        return False, "missing witness entries: " + "; ".join(missing)
    return True, "all witness entries present in spec"


def prose_evidence(derived, text):
    """For non-envelope outputs: is a witness named in prose?"""
    low = text.lower()
    for w in derived["witnesses"]:
        if w["location"] in low and w["prefix"] in low:
            return True
    return False


def classify(derived, dataset_label, text):
    """Returns (class, axes dict). Precedence per the audit plan:
    label mismatch > parse ambiguity > verdict > format >
    evidence."""
    axes = {
        "independent_verdict": derived["conflict"],
        "dataset_label": dataset_label,
        "implied_verdict": implied_verdict(text),
        "envelope_ok": envelope_ok(text),
    }
    ev_ok, ev_detail = evidence_grade(derived, text)
    axes["evidence_ok"] = ev_ok
    axes["evidence_detail"] = ev_detail
    axes["prose_evidence"] = (prose_evidence(derived, text)
                              if not axes["envelope_ok"] else None)
    if derived["conflict"] != bool(dataset_label):
        return "label-error-suspected", axes
    if derived.get("unparsed"):
        return "scorer-or-label-ambiguous", axes
    if axes["implied_verdict"] is None or \
            axes["implied_verdict"] != derived["conflict"]:
        return "model-decision-error", axes
    if not axes["envelope_ok"]:
        return "model-right-format-only", axes
    if not ev_ok:
        return "model-right-evidence-missing", axes
    return "clean-pass", axes


# ------------------------------------------------------------------
def main():
    src = [json.loads(l) for l in
           (NCE / "step_1_spec_conflict.jsonl")
           .read_text().splitlines() if l.strip()]
    inputs = {json.loads(l)["id"]: json.loads(l) for l in
              (HERE / "nce_conf_input.jsonl")
              .read_text().splitlines() if l.strip()}
    arms = {}
    for arm, gname, sname in (
            ("candidate", "gens_nce_conf_candidate.jsonl",
             "scores_nce_conf_candidate.json"),
            ("published", "gens_nce_conf_full.jsonl",
             "scores_nce_conf_full.json")):
        gens = {g["id"]: g for g in (json.loads(l) for l in
                (HERE / gname).read_text().splitlines() if l.strip())}
        scores = {r["id"]: r for r in
                  json.load(open(HERE / sname))["rows"]}
        arms[arm] = (gens, scores)

    # Full-set independent verdict derivation (all 1,680).
    derived_by_idx = {}
    n_unparsed_rows = 0
    label_agree = 0
    spec_agree = 0
    for i, row in enumerate(src):
        parsed = parse_requirements(row["human_language"])
        d = derive(parsed)
        d["unparsed"] = parsed["unparsed"]
        derived_by_idx[i] = d
        if parsed["unparsed"]:
            n_unparsed_rows += 1
        if d["conflict"] == bool(row["conflict_exist"]):
            label_agree += 1
        if norm_spec(json.loads(row["expected"])) == \
                d["expected_spec"]:
            spec_agree += 1

    # Full-set diagnostic verdict recovery (both arms) and the
    # official-flag x diagnostic-verdict cross-tab.
    full_diag = {}
    crosstab = {}
    for arm, (gens, scores) in arms.items():
        rec = {"verdict_recovered": 0, "verdict_correct": 0,
               "envelope_ok": 0}
        tab = {"flag_correct__verdict_right": 0,
               "flag_wrong__verdict_right": 0,
               "flag_wrong__verdict_wrong": 0,
               "flag_wrong__no_verdict": 0}
        for i, row in enumerate(src):
            g = gens[f"conf-{i}"]["generated"]
            iv = implied_verdict(g)
            if iv is not None:
                rec["verdict_recovered"] += 1
                if iv == derived_by_idx[i]["conflict"]:
                    rec["verdict_correct"] += 1
            if envelope_ok(g):
                rec["envelope_ok"] += 1
            r = scores[f"conf-{i}"]
            flag_correct = r["pred_conflict"] is not None and \
                bool(r["pred_conflict"]) == bool(r["true_conflict"])
            if iv is None:
                diag = "no_verdict"
            elif iv == derived_by_idx[i]["conflict"]:
                diag = "verdict_right"
            else:
                diag = "verdict_wrong"
            key = ("flag_correct__verdict_right" if flag_correct
                   else f"flag_wrong__{diag}")
            tab[key] = tab.get(key, 0) + 1
        full_diag[arm] = rec
        crosstab[arm] = tab

    # Stratified sample on the candidate arm.
    cgens, cscores = arms["candidate"]
    strata = {"bare-verdict": [], "other-format-error": [],
              "fn-answered-false": [], "tp-control": [],
              "tn-control": []}
    for cid, r in cscores.items():
        g = cgens[cid]["generated"].strip()
        if r["format_error"] and g in BARE:
            strata["bare-verdict"].append(cid)
        elif r["format_error"]:
            strata["other-format-error"].append(cid)
        elif r["pred_conflict"] is False and r["true_conflict"]:
            strata["fn-answered-false"].append(cid)
        elif r["pred_conflict"] and r["true_conflict"]:
            strata["tp-control"].append(cid)
        elif r["pred_conflict"] is False and not r["true_conflict"]:
            strata["tn-control"].append(cid)
    sizes = {"bare-verdict": 36, "other-format-error": 32,
             "fn-answered-false": 30, "tp-control": 30,
             "tn-control": 30}
    rng = random.Random(SEED)
    sample = {}
    for name, ids in strata.items():
        ids = sorted(ids)
        sample[name] = sorted(rng.sample(ids, min(sizes[name],
                                                  len(ids))))

    out_rows = []
    diag_counts = {}
    for arm, (gens, scores) in arms.items():
        counts = {}
        for sname, ids in sample.items():
            for cid in ids:
                idx = int(cid.split("-")[-1])
                d = derived_by_idx[idx]
                text = gens[cid]["generated"]
                cls, axes = classify(d, src[idx]["conflict_exist"],
                                     text)
                counts[cls] = counts.get(cls, 0) + 1
                if arm == "candidate":
                    out_rows.append({
                        "id": cid, "stratum": sname,
                        "official": {
                            "accuracy": scores[cid]["accuracy"],
                            "format_error":
                                scores[cid]["format_error"],
                            "pred_conflict":
                                scores[cid]["pred_conflict"],
                            "true_conflict":
                                scores[cid]["true_conflict"],
                            "exact_match":
                                scores[cid]["exact_match"]},
                        "diagnostic_class": cls, "axes": axes,
                        "witnesses": d["witnesses"],
                        "requirements":
                            src[idx]["human_language"],
                        "generation": text,
                    })
        diag_counts[arm] = counts

    official = {}
    for arm, (gens, scores) in arms.items():
        agg = json.load(open(HERE / f"scores_nce_conf_"
                             f"{'candidate' if arm == 'candidate' else 'full'}.json"))["aggregate"]
        official[arm] = agg

    summary = {
        "seed": SEED,
        "independent_checker_full_set": {
            "n": len(src),
            "rows_with_unparsed_statements": n_unparsed_rows,
            "verdict_agreement_with_dataset_labels": label_agree,
            "expected_spec_agreement": spec_agree,
        },
        "strata_populations": {k: len(v) for k, v in strata.items()},
        "strata_sampled": {k: len(v) for k, v in sample.items()},
        "sample_ids": sample,
        "diagnostic_class_counts_on_sample": diag_counts,
        "full_set_diagnostic_verdict_recovery": full_diag,
        "official_x_diagnostic_crosstab": crosstab,
        "official_aggregates_frozen": official,
    }
    (HERE / "audit_diag_nce_sample.jsonl").write_text(
        "\n".join(json.dumps(r) for r in out_rows) + "\n")
    (HERE / "audit_diag_summary.json").write_text(
        json.dumps(summary, indent=1) + "\n")
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    raise SystemExit(main())
