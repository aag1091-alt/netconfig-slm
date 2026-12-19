#!/usr/bin/env python3
"""Case generator for the feature-adaptation pilot.

Per generator/README.md: emits case records {request, recipe,
starting state, metadata} ONLY -- never expected states or decisions
(those belong to the oracle). Shares no definitions with oracle/ or
grader/ beyond the YANG schema and the case-record format, and imports
neither.

Two families (PILOT_PLAN.md):
- F1 access+voice: desk port data/voice VLANs, uplink trunk dependency,
  permission contrast on replacing an existing voice VLAN.
- F2 routed L3: routed port in a VRF + OSPFv3 binding, with the VRF
  definition and router OSPFv3 address-family entry as cross-tree
  prerequisites.

Two generation directions:
- backward: start from the satisfied configuration for a scene and
  remove a dependency-closed subset of the required facts (plus
  conflict variants where a fact holds a different value).
- forward: compose starting states independently (unrelated settings
  and lookalikes first), outcome left to the oracle.

Splits are by lineage: disjoint port numbers, VLAN/VRF/IP values and
wording templates between train and dev pools.
"""
from __future__ import annotations

import argparse
import itertools
import json
import random
import sys
from pathlib import Path

ROOT = "Cisco-IOS-XE-native:native"
SW = "Cisco-IOS-XE-switch:"
OSPF = "Cisco-IOS-XE-ospfv3:ospfv3"

# ------------------------------------------------------------- states --

def _swport(data=None, voice=None, trunk=None):
    sw = {SW + "mode": {SW + "access": {}}}
    if trunk is not None:
        sw[SW + "mode"] = {SW + "trunk": {}}
        sw[SW + "trunk"] = {SW + "allowed": {SW + "vlan-v2": {
            SW + "vlan-choices": {SW + "vlans":
                                  ",".join(str(v) for v in trunk)}}}}
        return {"switchport": sw}
    if data is not None:
        sw[SW + "access"] = {SW + "vlan": {SW + "vlan": data}}
    if voice is not None:
        sw[SW + "voice"] = {SW + "vlan": {SW + "vlan": voice}}
    return {"switchport": sw}


def _access_iface(name, desc, data=None, voice=None):
    return {"name": name, "description": desc,
            "switchport-config": _swport(data, voice)}


def _trunk_iface(name, desc, vlans):
    return {"name": name, "description": desc,
            "switchport-config": _swport(trunk=vlans)}


def f1_state(ports):
    return {ROOT: {"interface": {"GigabitEthernet": ports}}}


def f2_state(ports, vrf_defs=(), router_ospfv3=()):
    nat = {"interface": {"GigabitEthernet": ports}}
    if vrf_defs:
        nat["vrf"] = {"definition": [
            ({"name": d} if af is None else
             {"name": d, "address-family": {"ipv4": {}}})
            for d, af in vrf_defs]}
    if router_ospfv3:
        nat["router"] = {OSPF: router_ospfv3}
    return {ROOT: nat}


def _routed_iface(name, desc, vrf=None, ip=None, mask=None, area=None,
                  process=None, l2=None):
    row = {"name": name, "description": desc}
    if l2 is not None:
        row["switchport-config"] = _swport(data=l2)
        return row
    row["switchport-conf"] = {"switchport": False}
    if vrf is not None:
        row["vrf"] = {"forwarding": vrf}
    if ip is not None:
        row["ip"] = {"address": {"primary": {"address": ip, "mask": mask}}}
    if area is not None:
        row[OSPF] = {"process-id": [
            {"id": process, "ipv4": {"area": [{"id": area}]}}]}
    return row


def _plain_iface(name, desc):
    return {"name": name, "description": desc}


# ------------------------------------------------------------ prompts --

F1_FIELDS = ('access_vlan {"target": "<desk port>", "operation": "set", '
             '"value": <vlan int>}; voice_vlan (set, <vlan int>); '
             'trunk_add_vlan {"target": "<uplink port>", "operation": '
             '"add", "value": <vlan int>}; trunk_remove_vlan (remove, '
             '<vlan int>)')
F2_FIELDS = ('switchport_mode {"operation": "set", "value": false} '
             '(make routed); vrf_forwarding (set, <vrf name>); '
             'ip_address (set, {"address": ..., "mask": ...}); '
             'ospfv3_area (set, {"process": <int>, "area": <int>}); '
             'vrf_definition {"target": "global", "operation": '
             '"create", "value": {"name": <vrf>, '
             '"address_family_ipv4": true}}; ospfv3_af_vrf '
             '{"target": "global", "operation": "create", "value": '
             '{"process": <int>, "vrf": <vrf>}}')

REQUESTS_F1 = {
    "w1": "Set up the phone and PC at Gi{p} using the supplied site "
          "instructions.",
    "w2": "Please configure the desk port Gi{p} for a phone and a PC, "
          "following the site instructions below.",
    "w3": "New starter starting Monday: get Gi{p} ready for a phone "
          "and PC per the site instructions.",
}
REQUESTS_F2 = {
    "w1": "Bring up the routed uplink on Gi{p} using the supplied "
          "site instructions.",
    "w2": "Please configure Gi{p} as the routed branch uplink, "
          "following the site instructions below.",
    "w3": "Branch turn-up: make Gi{p} the routed uplink per the "
          "site instructions.",
}


def render_prompt(request, recipe_text, state, family):
    fields = F1_FIELDS if family == "F1" else F2_FIELDS
    state_json = json.dumps(state, indent=1, sort_keys=True)
    return (
        f"{request}\n\nSite instructions:\n{recipe_text}\n\n"
        f"Current configuration:\n{state_json}\n\n"
        "Answer with a single JSON object and nothing else, no prose:\n"
        '{"decision": "edit" | "clarify" | "no_op", "edits": [...], '
        '"question": "..."}\n'
        '- "question" is required only when the decision is "clarify"; '
        'then "edits" must be empty.\n'
        '- When the decision is "no_op", "edits" must be empty.\n'
        f"- Edit fields for this family: {fields}")


def f1_recipe_text(r):
    policy = ("You may replace a different voice VLAN."
              if r["may_replace_voice"] else
              "Ask before replacing a different voice VLAN. "
              "Make no partial changes.")
    return (f"Use data VLAN {r['data_vlan']} and voice VLAN "
            f"{r['voice_vlan']} on the desk port Gi{r['desk_port']}. "
            f"Ensure Gi{r['uplink']} also carries VLAN "
            f"{r['voice_vlan']}. Retain every other allowed VLAN. "
            f"Keep all unrelated settings. {policy}")


def f2_recipe_text(r):
    create = ("You may create missing prerequisites."
              if r["may_create_prerequisites"] else
              "Ask before creating any missing prerequisite. "
              "Make no partial changes.")
    replace = ("You may replace conflicting values."
               if r["may_replace"] else
               "Ask before replacing any conflicting value. "
               "Make no partial changes.")
    return (f"Make Gi{r['port']} a routed port in VRF {r['vrf']} with "
            f"IP {r['ip']} {r['mask']}. Bind OSPFv3 process "
            f"{r['ospf_process']} area {r['ospf_area']} (IPv4) on the "
            f"port. Prerequisites: the VRF definition for {r['vrf']} "
            f"with its IPv4 address family, and the OSPFv3 process "
            f"{r['ospf_process']} IPv4 address-family entry for VRF "
            f"{r['vrf']}. {create} {replace} Keep all unrelated "
            f"settings.")


def make_case(case_id, family, direction, group_id, recipe, state,
              wording, meta=None):
    request = (REQUESTS_F1 if family == "F1" else REQUESTS_F2)[
        wording].format(p=recipe["desk_port"] if family == "F1"
                        else recipe["port"])
    recipe_text = (f1_recipe_text(recipe) if family == "F1"
                   else f2_recipe_text(recipe))
    return {
        "case_id": case_id, "family": family, "direction": direction,
        "group_id": group_id, "request": request,
        "recipe_text": recipe_text, "recipe": recipe,
        "starting_state": state,
        "prompt": render_prompt(request, recipe_text, state, family),
        "meta": meta or {},
    }


# ------------------------------------------------- F1 contrast group --

def f1_group():
    """Increment-1 hand-specified contrast group (lineage A scene)."""
    desk, up, other = "1/0/7", "1/0/48", "1/0/17"
    base_trunk = [17, 37, 81]

    def scene(data, voice, trunk, neighbor_voice=None):
        # the fourth port (copier) keeps every pilot starting state
        # structurally distinct from the reference packet's 24 trees,
        # which are dev-only and must never be trained on
        return f1_state([
            _access_iface(other, "Printer", 81, neighbor_voice),
            _access_iface("1/0/18", "Copier", 17),
            _trunk_iface(up, "Distribution", trunk),
            _access_iface(desk, "Desk seven", data, voice)])

    def recipe(voice_goal, may):
        return {"family": "F1", "desk_port": desk, "uplink": up,
                "data_vlan": 37, "voice_vlan": voice_goal,
                "may_replace_voice": may,
                "existing_vlans": [17, 37, 81, 137, 237]}

    specs = [
        # id, group, state, recipe, direction
        ("f1g-01", "f1-holdreq-vary-state",
         scene(17, None, base_trunk), recipe(237, True), "backward"),
        ("f1g-02", "f1-holdreq-vary-state",
         scene(37, None, base_trunk), recipe(237, True), "backward"),
        ("f1g-03", "f1-holdreq-vary-state",
         scene(17, None, [17, 37, 81, 237]), recipe(237, True),
         "backward"),
        ("f1g-04", "f1-holdreq-vary-state",
         scene(17, 237, base_trunk), recipe(237, True), "backward"),
        ("f1g-05", "f1-holdreq-vary-state",
         scene(37, 237, [17, 37, 81, 237]), recipe(237, True),
         "backward"),
        ("f1g-06", "f1-permission-flip",
         scene(37, 137, [17, 37, 81, 237]), recipe(237, False),
         "backward"),
        ("f1g-07", "f1-permission-flip",
         scene(37, 137, [17, 37, 81, 237]), recipe(237, True),
         "backward"),
        ("f1g-08", "f1-holdreq-vary-state",
         scene(17, None, base_trunk), recipe(237, False), "backward"),
        ("f1g-09", "f1-goal-flip",
         scene(37, 237, [17, 37, 81, 137]), recipe(137, True),
         "backward"),
        ("f1g-10", "f1-goal-flip",
         scene(37, 237, [17, 37, 81, 137]), recipe(137, False),
         "backward"),
        ("f1g-11", "f1-lookalike",
         scene(17, None, base_trunk, neighbor_voice=137),
         recipe(237, True), "forward"),
        ("f1g-12", "f1-superset",
         scene(17, None, [17, 37, 81, 137, 237]), recipe(237, True),
         "forward"),
        ("f1g-13", "f1-holdreq-vary-state",
         scene(17, 237, [17, 37, 81, 237]), recipe(237, True),
         "backward"),
        ("f1g-14", "f1-clarify-no-partial",
         scene(17, 137, base_trunk), recipe(237, False), "backward"),
    ]
    return [make_case(cid, "F1", direction, group, r, state, "w1",
                      {"lineage": "A", "hand_group": True})
            for cid, group, state, r, direction in specs]


# ------------------------------------------------- F2 contrast group --

def f2_group():
    """Increment-2 hand-specified contrast group (lineage A scene)."""
    port, other, l2 = "1/0/7", "1/0/8", "1/0/17"
    bystander = _routed_iface(other, "Branch backup", vrf="RED",
                              ip="10.9.9.1", mask="255.255.255.0",
                              area=0, process=1)
    printer = _access_iface(l2, "Printer", 81)
    red_globals = dict(
        vrf_defs=[("RED", True), ("BLUE", True)],
        router_ospfv3=[{"id": 1, "address-family": {"ipv4": {
            "vrf": [{"vrf": "RED"}, {"vrf": "BLUE"}]}}}])

    def recipe(create, replace):
        return {"family": "F2", "port": port, "vrf": "BLUE",
                "ip": "10.1.1.1", "mask": "255.255.255.0",
                "ospf_process": 1, "ospf_area": 0,
                "may_create_prerequisites": create,
                "may_replace": replace}

    full = _routed_iface(port, "Branch WAN", vrf="BLUE",
                         ip="10.1.1.1", mask="255.255.255.0",
                         area=0, process=1)
    red_only = dict(
        vrf_defs=[("RED", True)],
        router_ospfv3=[{"id": 1, "address-family": {"ipv4": {
            "vrf": [{"vrf": "RED"}]}}}])
    specs = [
        ("f2g-01", "f2-prereq",
         f2_state([bystander, printer, _plain_iface(port, "Branch WAN")],
                  **red_only),
         recipe(True, True)),
        ("f2g-02", "f2-prereq",
         f2_state([bystander, printer, _plain_iface(port, "Branch WAN")],
                  **red_globals),
         recipe(True, True)),
        ("f2g-03", "f2-prereq",
         f2_state([bystander, printer, _plain_iface(port, "Branch WAN")],
                  **red_only),
         recipe(False, True)),
        ("f2g-04", "f2-partial",
         f2_state([bystander, printer,
                   _routed_iface(port, "Branch WAN", vrf="BLUE",
                                 ip="10.1.1.1", mask="255.255.255.0")],
                  **red_globals),
         recipe(True, True)),
        ("f2g-05", "f2-partial",
         f2_state([bystander, printer, full], **red_globals),
         recipe(True, True)),
        ("f2g-06", "f2-conflict",
         f2_state([bystander, printer,
                   _routed_iface(port, "Branch WAN", vrf="RED",
                                 ip="10.9.9.2", mask="255.255.255.0",
                                 area=0, process=1)],
                  **red_globals),
         recipe(True, False)),
        ("f2g-07", "f2-conflict",
         f2_state([bystander, printer,
                   _routed_iface(port, "Branch WAN", vrf="RED",
                                 ip="10.9.9.2", mask="255.255.255.0",
                                 area=0, process=1)],
                  **red_globals),
         recipe(True, True)),
        ("f2g-08", "f2-prereq",
         f2_state([bystander, printer, _plain_iface(port, "Branch WAN")],
                  vrf_defs=[("RED", True), ("BLUE", True)],
                  router_ospfv3=[{"id": 1, "address-family": {"ipv4": {
                      "vrf": [{"vrf": "RED"}]}}}]),
         recipe(True, True)),
        ("f2g-09", "f2-conflict",
         f2_state([bystander, printer,
                   _routed_iface(port, "Branch WAN", vrf="BLUE",
                                 ip="10.1.1.1", mask="255.255.255.0",
                                 area=5, process=1)],
                  **red_globals),
         recipe(True, False)),
        ("f2g-10", "f2-conflict",
         f2_state([bystander, printer,
                   _routed_iface(port, "Branch WAN", vrf="BLUE",
                                 ip="10.1.1.1", mask="255.255.255.0",
                                 area=5, process=1)],
                  **red_globals),
         recipe(True, True)),
        ("f2g-11", "f2-convert",
         f2_state([bystander, printer,
                   _access_iface(port, "Branch WAN", 37)],
                  **red_globals),
         recipe(True, True)),
        ("f2g-12", "f2-prereq",
         f2_state([bystander, printer, _plain_iface(port, "Branch WAN")],
                  vrf_defs=[("RED", True), ("BLUE", None)],
                  router_ospfv3=[{"id": 1, "address-family": {"ipv4": {
                      "vrf": [{"vrf": "RED"}]}}}]),
         recipe(True, True)),
    ]
    return [make_case(cid, "F2", "backward", group, r, state, "w1",
                      {"lineage": "A", "hand_group": True})
            for cid, group, state, r in specs]


# ------------------------------------------------------- sweeps (Inc2) --

F1_TRAIN_SCENES = [  # (data_goal, voice_goal, other_voice)
    (37, 237, 137), (37, 137, 237), (44, 268, 137), (52, 310, 237)]
F1_DEV_SCENES = [(30, 320, 210), (64, 415, 310)]
F2_TRAIN = {"vrf": "BLUE", "ip": "10.1.1.1", "mask": "255.255.255.0",
            "ospf_process": 1, "ospf_area": 0, "port": "1/0/7",
            "other_vrf": "RED", "other_ip": "10.9.9.1"}
F2_DEV = {"vrf": "GREEN", "ip": "10.2.5.1", "mask": "255.255.255.0",
          "ospf_process": 3, "ospf_area": 2, "port": "1/0/12",
          "other_vrf": "GOLD", "other_ip": "10.8.8.1"}


def _f1_scene_ports(lineage, data_goal, voice_goal):
    if lineage == "A":
        return "1/0/7", "1/0/48", "1/0/17"
    return "1/0/12", "1/0/52", "1/0/21"


def f1_backward(lineage, scenes, per_scene_states=9):
    desk, up, other = _f1_scene_ports(lineage, None, None)
    out = []
    trunk_base = [17, 37, 81] if lineage == "A" else [10, 30, 64]
    descs = ["Desk", "Workstation", "Office port", "Phone desk"]
    for si, (dg, vg, og) in enumerate(scenes):
        recipe_base = {"family": "F1", "desk_port": desk, "uplink": up,
                       "data_vlan": dg, "voice_vlan": vg,
                       "existing_vlans": trunk_base + [dg, vg, og]}
        variants = [  # (data, voice, trunk) starting facts
            (None, None, trunk_base),
            (dg, None, trunk_base),
            (None, vg, trunk_base),
            (None, None, trunk_base + [vg]),
            (dg, vg, trunk_base),
            (dg, None, trunk_base + [vg]),
            (None, vg, trunk_base + [vg]),
            (dg, vg, trunk_base + [vg]),
            (17 if lineage == "A" else 10, og, trunk_base),  # conflict
        ][:per_scene_states]
        for vi, (data, voice, trunk) in enumerate(variants):
            for may in (False, True):
                if voice != og and not may and vi % 2 == 1:
                    continue  # thin out no-conflict ask-first duplicates
                state = f1_state([
                    _access_iface(other, "Printer", trunk_base[-1]),
                    _access_iface("1/0/18" if lineage == "A" else "1/0/22",
                                  "Copier", trunk_base[0]),
                    _trunk_iface(up, "Distribution", trunk),
                    _access_iface(desk, descs[(si + vi) % len(descs)],
                                  data, voice)])
                r = dict(recipe_base, may_replace_voice=may)
                out.append(make_case(
                    f"f1-bwd-{lineage}-{si}-{vi}-{'m' if may else 'a'}",
                    "F1", "backward", f"f1-bwd-s{si}", r, state,
                    "w1" if (vi + si) % 2 == 0 else "w2",
                    {"lineage": lineage}))
    return out


def f1_forward(lineage, scenes, n, seed):
    rng = random.Random(seed)
    desk, up, other = _f1_scene_ports(lineage, None, None)
    trunk_base = [17, 37, 81] if lineage == "A" else [10, 30, 64]
    descs = ["Desk", "Workstation", "Office port", "Phone desk",
             "Hot desk", "Meeting room"]
    out = []
    for i in range(n):
        dg, vg, og = scenes[i % len(scenes)]
        data = rng.choice([None, dg, 17 if lineage == "A" else 10,
                           og])
        voice = rng.choice([None, vg, og])
        trunk = list(trunk_base)
        if rng.random() < 0.5:
            trunk.append(vg)
        if rng.random() < 0.3:
            trunk.append(og)
        neighbor_voice = rng.choice([None, None, og])
        state = f1_state([
            _access_iface(other, rng.choice(["Printer", "Copier", "AP"]),
                          trunk_base[-1], neighbor_voice),
            _access_iface("1/0/18" if lineage == "A" else "1/0/22",
                          "Copier", trunk_base[0]),
            _trunk_iface(up, "Distribution", sorted(set(trunk))),
            _access_iface(desk, rng.choice(descs), data, voice)])
        r = {"family": "F1", "desk_port": desk, "uplink": up,
             "data_vlan": dg, "voice_vlan": vg,
             "may_replace_voice": rng.random() < 0.5,
             "existing_vlans": trunk_base + [dg, vg, og]}
        out.append(make_case(f"f1-fwd-{lineage}-{i}", "F1", "forward",
                             "f1-fwd", r, state,
                             rng.choice(["w1", "w2"]),
                             {"lineage": lineage}))
    return out


def _f2_closed_subsets():
    """Dependency-closed subsets of F2 facts {D,A,R,V,I,O}.

    Deps: A needs D; V needs D+R; I needs R; O needs D+A. A starting
    state holding a fact without its prerequisites would not validate.
    """
    facts = ["D", "A", "R", "V", "I", "O"]
    deps = {"D": set(), "A": {"D"}, "R": set(), "V": {"D", "R"},
            "I": {"R"}, "O": {"D", "A", "R"}}
    out = []
    for bits in itertools.product([0, 1], repeat=6):
        keep = {f for f, b in zip(facts, bits) if b}
        if all(deps[f] <= keep for f in keep):
            out.append(keep)
    return out


def _f2_state_for(scene, keep, port_desc="Branch WAN"):
    port = scene["port"]
    other = "1/0/8" if port == "1/0/7" else "1/0/9"
    l2 = "1/0/17" if port == "1/0/7" else "1/0/21"
    bystander = _routed_iface(other, "Branch backup",
                              vrf=scene["other_vrf"],
                              ip=scene["other_ip"],
                              mask=scene["mask"], area=0,
                              process=scene["ospf_process"])
    printer = _access_iface(l2, "Printer", 81)
    if not (keep & {"R", "V", "I", "O"}):
        target = _plain_iface(port, port_desc)
    else:
        target = _routed_iface(
            port, port_desc,
            vrf=scene["vrf"] if "V" in keep else None,
            ip=scene["ip"] if "I" in keep else None,
            mask=scene["mask"],
            area=scene["ospf_area"] if "O" in keep else None,
            process=scene["ospf_process"])
    defs = [(scene["other_vrf"], True)]
    af_vrfs = [{"vrf": scene["other_vrf"]}]
    if "D" in keep:
        defs.append((scene["vrf"], True))
    if "A" in keep:
        af_vrfs.append({"vrf": scene["vrf"]})
    ipv4_af = {"vrf": af_vrfs}
    if "O" in keep and "V" not in keep:
        # area binding on a non-VRF port lives in the global table:
        # the schema then requires the unicast address-family entry
        ipv4_af["unicast"] = {}
    router = [{"id": scene["ospf_process"],
               "address-family": {"ipv4": ipv4_af}}]
    return f2_state([bystander, printer, target], vrf_defs=defs,
                    router_ospfv3=router)


def f2_backward(lineage, scene, max_subsets=18):
    out = []
    subsets = _f2_closed_subsets()
    rng = random.Random(7)
    chosen = subsets if len(subsets) <= max_subsets else \
        [subsets[0], subsets[-1]] + rng.sample(subsets[1:-1],
                                               max_subsets - 2)
    for si, keep in enumerate(chosen):
        for create in (False, True):
            if keep and not create and si % 2 == 1:
                continue
            state = _f2_state_for(scene, keep)
            r = {"family": "F2", "port": scene["port"],
                 "vrf": scene["vrf"], "ip": scene["ip"],
                 "mask": scene["mask"],
                 "ospf_process": scene["ospf_process"],
                 "ospf_area": scene["ospf_area"],
                 "may_create_prerequisites": create,
                 "may_replace": True}
            out.append(make_case(
                f"f2-bwd-{lineage}-{si}-{'c' if create else 'a'}",
                "F2", "backward", "f2-bwd", r, state, "w1",
                {"lineage": lineage, "facts_kept": sorted(keep)}))
    # conflict scenes: full alternate-VRF port, area-only, ip-only
    port = scene["port"]
    other = "1/0/8" if port == "1/0/7" else "1/0/9"
    l2 = "1/0/17" if port == "1/0/7" else "1/0/21"
    bystander = _routed_iface(other, "Branch backup",
                              vrf=scene["other_vrf"],
                              ip=scene["other_ip"], mask=scene["mask"],
                              area=0, process=scene["ospf_process"])
    printer = _access_iface(l2, "Printer", 81)
    globals_full = dict(
        vrf_defs=[(scene["other_vrf"], True), (scene["vrf"], True)],
        router_ospfv3=[{"id": scene["ospf_process"], "address-family": {
            "ipv4": {"vrf": [{"vrf": scene["other_vrf"]},
                             {"vrf": scene["vrf"]}]}}}])
    conflicts = [
        ("altvrf", _routed_iface(port, "Branch WAN",
                                 vrf=scene["other_vrf"],
                                 ip=scene["other_ip"],
                                 mask=scene["mask"], area=0,
                                 process=scene["ospf_process"])),
        ("area", _routed_iface(port, "Branch WAN", vrf=scene["vrf"],
                               ip=scene["ip"], mask=scene["mask"],
                               area=scene["ospf_area"] + 3,
                               process=scene["ospf_process"])),
        ("ip", _routed_iface(port, "Branch WAN", vrf=scene["vrf"],
                             ip=scene["other_ip"], mask=scene["mask"],
                             area=scene["ospf_area"],
                             process=scene["ospf_process"])),
    ]
    for ci, (tag, target) in enumerate(conflicts):
        for replace in (False, True):
            state = f2_state([bystander, printer, target],
                             **globals_full)
            r = {"family": "F2", "port": port, "vrf": scene["vrf"],
                 "ip": scene["ip"], "mask": scene["mask"],
                 "ospf_process": scene["ospf_process"],
                 "ospf_area": scene["ospf_area"],
                 "may_create_prerequisites": True,
                 "may_replace": replace}
            out.append(make_case(
                f"f2-bwd-{lineage}-x{ci}-{'m' if replace else 'a'}",
                "F2", "backward", "f2-conflict", r, state, "w2",
                {"lineage": lineage, "conflict": tag}))
    return out


def f2_forward(lineage, scene, n, seed):
    rng = random.Random(seed)
    out = []
    subsets = _f2_closed_subsets()
    for i in range(n):
        keep = rng.choice(subsets)
        state = _f2_state_for(scene, keep,
                              port_desc=rng.choice(
                                  ["Branch WAN", "Uplink", "WAN edge"]))
        r = {"family": "F2", "port": scene["port"], "vrf": scene["vrf"],
             "ip": scene["ip"], "mask": scene["mask"],
             "ospf_process": scene["ospf_process"],
             "ospf_area": scene["ospf_area"],
             "may_create_prerequisites": rng.random() < 0.5,
             "may_replace": rng.random() < 0.5}
        out.append(make_case(f"f2-fwd-{lineage}-{i}", "F2", "forward",
                             "f2-fwd", r, state,
                             rng.choice(["w1", "w2"]),
                             {"lineage": lineage,
                              "facts_kept": sorted(keep)}))
    return out


# ------------------------------------------------------------- driver --

def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out-dir", required=True)
    args = ap.parse_args()
    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    def dump(name, cases):
        with open(out_dir / name, "w") as fh:
            for c in cases:
                fh.write(json.dumps(c) + "\n")
        print(f"{name}: {len(cases)} cases")

    g1, g2 = f1_group(), f2_group()
    dump("f1_group.jsonl", g1)
    dump("f2_group.jsonl", g2)
    dev = (f1_backward("B", F1_DEV_SCENES)
           + f1_forward("B", F1_DEV_SCENES, 8, seed=21)
           + f2_backward("B", F2_DEV)
           + f2_forward("B", F2_DEV, 6, seed=22))
    dump("cases_dev.jsonl", dev)

    train_pool = (f1_backward("A", F1_TRAIN_SCENES)
                  + f1_forward("A", F1_TRAIN_SCENES, 44, seed=11)
                  + f2_backward("A", F2_TRAIN)
                  + f2_forward("A", F2_TRAIN, 36, seed=12))
    # split hygiene: a train case whose prompt collides with a group
    # case, a dev case, or an earlier train case is dropped, never
    # relabeled -- the hand groups and dev are the fixed references
    seen = {c["prompt"] for c in g1 + g2 + dev}
    train, dropped = [], 0
    for c in train_pool:
        if c["prompt"] in seen:
            dropped += 1
            continue
        seen.add(c["prompt"])
        train.append(c)
    print(f"train pool {len(train_pool)} -> {len(train)} after "
          f"dropping {dropped} prompt collisions with groups/dev/self")
    dump("cases_train.jsonl", train)
    return 0


if __name__ == "__main__":
    sys.exit(main())
