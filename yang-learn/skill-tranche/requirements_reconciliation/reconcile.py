#!/usr/bin/env python3
"""Checker 1 — the requirements-reconciliation labeler.

Implements the semantics in DESIGN_RB.md by generic path
algebra: requirement objects expand declaratively to leaf
assertions and entry requirements; the target is computed by
set operations against the flattened state. This is the only
component allowed to assign targets during generation.

Formal state: nested JSON (simplified IOS-XE-native shape).
flatten(state) -> {fact_path: value} with entry facts
(entry_path -> True) and leaf facts (leaf_path -> value).
"""
from __future__ import annotations

import json

# list segment -> key fields, in path order
KEYS = {
    "GigabitEthernet": ("name",),
    "TenGigabitEthernet": ("name",),
    "configuration-entry": ("vlan-id",),
    "route": ("prefix", "mask"),
    "extended": ("name",),
    "rule": ("seq",),
}
LEAF_LISTS = {"servers", "name-servers"}


def _keystr(seg: str, entry: dict) -> str:
    return ",".join(str(entry[k]) for k in KEYS[seg])


def flatten(state: dict) -> dict:
    """Iterative flattening to fact paths (checker 1's walker)."""
    facts: dict = {}
    stack = [("", state)]
    while stack:
        prefix, node = stack.pop()
        if isinstance(node, dict):
            for k, v in node.items():
                p = f"{prefix}/{k}" if prefix else k
                if isinstance(v, list) and v and isinstance(v[0], dict) \
                        and k in KEYS:
                    for entry in v:
                        ep = f"{p}[{_keystr(k, entry)}]"
                        facts[ep] = True
                        rest = {kk: vv for kk, vv in entry.items()
                                if kk not in KEYS[k]}
                        stack.append((ep, rest))
                elif isinstance(v, list) and k in LEAF_LISTS:
                    facts[p] = sorted(v)
                else:
                    stack.append((p, v))
        else:
            facts[prefix] = node
    return facts


# ---------------------------------------------------------------- expansion
def _iface_base(req: dict) -> str:
    return f"interface/{req['itype']}[{req['interface']}]"


def expand(req: dict):
    """One requirement object -> (pairs, entries, missing).

    pairs: list of (leaf_path, value) assertions.
    entries: {entry_path: {"path": list_path, "key": {...}}}.
    missing: list of leaf paths whose value was not supplied.
    """
    f = req["feature"]
    pairs: list = []
    entries: dict = {}
    missing: list = []

    def entry(list_path, key, entry_path):
        entries[entry_path] = {"path": list_path, "key": key}

    if f == "RB-F1":
        base = _iface_base(req)
        entry(f"interface/{req['itype']}", {"name": req["interface"]}, base)
        pairs.append((f"{base}/ip-address", req["address"]))
        if req.get("mask") is None:
            missing.append(f"{base}/ip-mask")
        else:
            pairs.append((f"{base}/ip-mask", req["mask"]))
    elif f == "RB-F2":
        base = _iface_base(req)
        entry(f"interface/{req['itype']}", {"name": req["interface"]}, base)
        pairs.append((f"{base}/switchport/mode", "access"))
        if req.get("vlan") is None:
            missing.append(f"{base}/switchport/access-vlan")
        else:
            pairs.append((f"{base}/switchport/access-vlan", req["vlan"]))
            vep = f"vlan/configuration-entry[{req['vlan']}]"
            entry("vlan/configuration-entry",
                  {"vlan-id": req["vlan"]}, vep)
    elif f == "RB-F3":
        ep = f"ip/route[{req['prefix']},{req['mask']}]"
        entry("ip/route", {"prefix": req["prefix"],
                           "mask": req["mask"]}, ep)
        if req.get("next_hop") is None:
            missing.append(f"{ep}/next-hop")
        else:
            pairs.append((f"{ep}/next-hop", req["next_hop"]))
    elif f == "RB-F4":
        base = _iface_base(req)
        entry(f"interface/{req['itype']}", {"name": req["interface"]}, base)
        pairs.append((f"{base}/ospf/process-id", req["process"]))
        if req.get("area") is None:
            missing.append(f"{base}/ospf/area")
        else:
            pairs.append((f"{base}/ospf/area", req["area"]))
    elif f == "RB-F5":
        aep = f"ip/access-list/extended[{req['acl']}]"
        entry("ip/access-list/extended", {"name": req["acl"]}, aep)
        for rule in req["rules"]:
            rep = f"{aep}/rule[{rule['seq']}]"
            entry(f"{aep}/rule", {"seq": rule["seq"]}, rep)
            pairs.append((f"{rep}/action", rule["action"]))
            pairs.append((f"{rep}/source", rule["source"]))
            pairs.append((f"{rep}/destination", rule["destination"]))
    elif f == "RB-F6":
        if "ntp" in req:
            if req["ntp"] is None:
                missing.append("ntp/servers")
            else:
                pairs.append(("ntp/servers", sorted(req["ntp"])))
        if "dns" in req:
            if req["dns"] is None:
                missing.append("ip/name-servers")
            else:
                pairs.append(("ip/name-servers", sorted(req["dns"])))
    else:
        raise ValueError(f)
    return pairs, entries, missing


def _entry_ancestors(leaf_path: str) -> list[str]:
    """Entry paths that own a leaf: every prefix of the path
    that ends at a bracketed segment."""
    out = []
    parts = leaf_path.split("/")
    for i, part in enumerate(parts):
        if part.endswith("]"):
            out.append("/".join(parts[:i + 1]))
    return out


def reconcile(facts: dict, requirements: list[dict]) -> dict:
    """Compute the target for (flattened S, formal R)."""
    pairs: list = []
    entries: dict = {}
    missing: list = []
    for req in requirements:
        p, e, m = expand(req)
        pairs.extend(p)
        entries.update(e)
        missing.extend(m)
    if missing:
        return {"outcome": "clarify", "reason": "missing-information",
                "detail": sorted(missing)[0]}
    by_path: dict[str, set] = {}
    for path, value in pairs:
        by_path.setdefault(path, set()).add(
            json.dumps(value, sort_keys=True))
    conflicts = sorted(p for p, vs in by_path.items() if len(vs) > 1)
    if conflicts:
        return {"outcome": "clarify",
                "reason": "contradictory-requirements",
                "detail": conflicts[0]}
    assertions = dict(pairs)
    needed = dict(entries)
    for path in assertions:
        for anc in _entry_ancestors(path):
            if anc not in needed:
                # Ancestor entries implied by an asserted leaf but
                # not declared by the feature expansion (e.g. an
                # interface entry behind a switchport leaf) are
                # already in `entries` for every feature here;
                # anything else would be a schema bug.
                raise AssertionError(f"undeclared ancestor {anc}")
    edits = []
    for ep in sorted(needed):
        if facts.get(ep) is not True:
            info = needed[ep]
            edits.append({"op": "add_entry", "path": info["path"],
                          "key": info["key"],
                          "new": dict(info["key"])})
    for path in sorted(assertions):
        if facts.get(path) != assertions[path]:
            edits.append({"op": "set", "path": path,
                          "new": assertions[path]})
    if not edits:
        return {"outcome": "no-op", "edits": []}
    return {"outcome": "delta", "edits": edits}


def apply_facts(facts: dict, edits: list[dict],
                entries: dict) -> dict:
    """Apply a delta to flattened facts (generator self-check)."""
    out = dict(facts)
    for e in edits:
        if e["op"] == "add_entry":
            # find the entry path registered for this list+key
            for ep, info in entries.items():
                if info["path"] == e["path"] and info["key"] == e["key"]:
                    out[ep] = True
                    break
            else:
                raise AssertionError(f"unknown entry {e}")
        else:
            out[e["path"]] = e["new"]
    return out


def target_json(target: dict) -> str:
    return json.dumps(target, separators=(", ", ": "))


if __name__ == "__main__":
    # Smoke checks against hand-computed cases.
    S = {"interface": {"GigabitEthernet": [
        {"name": "1/0/5", "ip-address": "10.218.5.1"}]}}
    R = [{"feature": "RB-F1", "itype": "GigabitEthernet",
          "interface": "1/0/5", "address": "10.218.5.1",
          "mask": "255.255.255.0"}]
    t = reconcile(flatten(S), R)
    assert t == {"outcome": "delta", "edits": [
        {"op": "set",
         "path": "interface/GigabitEthernet[1/0/5]/ip-mask",
         "new": "255.255.255.0"}]}, t
    R[0]["mask"] = None
    t = reconcile(flatten(S), R)
    assert t["outcome"] == "clarify" and \
        t["reason"] == "missing-information", t
    R2 = [{"feature": "RB-F2", "itype": "GigabitEthernet",
           "interface": "1/0/7", "vlan": 312}]
    t = reconcile(flatten({}), R2)
    assert [e["op"] for e in t["edits"]] == [
        "add_entry", "add_entry", "set", "set"], t
    print("reconcile smoke OK")
