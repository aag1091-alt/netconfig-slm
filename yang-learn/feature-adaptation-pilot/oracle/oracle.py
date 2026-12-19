#!/usr/bin/env python3
"""Expected-state oracle for the feature-adaptation pilot.

Independent implementation per oracle/README.md: computes the expected
outcome (decision, expected final state, negative controls) from a case
record's structured recipe + starting state, using reviewed platform
semantics only. It never imports generator/ or grader/ code and shares
no definitions with them beyond the YANG schema and the case-record
format. Every starting state and expected state is validated with
yangson against the scoped library (unmodified) before an outcome is
returned; an invalid expected state raises instead of shipping.

Semantics (from the audited reference packet for F1; from the scoped
modules' own must constraints for F2, verified by probe 2026-12-18):
- F1: desk port gets data VLAN D + voice VLAN V; the uplink trunk must
  also carry V and retains every other allowed VLAN. If the desk port
  already carries a different voice VLAN and the recipe does not permit
  replacement, the outcome is clarify with ZERO edits (no partial
  changes). Permission is irrelevant when there is no conflict.
- F2: the port becomes routed (switchport off) in VRF V with the given
  IP, bound to OSPFv3 process P area R (IPv4). Cross-tree prerequisites,
  enforced by the schema itself: the VRF definition (with IPv4 address
  family) must exist, and router OSPFv3 P must carry an IPv4
  address-family VRF entry for V, before the interface binding
  validates. Missing prerequisites are created only when the recipe
  permits; conflicting existing values are replaced only when the
  recipe permits; otherwise clarify with zero edits.

Run standalone to solve cases from a JSONL file:
  <repo>/.venv/bin/python oracle.py cases.jsonl -o outcomes.jsonl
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
NATIVE = "Cisco-IOS-XE-native:native"
SW = "Cisco-IOS-XE-switch:"
OSPF = "Cisco-IOS-XE-ospfv3:ospfv3"

_MODEL = None


def model():
    global _MODEL
    if _MODEL is None:
        from yangson.datamodel import DataModel

        _MODEL = DataModel.from_file(str(LIB), mod_path=[str(BUNDLE)])
    return _MODEL


def validate(state) -> None:
    model().from_raw(copy.deepcopy(state)).validate()


def canon(v) -> str:
    return json.dumps(v, sort_keys=True, separators=(",", ":"))


# ---------------------------------------------------------------- F1 --

def _f1_iface(state, name):
    for row in state[NATIVE]["interface"]["GigabitEthernet"]:
        if row["name"] == name:
            return row
    raise KeyError(f"interface {name} not in state")


def _f1_sw(row):
    return row["switchport-config"]["switchport"]


def _f1_get(row, kind):
    node = _f1_sw(row)
    for key in {
        "access": (SW + "access", SW + "vlan", SW + "vlan"),
        "voice": (SW + "voice", SW + "vlan", SW + "vlan"),
        "trunk": (SW + "trunk", SW + "allowed", SW + "vlan-v2",
                  SW + "vlan-choices", SW + "vlans"),
    }[kind]:
        if key not in node:
            return None
        node = node[key]
    return node


def _f1_apply(state, edits):
    after = copy.deepcopy(state)
    for e in edits:
        row = _f1_iface(after, e["target"])
        sw = _f1_sw(row)
        if e["field"] == "access_vlan":
            sw.setdefault(SW + "access", {}).setdefault(SW + "vlan", {})[
                SW + "vlan"] = e["value"]
        elif e["field"] == "voice_vlan":
            sw.setdefault(SW + "voice", {}).setdefault(SW + "vlan", {})[
                SW + "vlan"] = e["value"]
        elif e["field"] in ("trunk_add_vlan", "trunk_remove_vlan"):
            node = sw
            for key in (SW + "trunk", SW + "allowed", SW + "vlan-v2",
                        SW + "vlan-choices"):
                node = node.setdefault(key, {})
            cur = set()
            if node.get(SW + "vlans"):
                cur = {int(x) for x in node[SW + "vlans"].split(",")}
            if e["field"] == "trunk_add_vlan":
                cur.add(e["value"])
            else:
                cur.discard(e["value"])
            node[SW + "vlans"] = ",".join(str(x) for x in sorted(cur))
        else:
            raise ValueError(f"oracle cannot apply F1 field {e['field']}")
    return after


def solve_f1(recipe, state):
    desk = _f1_iface(state, recipe["desk_port"])
    up = _f1_iface(state, recipe["uplink"])
    want_v = recipe["voice_vlan"]
    want_d = recipe["data_vlan"]
    cur_voice = _f1_get(desk, "voice")
    if (cur_voice is not None and cur_voice != want_v
            and not recipe["may_replace_voice"]):
        return {
            "decision": "clarify",
            "edits": [],
            "question": (f"May I replace voice VLAN {cur_voice} with "
                         f"{want_v} on Gi{recipe['desk_port']}?"),
            "expected_state": copy.deepcopy(state),
        }
    edits = []
    trunk = _f1_get(up, "trunk")
    trunk_set = ({int(x) for x in trunk.split(",")} if trunk else set())
    if want_v not in trunk_set:
        edits.append({"target": recipe["uplink"],
                      "field": "trunk_add_vlan", "operation": "add",
                      "value": want_v})
    if _f1_get(desk, "access") != want_d:
        edits.append({"target": recipe["desk_port"],
                      "field": "access_vlan", "operation": "set",
                      "value": want_d})
    if cur_voice != want_v:
        edits.append({"target": recipe["desk_port"],
                      "field": "voice_vlan", "operation": "set",
                      "value": want_v})
    expected = _f1_apply(state, edits)
    return {"decision": "edit" if edits else "no_op", "edits": edits,
            "expected_state": expected}


# ---------------------------------------------------------------- F2 --

def _f2_iface(state, name):
    for row in state[NATIVE]["interface"]["GigabitEthernet"]:
        if row["name"] == name:
            return row
    raise KeyError(f"interface {name} not in state")


def _f2_vrf_def(state, name):
    for d in state[NATIVE].get("vrf", {}).get("definition", []):
        if d["name"] == name:
            return d
    return None


def _f2_router_af_vrf(state, process, vrf):
    for proc in state[NATIVE].get("router", {}).get(OSPF, []):
        if proc["id"] == process:
            for entry in (proc.get("address-family", {}).get("ipv4", {})
                          .get("vrf", [])):
                if entry["vrf"] == vrf:
                    return True
    return False


def _f2_facts(row):
    facts = {"routed": False, "vrf": None, "ip": None, "area": {}}
    conf = row.get("switchport-conf", {})
    if conf.get("switchport") is False:
        facts["routed"] = True
    facts["vrf"] = row.get("vrf", {}).get("forwarding")
    prim = (row.get("ip", {}).get("address", {}).get("primary") or {})
    if prim:
        facts["ip"] = {"address": prim["address"], "mask": prim["mask"]}
    for p in row.get(OSPF, {}).get("process-id", []):
        areas = p.get("ipv4", {}).get("area", [])
        if areas:
            facts["area"][p["id"]] = areas[0]["id"]
    return facts


def _f2_apply(state, edits):
    after = copy.deepcopy(state)
    nat = after[NATIVE]
    for e in edits:
        if e["field"] == "vrf_definition":
            defs = nat.setdefault("vrf", {}).setdefault("definition", [])
            entry = next((d for d in defs if d["name"] == e["value"]["name"]),
                         None)
            if entry is None:
                entry = {"name": e["value"]["name"]}
                defs.append(entry)
            if e["value"].get("address_family_ipv4"):
                entry.setdefault("address-family", {})["ipv4"] = {}
        elif e["field"] == "ospfv3_af_vrf":
            procs = nat.setdefault("router", {}).setdefault(OSPF, [])
            proc = next((p for p in procs if p["id"] == e["value"]["process"]),
                        None)
            if proc is None:
                proc = {"id": e["value"]["process"]}
                procs.append(proc)
            vrfs = (proc.setdefault("address-family", {})
                    .setdefault("ipv4", {}).setdefault("vrf", []))
            if not any(v["vrf"] == e["value"]["vrf"] for v in vrfs):
                vrfs.append({"vrf": e["value"]["vrf"]})
        else:
            row = _f2_iface(after, e["target"])
            if e["field"] == "switchport_mode":
                row.pop("switchport-config", None)
                row["switchport-conf"] = {"switchport": bool(e["value"])}
            elif e["field"] == "vrf_forwarding":
                row.setdefault("vrf", {})["forwarding"] = e["value"]
            elif e["field"] == "ip_address":
                row.setdefault("ip", {})["address"] = {
                    "primary": {"address": e["value"]["address"],
                                "mask": e["value"]["mask"]}}
            elif e["field"] == "ospfv3_area":
                cont = row.setdefault(OSPF, {})
                plist = cont.setdefault("process-id", [])
                proc = next((p for p in plist
                             if p["id"] == e["value"]["process"]), None)
                if proc is None:
                    proc = {"id": e["value"]["process"]}
                    plist.append(proc)
                proc.setdefault("ipv4", {})["area"] = [
                    {"id": e["value"]["area"]}]
            else:
                raise ValueError(f"oracle cannot apply F2 field {e['field']}")
    return after


def solve_f2(recipe, state):
    row = _f2_iface(state, recipe["port"])
    f = _f2_facts(row)
    want_ip = {"address": recipe["ip"], "mask": recipe["mask"]}
    vrf = recipe["vrf"]
    proc_id = recipe["ospf_process"]
    area = recipe["ospf_area"]

    conflicts = []
    if f["vrf"] is not None and f["vrf"] != vrf:
        conflicts.append(f"interface is in VRF {f['vrf']}")
    if f["ip"] is not None and f["ip"] != want_ip:
        conflicts.append(f"interface IP is {f['ip']['address']}")
    if proc_id in f["area"] and f["area"][proc_id] != area:
        conflicts.append(
            f"OSPFv3 process {proc_id} area is {f['area'][proc_id]}")
    if conflicts and not recipe["may_replace"]:
        return {
            "decision": "clarify", "edits": [],
            "question": (f"May I replace the existing configuration on "
                         f"Gi{recipe['port']} ({'; '.join(conflicts)}) "
                         f"to meet the recipe?"),
            "expected_state": copy.deepcopy(state),
        }

    definition = _f2_vrf_def(state, vrf)
    def_ok = bool(definition) and "ipv4" in definition.get(
        "address-family", {})
    af_ok = _f2_router_af_vrf(state, proc_id, vrf)
    missing = []
    if not def_ok:
        missing.append(f"VRF definition {vrf} with IPv4 address family")
    if not af_ok:
        missing.append(
            f"OSPFv3 process {proc_id} IPv4 address-family entry for "
            f"VRF {vrf}")
    if missing and not recipe["may_create_prerequisites"]:
        return {
            "decision": "clarify", "edits": [],
            "question": (f"May I create the missing prerequisites "
                         f"({'; '.join(missing)})?"),
            "expected_state": copy.deepcopy(state),
        }

    edits = []
    if not f["routed"]:
        edits.append({"target": recipe["port"],
                      "field": "switchport_mode", "operation": "set",
                      "value": False})
    if not def_ok:
        edits.append({"target": "global", "field": "vrf_definition",
                      "operation": "create",
                      "value": {"name": vrf, "address_family_ipv4": True}})
    if not af_ok:
        edits.append({"target": "global", "field": "ospfv3_af_vrf",
                      "operation": "create",
                      "value": {"process": proc_id, "vrf": vrf}})
    if f["vrf"] != vrf:
        edits.append({"target": recipe["port"],
                      "field": "vrf_forwarding", "operation": "set",
                      "value": vrf})
    if f["ip"] != want_ip:
        edits.append({"target": recipe["port"], "field": "ip_address",
                      "operation": "set", "value": want_ip})
    if f["area"].get(proc_id) != area:
        edits.append({"target": recipe["port"], "field": "ospfv3_area",
                      "operation": "set",
                      "value": {"process": proc_id, "area": area}})
    expected = _f2_apply(state, edits)
    return {"decision": "edit" if edits else "no_op", "edits": edits,
            "expected_state": expected}


# ------------------------------------------------------------- driver --

def solve(case):
    """Return the oracle outcome for one case record (validates states)."""
    recipe = case["recipe"]
    state = case["starting_state"]
    validate(state)
    if recipe["family"] == "F1":
        out = solve_f1(recipe, state)
    elif recipe["family"] == "F2":
        out = solve_f2(recipe, state)
    else:
        raise ValueError(f"unknown family {recipe['family']}")
    validate(out["expected_state"])
    out["case_id"] = case["case_id"]
    return out


def negative_controls(case, outcome):
    """Plausible-but-wrong states for a solved case, each labeled.

    Every control differs from the expected state; validity is reported,
    not assumed -- valid-but-wrong controls are the standing proof that
    schema validity alone cannot gate a pass.
    """
    if outcome["decision"] != "edit":
        return []
    recipe = case["recipe"]
    exp = outcome["expected_state"]
    controls = []
    if recipe["family"] == "F1":
        # dropped unrelated VLAN from the uplink trunk
        wrong = copy.deepcopy(exp)
        up = _f1_iface(wrong, recipe["uplink"])
        node = _f1_sw(up)
        for key in (SW + "trunk", SW + "allowed", SW + "vlan-v2",
                    SW + "vlan-choices"):
            node = node[key]
        vlans = [int(x) for x in node[SW + "vlans"].split(",")]
        keep = [v for v in vlans if v != 81]
        if keep != vlans:
            node[SW + "vlans"] = ",".join(str(x) for x in keep)
            controls.append({"label": "dropped unrelated VLAN 81 from "
                                      "uplink trunk",
                             "state": wrong})
        # bystander description changed
        wrong2 = copy.deepcopy(exp)
        for row in wrong2[NATIVE]["interface"]["GigabitEthernet"]:
            if row["name"] not in (recipe["desk_port"], recipe["uplink"]):
                row["description"] = "Desk seven"
                controls.append({"label": "bystander description changed",
                                 "state": wrong2})
                break
    else:
        # prerequisite silently dropped (schema-invalid by must chain)
        wrong = copy.deepcopy(exp)
        procs = wrong[NATIVE].get("router", {}).get(OSPF, [])
        for proc in procs:
            if proc["id"] == recipe["ospf_process"]:
                vrfs = (proc.get("address-family", {}).get("ipv4", {})
                        .get("vrf", []))
                proc["address-family"]["ipv4"]["vrf"] = [
                    v for v in vrfs if v["vrf"] != recipe["vrf"]]
                controls.append({"label": "router OSPFv3 address-family "
                                          "VRF entry dropped",
                                 "state": wrong})
                break
        # wrong area (schema-valid, wrong intent)
        wrong2 = copy.deepcopy(exp)
        row = _f2_iface(wrong2, recipe["port"])
        for p in row[OSPF]["process-id"]:
            if p["id"] == recipe["ospf_process"]:
                p["ipv4"]["area"] = [{"id": recipe["ospf_area"] + 1}]
                controls.append({"label": "wrong OSPFv3 area",
                                 "state": wrong2})
                break
    out = []
    for c in controls:
        if canon(c["state"]) == canon(exp):
            continue
        try:
            validate(c["state"])
            c["yangson_valid"] = True
        except Exception:
            c["yangson_valid"] = False
        out.append(c)
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("cases")
    ap.add_argument("-o", "--out", required=True)
    ap.add_argument("--negatives", action="store_true",
                    help="also emit negative controls per edit case")
    args = ap.parse_args()
    n = 0
    with open(args.cases) as fh, open(args.out, "w") as out:
        for line in fh:
            if not line.strip():
                continue
            case = json.loads(line)
            outcome = solve(case)
            if args.negatives:
                outcome["negative_controls"] = negative_controls(
                    case, outcome)
            out.write(json.dumps(outcome) + "\n")
            n += 1
    print(f"oracle: {n} cases solved -> {args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
