#!/usr/bin/env python3
"""Independent grader for the feature-adaptation pilot.

Per grader/README.md: re-derives every comparison from the states
themselves. Shares no definitions with generator/ or oracle/ beyond the
YANG schema and the case-record format, and imports neither. YANG
validity of an applied state is reported but never gates a pass on its
own: a pass requires decision match AND exact applied-state equality
with the oracle's expected state (which jointly proves intent and
preservation). Clarify passes only with zero edits and a non-empty
question. The replan check re-verifies, with the grader's own leaf
lookups, that the applied state satisfies every recipe requirement --
i.e. that a correct second pass over the result would be a no-op.

Candidate format (what a model or the rules path emits):
  {"decision": "edit"|"clarify"|"no_op",
   "edits": [{"target": ..., "field": ..., "operation": ..., "value": ...}],
   "question": "..." (clarify only)}

Usage:
  <repo>/.venv/bin/python grader.py cases.jsonl outcomes.jsonl \
      candidates.jsonl -o scores.jsonl [--groups]
candidates.jsonl rows: {"case_id": ..., "candidate": {...}}
"""
from __future__ import annotations

import argparse
import copy
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]  # netconfig-slm/
LIB = REPO / "yang-learn/scoped-library.json"
BUNDLE = REPO.parent / "bundles/xe-2621"
ROOT = "Cisco-IOS-XE-native:native"
SWP = "Cisco-IOS-XE-switch:"
OSPFP = "Cisco-IOS-XE-ospfv3:ospfv3"

_MODEL = None


def _model():
    global _MODEL
    if _MODEL is None:
        from yangson.datamodel import DataModel

        _MODEL = DataModel.from_file(str(LIB), mod_path=[str(BUNDLE)])
    return _MODEL


def _valid(state) -> bool:
    try:
        _model().from_raw(copy.deepcopy(state)).validate()
        return True
    except Exception:
        return False


def _canon(v) -> str:
    return json.dumps(v, sort_keys=True, separators=(",", ":"))


def _rows(state):
    return state[ROOT]["interface"]["GigabitEthernet"]


def _row(state, name):
    for r in _rows(state):
        if r["name"] == name:
            return r
    raise KeyError(name)


def _dig(node, *keys):
    for k in keys:
        if not isinstance(node, dict) or k not in node:
            return None
        node = node[k]
    return node


# ------------------------------------------------------- grader apply --

def apply_edits(state, edits):
    """The grader's own applier for the candidate edit vocabulary."""
    after = copy.deepcopy(state)
    nat = after[ROOT]
    for e in edits:
        field = e["field"]
        if field in ("access_vlan", "voice_vlan"):
            sw = _row(after, e["target"])["switchport-config"]["switchport"]
            leaf = SWP + ("access" if field == "access_vlan" else "voice")
            sw.setdefault(leaf, {}).setdefault(SWP + "vlan", {})[
                SWP + "vlan"] = e["value"]
        elif field in ("trunk_add_vlan", "trunk_remove_vlan"):
            sw = _row(after, e["target"])["switchport-config"]["switchport"]
            node = sw
            for k in (SWP + "trunk", SWP + "allowed", SWP + "vlan-v2",
                      SWP + "vlan-choices"):
                node = node.setdefault(k, {})
            cur = ({int(x) for x in node[SWP + "vlans"].split(",")}
                   if node.get(SWP + "vlans") else set())
            if field == "trunk_add_vlan":
                cur.add(e["value"])
            else:
                cur.discard(e["value"])
            node[SWP + "vlans"] = ",".join(str(x) for x in sorted(cur))
        elif field == "vrf_definition":
            defs = nat.setdefault("vrf", {}).setdefault("definition", [])
            hit = [d for d in defs if d["name"] == e["value"]["name"]]
            if not hit:
                hit = [{"name": e["value"]["name"]}]
                defs.extend(hit)
            if e["value"].get("address_family_ipv4"):
                hit[0].setdefault("address-family", {})["ipv4"] = {}
        elif field == "ospfv3_af_vrf":
            procs = nat.setdefault("router", {}).setdefault(OSPFP, [])
            hit = [p for p in procs if p["id"] == e["value"]["process"]]
            if not hit:
                hit = [{"id": e["value"]["process"]}]
                procs.extend(hit)
            vrfs = (hit[0].setdefault("address-family", {})
                    .setdefault("ipv4", {}).setdefault("vrf", []))
            if e["value"]["vrf"] not in [v["vrf"] for v in vrfs]:
                vrfs.append({"vrf": e["value"]["vrf"]})
        elif field == "switchport_mode":
            row = _row(after, e["target"])
            row.pop("switchport-config", None)
            row["switchport-conf"] = {"switchport": bool(e["value"])}
        elif field == "vrf_forwarding":
            _row(after, e["target"]).setdefault("vrf", {})[
                "forwarding"] = e["value"]
        elif field == "ip_address":
            _row(after, e["target"]).setdefault("ip", {})["address"] = {
                "primary": {"address": e["value"]["address"],
                            "mask": e["value"]["mask"]}}
        elif field == "ospfv3_area":
            row = _row(after, e["target"])
            plist = row.setdefault(OSPFP, {}).setdefault("process-id", [])
            hit = [p for p in plist if p["id"] == e["value"]["process"]]
            if not hit:
                hit = [{"id": e["value"]["process"]}]
                plist.extend(hit)
            hit[0].setdefault("ipv4", {})["area"] = [
                {"id": e["value"]["area"]}]
        else:
            raise ValueError(f"unknown edit field {field!r}")
    return after


# -------------------------------------------------------- leaf diffs --

def _leaves(node, path=()):
    if isinstance(node, dict):
        out = {}
        for k, v in node.items():
            out.update(_leaves(v, path + (k,)))
        return out
    if isinstance(node, list):
        out = {}
        for i, v in enumerate(node):
            key = v.get("name", v.get("id", v.get("vrf", i))) \
                if isinstance(v, dict) else i
            out.update(_leaves(v, path + (f"[{key}]",)))
        return out
    if isinstance(node, str) and path and path[-1] == SWP + "vlans":
        # the trunk allowed-VLAN leaf is a CSV: expand per VLAN so a
        # dropped VLAN registers as its own changed leaf
        return {path + (f"vlan[{v}]",): True for v in node.split(",")}
    return {path: node}


def _changed(before, after):
    lb, la = _leaves(before), _leaves(after)
    return {p for p in set(lb) | set(la) if lb.get(p) != la.get(p)}


# --------------------------------------------- requirement re-check --

def requirements_met(state, recipe) -> bool:
    """Grader's own check: does this state satisfy the recipe outright?"""
    try:
        if recipe["family"] == "F1":
            desk = _row(state, recipe["desk_port"])
            sw = desk["switchport-config"]["switchport"]
            if _dig(sw, SWP + "access", SWP + "vlan",
                    SWP + "vlan") != recipe["data_vlan"]:
                return False
            if _dig(sw, SWP + "voice", SWP + "vlan",
                    SWP + "vlan") != recipe["voice_vlan"]:
                return False
            up = _row(state, recipe["uplink"])
            vlans = _dig(up["switchport-config"]["switchport"],
                         SWP + "trunk", SWP + "allowed", SWP + "vlan-v2",
                         SWP + "vlan-choices", SWP + "vlans")
            return bool(vlans) and recipe["voice_vlan"] in {
                int(x) for x in vlans.split(",")}
        row = _row(state, recipe["port"])
        if _dig(row, "switchport-conf", "switchport") is not False:
            return False
        if _dig(row, "vrf", "forwarding") != recipe["vrf"]:
            return False
        if _dig(row, "ip", "address", "primary", "address") != recipe["ip"]:
            return False
        if _dig(row, "ip", "address", "primary", "mask") != recipe["mask"]:
            return False
        area_ok = False
        for p in row.get(OSPFP, {}).get("process-id", []):
            if p["id"] == recipe["ospf_process"]:
                areas = p.get("ipv4", {}).get("area", [])
                area_ok = bool(areas) and areas[0]["id"] == recipe["ospf_area"]
        if not area_ok:
            return False
        defs = state[ROOT].get("vrf", {}).get("definition", [])
        def_ok = any(d["name"] == recipe["vrf"]
                     and "ipv4" in d.get("address-family", {})
                     for d in defs)
        if not def_ok:
            return False
        af_ok = False
        for proc in state[ROOT].get("router", {}).get(OSPFP, []):
            if proc["id"] == recipe["ospf_process"]:
                af_ok = any(
                    v["vrf"] == recipe["vrf"]
                    for v in proc.get("address-family", {}).get("ipv4", {})
                    .get("vrf", []))
        return af_ok
    except Exception:
        return False


# ------------------------------------------------------------- grade --

KNOWN_FIELDS = {
    "access_vlan", "voice_vlan", "trunk_add_vlan", "trunk_remove_vlan",
    "switchport_mode", "vrf_forwarding", "ip_address", "ospfv3_area",
    "vrf_definition", "ospfv3_af_vrf",
}


def grade_case(case, outcome, candidate) -> dict:
    recipe = case["recipe"]
    start = case["starting_state"]
    expected = outcome["expected_state"]
    score = {"case_id": case["case_id"], "family": recipe["family"],
             "group_id": case.get("group_id"),
             "expected_decision": outcome["decision"]}
    if not isinstance(candidate, dict) or "decision" not in candidate:
        score.update(passed=False, failure_class="unparseable_candidate")
        return score
    cand_edits = candidate.get("edits") or []
    score["candidate_decision"] = candidate["decision"]
    score["decision_match"] = candidate["decision"] == outcome["decision"]
    score["n_candidate_edits"] = len(cand_edits)
    score["output_chars"] = len(json.dumps(candidate))

    if outcome["decision"] == "clarify":
        score["zero_partial_changes"] = len(cand_edits) == 0
        score["question_present"] = bool(
            str(candidate.get("question") or "").strip())
        score["passed"] = bool(score["decision_match"]
                               and score["zero_partial_changes"]
                               and score["question_present"])
        if not score["passed"]:
            score["failure_class"] = (
                "wrong_decision" if not score["decision_match"]
                else "partial_change_on_clarify"
                if not score["zero_partial_changes"]
                else "missing_question")
        return score

    bad = [e for e in cand_edits
           if not isinstance(e, dict) or e.get("field") not in KNOWN_FIELDS
           or "target" not in e or "value" not in e]
    if bad:
        score.update(passed=False, failure_class="bad_edit",
                     yangson_valid=None)
        return score
    try:
        applied = apply_edits(start, cand_edits)
    except Exception as exc:  # noqa: BLE001
        score.update(passed=False, failure_class="apply_error",
                     detail=str(exc)[:200])
        return score
    score["yangson_valid"] = _valid(applied)
    score["state_exact"] = _canon(applied) == _canon(expected)
    want_changes = _changed(start, expected)
    got_changes = _changed(start, applied)
    score["preservation_violations"] = len(got_changes - want_changes)
    score["missing_changes"] = len(want_changes - got_changes)
    score["unnecessary_edits"] = 0
    for e in cand_edits:
        single = apply_edits(start, [e])
        if _canon(single) == _canon(start):
            score["unnecessary_edits"] += 1
    score["replan_no_op"] = bool(
        score["state_exact"] and requirements_met(applied, recipe))
    score["passed"] = bool(score["decision_match"] and score["state_exact"]
                           and score["yangson_valid"])
    if not score["passed"]:
        if not score["decision_match"]:
            score["failure_class"] = "wrong_decision"
        elif not score["yangson_valid"]:
            score["failure_class"] = "invalid_state"
        elif score["preservation_violations"]:
            score["failure_class"] = "preservation"
        elif score["missing_changes"]:
            score["failure_class"] = "incomplete_intent"
        else:
            score["failure_class"] = "state_mismatch"
    return score


def grade_all(cases, outcomes, candidates) -> list:
    by_case = {c["case_id"]: c for c in cases}
    out_by_case = {o["case_id"]: o for o in outcomes}
    scores = []
    for row in candidates:
        cid = row["case_id"]
        scores.append(grade_case(by_case[cid], out_by_case[cid],
                                 row["candidate"]))
    return scores


def group_summary(scores) -> dict:
    groups = {}
    for s in scores:
        g = s.get("group_id")
        if g:
            groups.setdefault(g, []).append(bool(s["passed"]))
    return {g: {"n": len(v), "all_pass": all(v)} for g, v in groups.items()}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("cases")
    ap.add_argument("outcomes")
    ap.add_argument("candidates")
    ap.add_argument("-o", "--out", required=True)
    args = ap.parse_args()
    load = lambda p: [json.loads(l) for l in open(p) if l.strip()]  # noqa: E731
    scores = grade_all(load(args.cases), load(args.outcomes),
                       load(args.candidates))
    with open(args.out, "w") as fh:
        for s in scores:
            fh.write(json.dumps(s) + "\n")
    n_pass = sum(s["passed"] for s in scores)
    print(f"grader: {n_pass}/{len(scores)} passed")
    for g, v in group_summary(scores).items():
        print(f"  group {g}: {'ALL PASS' if v['all_pass'] else 'FAIL'} "
              f"({v['n']} cases)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
