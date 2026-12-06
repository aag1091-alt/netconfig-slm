#!/usr/bin/env python3
"""Access-port workflow RERUN with the prepared voice-VLAN patch.

Reruns the pre-registered workflow from
data/plan_slice/probes/access-port-workflow/ — same starting state S,
same request, same pre-registered expected_diff.json (read from the
original package, never edited) — with the src/plan voice-VLAN patch
applied in the working tree. The patch itself is NOT merged; it is
captured in voice_vlan_renderer_fix.patch in this folder for
Avinash's Phase 2 review.

Stages:
  (a) MODEL EDIT — no new sampling. The recorded generations in the
      original package are re-selected with the original runner's
      own selection rule, and the resulting Δ must equal the
      recorded delta_model.json.
  (b) SCHEMA — the original runner's applier / diff / compare /
      yangson code paths, imported unchanged from the original
      package, re-run on rerun-local copies of the states. The
      regenerated S' files are also compared byte-for-byte with
      the original run's.
  (c) CLI RENDER — the native states are translated into the plan
      model WITH the voice VLAN carried (the one change from the
      original translation, which documented the loss), and
      rendered with the PATCHED src/plan renderers. The equivalent
      plan Δ gains the set_voice_vlan step the original could not
      express. Mechanical checks in cli_check.json.
  (d) READBACK — not performed (no lab device reachable);
      RERUN_RESULT.md records it as UNAVAILABLE.

Usage (from the repo root, patch applied):
  .venv/bin/python \
    data/plan_slice/probes/access-port-workflow-rerun/run_rerun.py
Exit code 0 iff both arms pass preservation and every CLI check
passes.
"""
from __future__ import annotations

import importlib.util
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ORIG = HERE.parent / "access-port-workflow"
REPO = HERE.parents[3]
sys.path.insert(0, str(REPO))


def _load_original_runner():
    spec = importlib.util.spec_from_file_location(
        "orig_run_workflow", ORIG / "run_workflow.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _dump(obj, path: Path) -> None:
    path.write_text(json.dumps(obj, indent=1, sort_keys=True) + "\n")


# ------------------------------------------------------- CLI translation
def translate_to_plan_state(native: dict) -> dict:
    """The original workflow's translation, plus the voice VLAN.

    Identical to access-port-workflow/run_workflow.py's
    translate_to_plan_state except that each interface also carries
    `voice_vlan` (int, or None when the native state has no voice
    leaf) — the field the prepared patch adds to the plan model.
    """
    root = native["Cisco-IOS-XE-native:native"]
    vlans = {e["vlan-id"]: {"name": None}
             for e in root["vlan"]["Cisco-IOS-XE-vlan:configuration-entry"]}
    ifaces = {}
    for e in root["interface"]["GigabitEthernet"]:
        sw = e["switchport-config"]["switchport"]
        mode = "access" if "Cisco-IOS-XE-switch:access" in \
            sw["Cisco-IOS-XE-switch:mode"] else "trunk"
        iface = {"mode": mode, "access_vlan": 1, "voice_vlan": None,
                 "trunk_allowed": "all", "native_vlan": 1,
                 "admin": "up", "description": "", "aliases": []}
        voice = sw.get("Cisco-IOS-XE-switch:voice")
        if voice:
            iface["voice_vlan"] = voice["Cisco-IOS-XE-switch:vlan"][
                "Cisco-IOS-XE-switch:vlan"]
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


def _iface_block(config_text: str, name: str) -> list[str]:
    lines = config_text.splitlines()
    start = lines.index(f"interface {name}")
    out = []
    for line in lines[start:]:
        out.append(line)
        if line == "!":
            break
    return out


def cli_stage(before_native: dict, after_native: dict) -> dict:
    from src.plan.render import render_config, render_delta

    plan_before = translate_to_plan_state(before_native)
    plan_after = translate_to_plan_state(after_native)
    _dump(plan_before, HERE / "plan_state_S.json")
    _dump(plan_after, HERE / "plan_state_Sprime.json")

    # The equivalent plan-contract Δ: the original three steps plus
    # the set_voice_vlan step the unpatched contract could not
    # express.
    plan_delta = {"device": "sw-acc-1", "steps": [
        {"device": "sw-acc-1", "operation": "create_vlan",
         "vlan_id": 10},
        {"device": "sw-acc-1", "operation": "create_vlan",
         "vlan_id": 30},
        {"device": "sw-acc-1", "operation": "set_access_vlan",
         "interface": "GigabitEthernet1/0/1", "vlan_id": 10},
        {"device": "sw-acc-1", "operation": "set_voice_vlan",
         "interface": "GigabitEthernet1/0/1", "vlan_id": 30},
    ]}
    delta_lines = render_delta(plan_delta, plan_before)
    (HERE / "rendered_delta_cli.txt").write_text(
        "\n".join(delta_lines) + "\n")
    cfg_before = render_config(plan_before)
    cfg_after = render_config(plan_after)
    (HERE / "rendered_config_before_cli.txt").write_text(cfg_before)
    (HERE / "rendered_config_cli.txt").write_text(cfg_after)

    added = Counter(cfg_after.splitlines()) - Counter(
        cfg_before.splitlines())
    removed = Counter(cfg_before.splitlines()) - Counter(
        cfg_after.splitlines())
    expected_delta = ["vlan 10", "vlan 30",
                      "interface GigabitEthernet1/0/1",
                      " switchport access vlan 10",
                      "interface GigabitEthernet1/0/1",
                      " switchport voice vlan 30"]
    checks = {
        "delta_lines_exact": delta_lines == expected_delta,
        "delta_lines": delta_lines,
        "voice_line_in_delta_cli":
            " switchport voice vlan 30" in delta_lines,
        "config_render_line_diff": {
            "added": sorted(added.elements()),
            "removed": sorted(removed.elements())},
        "config_diff_is_exactly_the_change": (
            sorted(added.elements()) == sorted(
                ["vlan 10", "!", "vlan 30", "!",
                 " switchport access vlan 10",
                 " switchport voice vlan 30"])
            and sorted(removed.elements()) == [
                " switchport access vlan 20"]),
        "gi1_0_1_block_has_voice_30":
            " switchport voice vlan 30" in _iface_block(
                cfg_after, "GigabitEthernet1/0/1"),
        "gi1_0_2_voice_40_preserved_in_both_renders": (
            " switchport voice vlan 40" in _iface_block(
                cfg_before, "GigabitEthernet1/0/2")
            and " switchport voice vlan 40" in _iface_block(
                cfg_after, "GigabitEthernet1/0/2")),
        "gi1_0_2_block_identical_before_after":
            _iface_block(cfg_before, "GigabitEthernet1/0/2")
            == _iface_block(cfg_after, "GigabitEthernet1/0/2"),
        "patch_status": "Rendered with the PREPARED voice-VLAN patch "
                        "applied in the working tree. The patch is "
                        "not merged; src/plan on main is unchanged.",
    }
    _dump(checks, HERE / "cli_check.json")
    return checks


# ---------------------------------------------------------------- main
def main() -> int:
    orig = _load_original_runner()
    S = json.loads((ORIG / "state_S.json").read_text())
    expected = json.loads((ORIG / "expected_diff.json").read_text())
    reference = json.loads((ORIG / "delta_reference.json").read_text())
    recorded_model = json.loads((ORIG / "delta_model.json").read_text())
    summary: dict = {}

    # (a) MODEL EDIT — re-select from the recorded generations with
    # the original rule; no new sampling.
    rows = [json.loads(l) for l in
            (ORIG / "model_generations.jsonl").read_text().splitlines()
            if l.strip()]
    selected = None
    for row in sorted(rows, key=lambda r: r["attempt"]):
        if row["parse_check"]["ok"]:
            selected = json.loads(row["generated"])
            summary["model_edit"] = {
                "selected_attempt": row["attempt"],
                "attempts": len(rows),
                "matches_recorded_delta": selected == recorded_model,
                "n_edits": len(selected["edits"]),
                "resampled": False}
            break
    if selected is None:
        summary["model_edit"] = {"selected_attempt": None,
                                 "attempts": len(rows),
                                 "matches_recorded_delta": False,
                                 "resampled": False}
        print(json.dumps(summary, indent=1, sort_keys=True))
        return 1
    _dump(selected, HERE / "delta_model.json")

    # (b) SCHEMA — original code paths, rerun-local state copies.
    _dump(S, HERE / "state_S.json")
    arms = {"reference": reference, "model": selected}
    sprimes: dict[str, dict] = {}
    for arm, delta in arms.items():
        sprime = orig.apply_edits(S, delta["edits"])
        sprimes[arm] = sprime
        out = HERE / f"state_Sprime_{arm}.json"
        _dump(sprime, out)
        summary[f"sprime_{arm}_byte_identical_to_original_run"] = (
            out.read_bytes() == (ORIG / f"state_Sprime_{arm}.json")
            .read_bytes())
        actual = orig.compute_diff(S, sprime)
        _dump(actual, HERE / f"actual_diff_{arm}.json")
        comp = orig.compare(actual, expected)
        comp["arm"] = arm
        comp["workflow"] = "access-port-workflow-rerun"
        _dump(comp, HERE / f"comparison_{arm}.json")
        summary[f"preservation_{arm}"] = comp["preservation"]

    files = [HERE / "state_S.json"] + \
        [HERE / f"state_Sprime_{a}.json" for a in arms] + \
        [REPO / "yang-learn" / "instances" / "YL-IV-01-inst.json"]
    verdicts = orig.run_yangson(files)
    with (HERE / "yangson_verdict.jsonl").open("w") as fh:
        for v in verdicts:
            fh.write(json.dumps(v) + "\n")
    summary["yangson"] = {v["file"]: v["verdict"] for v in verdicts}

    # (c) CLI RENDER — patched renderers, voice carried.
    cli_arm = "model" if "model" in sprimes else "reference"
    summary["cli_arm"] = cli_arm
    checks = cli_stage(S, sprimes[cli_arm])
    summary["cli"] = {k: checks[k] for k in (
        "delta_lines_exact", "voice_line_in_delta_cli",
        "config_diff_is_exactly_the_change",
        "gi1_0_1_block_has_voice_30",
        "gi1_0_2_voice_40_preserved_in_both_renders",
        "gi1_0_2_block_identical_before_after")}
    print(json.dumps(summary, indent=1, sort_keys=True))
    ok = (summary.get("preservation_reference") == "PASS"
          and summary.get("preservation_model") == "PASS"
          and summary["model_edit"]["matches_recorded_delta"]
          and all(summary["cli"].values()))
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
