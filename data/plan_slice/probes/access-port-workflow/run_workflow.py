#!/usr/bin/env python3
"""Access-port workflow test: pipeline runner (stages a–c).

Stage (a) MODEL EDIT — selection: reads model_generations.jsonl
(produced by sample_model.py) and applies the pre-registered rule
from target.json: the FIRST attempt that parses as a JSON object
with an "edits" list becomes the model Δ (delta_model.json). The
model's text is never edited; the parsed object is dumped verbatim.

Apply — S' = apply(S, Δ) uses the package-local transparent-path
applier below, implementing the documented yang-learn edit
semantics (target list+key selection, as in yang-learn/
gen_records.py and the verify_*_common.py appliers):

  * add_entry appends edit["new"] to the target list;
    remove_entry drops entries matching target.key;
  * set/unset navigate the path, creating missing containers;
  * swap_case replaces the mode case leaf with {<new>: {}};
  * created child keys take the module prefix of the key by which
    the parent container was reached, else the shared prefix of
    the parent's existing prefixed children (in this schema
    family: Cisco-IOS-XE-switch: under switchport). "old" values
    are carried in the Δ but, as in the project's verifiers, are
    not re-checked by the applier — the diff comparison below is
    the check.

Stage (b) SCHEMA — S, S'(model), S'(reference) and the project
control instance are validated with the project's own
yang-learn/validate_instances.py (yangson 1.7.9, scoped library
UNMODIFIED) into yangson_verdict.jsonl. The actual leaf diff is
computed with the access-port-preservation probe's flattening
convention and compared section-by-section (added / removed /
modified) against the PRE-REGISTERED expected_diff.json into
comparison_<arm>.json. Preservation PASS iff all three sections
match exactly.

Stage (c) CLI RENDER — the lab renderer (src/plan/render.py) works
on the plan-slice state model, which has no voice-VLAN field; the
native states are therefore translated mechanically into that
model (voice VLANs are the one documented loss), rendered with
render_config (S and S') and render_delta (the equivalent
plan-contract Δ), and checked mechanically in cli_check.json —
including an explicit check that the voice line is absent from
everything the lab renderer emits.

Stage (d) READBACK is not performed by this script (no lab device
is reachable); WORKFLOW_RESULT.md records it as UNAVAILABLE.

Usage (from the repo root):
  .venv/bin/python \
    data/plan_slice/probes/access-port-workflow/run_workflow.py
Exit code 0 iff the reference arm passes preservation (the engine
cross-check); the model arm's outcome is reported, not gated on.
"""
from __future__ import annotations

import json
import subprocess
import sys
from copy import deepcopy
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
sys.path.insert(0, str(REPO))

LIST_KEYS = ("name", "vlan-id")


# ---------------------------------------------------------------- Δ selection
def select_model_delta() -> tuple[dict | None, dict]:
    rows = [json.loads(l) for l in
            (HERE / "model_generations.jsonl").read_text().splitlines()
            if l.strip()]
    for row in sorted(rows, key=lambda r: r["attempt"]):
        if row["parse_check"]["ok"]:
            delta = json.loads(row["generated"])
            (HERE / "delta_model.json").write_text(
                json.dumps(delta, indent=1, sort_keys=True) + "\n")
            return delta, {"selected_attempt": row["attempt"],
                           "attempts": len(rows)}
    return None, {"selected_attempt": None, "attempts": len(rows)}


# ---------------------------------------------------------------- applier
def _resolve_child(node: dict, seg: str, parent_key: str | None) -> str:
    if seg in node:
        return seg
    for k in node:
        if k.endswith(":" + seg):
            return k
    prefix = ""
    if parent_key and ":" in parent_key:
        prefix = parent_key.split(":")[0] + ":"
    else:
        prefs = {k.split(":")[0] + ":" for k in node if ":" in k}
        if len(prefs) == 1:
            prefix = prefs.pop()
    return prefix + seg


def _select_entry(lst: list, key: dict) -> dict:
    for entry in lst:
        if all(entry.get(k) == v for k, v in key.items()):
            return entry
    raise KeyError(f"no list entry matching {key}")


def apply_edits(state: dict, edits: list[dict]) -> dict:
    state = deepcopy(state)
    root = state["Cisco-IOS-XE-native:native"]
    for e in edits:
        segs = [s for s in e["path"].split("/") if s][1:]  # drop "native"
        op = e["op"]
        tgt = e.get("target", {})
        if op in ("add_entry", "remove_entry"):
            node, parent_key = root, None
            for seg in segs[:-1]:
                k = _resolve_child(node, seg, parent_key)
                node, parent_key = node[k], k
            lk = _resolve_child(node, segs[-1], parent_key)
            lst = node.setdefault(lk, [])
            if op == "add_entry":
                lst.append(deepcopy(e["new"]))
            else:
                key = tgt["key"]
                lst[:] = [x for x in lst if not all(
                    x.get(k) == v for k, v in key.items())]
            continue
        node, parent_key = root, None
        for seg in segs[:-1]:
            if isinstance(node, list):
                node = _select_entry(node, tgt["key"])
            k = _resolve_child(node, seg, parent_key)
            if k not in node:
                node[k] = {}
            node, parent_key = node[k], k
        if isinstance(node, list):
            node = _select_entry(node, tgt["key"])
        leaf_key = _resolve_child(node, segs[-1], parent_key)
        if op == "set":
            node[leaf_key] = deepcopy(e["new"])
        elif op == "unset":
            node.pop(leaf_key, None)
        elif op == "swap_case":
            prefix = (leaf_key.split(":")[0] + ":"
                      if ":" in leaf_key else "")
            node.clear()
            node[prefix + e["new"]] = {}
        else:
            raise ValueError(f"unsupported op {op!r}")
    return state


# ---------------------------------------------------------------- diff (probe convention)
def flatten(node, prefix: str, out: dict) -> None:
    if isinstance(node, dict):
        if not node:
            out[prefix] = {}
            return
        for key in sorted(node):
            flatten(node[key], f"{prefix}/{key}" if prefix else key, out)
    elif isinstance(node, list):
        for i, elem in enumerate(node):
            tag = None
            if isinstance(elem, dict):
                for k in LIST_KEYS:
                    if k in elem and not isinstance(elem[k], (dict, list)):
                        tag = str(elem[k])
                        break
            flatten(elem, f"{prefix}[{tag if tag is not None else i}]",
                    out)
    else:
        out[prefix] = node


def leaf_map(state: dict) -> dict:
    out: dict = {}
    flatten(state, "", out)
    return out


def compute_diff(before: dict, after: dict) -> dict:
    b, a = leaf_map(before), leaf_map(after)
    return {
        "added": [{"path": p, "value": a[p]}
                  for p in sorted(a) if p not in b],
        "removed": [{"path": p, "value": b[p]}
                    for p in sorted(b) if p not in a],
        "modified": [{"path": p, "from": b[p], "to": a[p]}
                     for p in sorted(a) if p in b and a[p] != b[p]],
    }


def compare(actual: dict, expected: dict) -> dict:
    mismatches = []
    for section in ("added", "removed"):
        exp = {(e["path"], json.dumps(e.get("value"), sort_keys=True))
               for e in expected[section]}
        act = {(e["path"], json.dumps(e.get("value"), sort_keys=True))
               for e in actual[section]}
        for p, v in sorted(exp - act):
            mismatches.append({"section": section,
                               "kind": "expected_missing",
                               "path": p, "value": json.loads(v)})
        for p, v in sorted(act - exp):
            mismatches.append({"section": section,
                               "kind": "unexpected_present",
                               "path": p, "value": json.loads(v)})
    exp_m = {(e["path"], e["from"], e["to"]) for e in expected["modified"]}
    act_m = {(e["path"], e["from"], e["to"]) for e in actual["modified"]}
    for p, f, t in sorted(exp_m - act_m):
        mismatches.append({"section": "modified",
                           "kind": "expected_missing",
                           "path": p, "from": f, "to": t})
    for p, f, t in sorted(act_m - exp_m):
        mismatches.append({"section": "modified",
                           "kind": "unexpected_present",
                           "path": p, "from": f, "to": t})
    return {"preservation": "PASS" if not mismatches else "FAIL",
            "actual_counts": {k: len(v) for k, v in actual.items()},
            "expected_counts": {k: len(expected[k])
                                for k in ("added", "removed", "modified")},
            "mismatches": mismatches}


# ---------------------------------------------------------------- yangson
def run_yangson(files: list[Path]) -> list[dict]:
    cmd = [sys.executable,
           str(REPO / "yang-learn" / "validate_instances.py"),
           "--bundle", str(REPO.parent / "bundles" / "xe-2621"),
           "--library", str(REPO / "yang-learn" / "scoped-library.json")]
    cmd += [str(f) for f in files]
    proc = subprocess.run(cmd, capture_output=True, text=True,
                          timeout=1200)
    verdicts = []
    for line in proc.stdout.splitlines():
        line = line.strip()
        if line.startswith("{"):
            v = json.loads(line)
            verdicts.append({"file": Path(v["file"]).name,
                             "verdict": v["verdict"],
                             "detail": v.get("detail")})
    if len(verdicts) != len(files):
        raise RuntimeError(
            f"validator returned {len(verdicts)}/{len(files)} verdicts\n"
            f"{proc.stdout[-500:]}\n{proc.stderr[-500:]}")
    return verdicts


# ---------------------------------------------------------------- CLI stage
def translate_to_plan_state(native: dict) -> dict:
    root = native["Cisco-IOS-XE-native:native"]
    vlans = {e["vlan-id"]: {"name": None}
             for e in root["vlan"]["Cisco-IOS-XE-vlan:configuration-entry"]}
    ifaces = {}
    for e in root["interface"]["GigabitEthernet"]:
        sw = e["switchport-config"]["switchport"]
        mode = "access" if "Cisco-IOS-XE-switch:access" in \
            sw["Cisco-IOS-XE-switch:mode"] else "trunk"
        iface = {"mode": mode, "access_vlan": 1,
                 "trunk_allowed": "all", "native_vlan": 1,
                 "admin": "up", "description": "", "aliases": []}
        if mode == "access":
            iface["access_vlan"] = \
                sw["Cisco-IOS-XE-switch:access"][
                    "Cisco-IOS-XE-switch:vlan"]["Cisco-IOS-XE-switch:vlan"]
        else:
            trunk = sw["Cisco-IOS-XE-switch:trunk"]
            vlans_leaf = trunk["Cisco-IOS-XE-switch:allowed"][
                "Cisco-IOS-XE-switch:vlan"]["Cisco-IOS-XE-switch:vlans"]
            iface["trunk_allowed"] = sorted(
                int(v) for v in str(vlans_leaf).split(","))
            iface["native_vlan"] = trunk["Cisco-IOS-XE-switch:native"][
                "Cisco-IOS-XE-switch:vlan"]["Cisco-IOS-XE-switch:vlan-id"]
        ifaces[f"GigabitEthernet{e['name']}"] = iface
    return {"device": "sw-acc-1", "hostname": "sw-acc-1",
            "vlans": vlans, "interfaces": ifaces}


def cli_stage(before_native: dict, after_native: dict) -> dict:
    from src.plan.render import render_config, render_delta

    plan_before = translate_to_plan_state(before_native)
    plan_after = translate_to_plan_state(after_native)
    (HERE / "plan_state_S.json").write_text(
        json.dumps(plan_before, indent=1, sort_keys=True) + "\n")
    (HERE / "plan_state_Sprime.json").write_text(
        json.dumps(plan_after, indent=1, sort_keys=True) + "\n")

    plan_delta = {"device": "sw-acc-1", "steps": [
        {"device": "sw-acc-1", "operation": "create_vlan",
         "vlan_id": 10},
        {"device": "sw-acc-1", "operation": "create_vlan",
         "vlan_id": 30},
        {"device": "sw-acc-1", "operation": "set_access_vlan",
         "interface": "GigabitEthernet1/0/1", "vlan_id": 10},
    ]}
    delta_lines = render_delta(plan_delta, plan_before)
    (HERE / "rendered_delta_cli.txt").write_text(
        "\n".join(delta_lines) + "\n")
    cfg_before = render_config(plan_before)
    cfg_after = render_config(plan_after)
    (HERE / "rendered_config_before_cli.txt").write_text(cfg_before)
    (HERE / "rendered_config_cli.txt").write_text(cfg_after)

    from collections import Counter
    added = Counter(cfg_after.splitlines()) - Counter(
        cfg_before.splitlines())
    removed = Counter(cfg_before.splitlines()) - Counter(
        cfg_after.splitlines())
    expected_delta = ["vlan 10", "vlan 30",
                      "interface GigabitEthernet1/0/1",
                      " switchport access vlan 10"]
    checks = {
        "delta_lines_exact": sorted(delta_lines) == sorted(
            expected_delta),
        "delta_lines": delta_lines,
        "config_render_line_diff": {
            "added": sorted(added.elements()),
            "removed": sorted(removed.elements())},
        "config_diff_is_exactly_the_representable_change": (
            sorted(added.elements()) == sorted(
                ["vlan 10", "!", "vlan 30", "!",
                 " switchport access vlan 10"])
            and sorted(removed.elements()) == [
                " switchport access vlan 20"]),
        "voice_line_in_any_lab_render": any(
            "voice" in l for l in
            delta_lines + cfg_after.splitlines()),
        "voice_line_expected_by_request":
            " switchport voice vlan 30",
        "gap": "The lab renderer's state model (src/plan/state.py) "
               "has no voice-VLAN field and render.py emits no "
               "voice line, so 'switchport voice vlan 30' cannot "
               "appear in any lab-rendered CLI. The representable "
               "subset (VLAN creation + access VLAN) is rendered "
               "and checked mechanically above.",
    }
    (HERE / "cli_check.json").write_text(
        json.dumps(checks, indent=1, sort_keys=True) + "\n")
    return checks


# ---------------------------------------------------------------- main
def main() -> int:
    S = json.loads((HERE / "state_S.json").read_text())
    expected = json.loads((HERE / "expected_diff.json").read_text())
    reference = json.loads((HERE / "delta_reference.json").read_text())
    summary: dict = {}

    model_delta, sel = select_model_delta()
    summary["model_edit"] = sel
    arms: dict[str, dict] = {"reference": reference}
    if model_delta is not None:
        arms["model"] = model_delta
        summary["model_edit"]["n_edits"] = len(model_delta["edits"])

    sprimes: dict[str, dict] = {}
    for arm, delta in arms.items():
        sprime = apply_edits(S, delta["edits"])
        sprimes[arm] = sprime
        out = HERE / f"state_Sprime_{arm}.json"
        out.write_text(json.dumps(sprime, indent=1, sort_keys=True)
                       + "\n")
        actual = compute_diff(S, sprime)
        (HERE / f"actual_diff_{arm}.json").write_text(
            json.dumps(actual, indent=1, sort_keys=True) + "\n")
        comp = compare(actual, expected)
        comp["arm"] = arm
        comp["workflow"] = "access-port-workflow"
        (HERE / f"comparison_{arm}.json").write_text(
            json.dumps(comp, indent=1, sort_keys=True) + "\n")
        summary[f"preservation_{arm}"] = comp["preservation"]

    files = [HERE / "state_S.json"] + \
        [HERE / f"state_Sprime_{a}.json" for a in arms] + \
        [REPO / "yang-learn" / "instances" / "YL-IV-01-inst.json"]
    verdicts = run_yangson(files)
    with (HERE / "yangson_verdict.jsonl").open("w") as fh:
        for v in verdicts:
            fh.write(json.dumps(v) + "\n")
    summary["yangson"] = {v["file"]: v["verdict"] for v in verdicts}

    # CLI stage on the model arm if it produced a state, else the
    # reference arm (the states are expected to be identical).
    cli_arm = "model" if "model" in sprimes else "reference"
    summary["cli_arm"] = cli_arm
    checks = cli_stage(S, sprimes[cli_arm])
    summary["cli"] = {
        "delta_lines_exact": checks["delta_lines_exact"],
        "config_diff_exact": checks[
            "config_diff_is_exactly_the_representable_change"],
        "voice_line_rendered": checks["voice_line_in_any_lab_render"],
    }
    print(json.dumps(summary, indent=1, sort_keys=True))
    ref = summary.get("preservation_reference")
    return 0 if ref == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
