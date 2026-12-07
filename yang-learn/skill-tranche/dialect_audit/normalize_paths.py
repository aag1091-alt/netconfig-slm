#!/usr/bin/env python3
"""Deterministic path normalizer for the dialect audit (#283).

Fresh code, written for this audit. It translates an emitted
edit path from the checkpoints' native path forms into the
requirements-reconciliation task dialect (DESIGN_RB.md) using
ONLY path-local, provably equivalent rewrites:

  N1  Root-prefix drop. The corpus dialects prefix every path
      with the IOS-XE root container (`/native/...`); the
      reconcile state tree is exactly the subtree under that
      container, and every gold path is written relative to
      it. Dropping a leading `native` segment (and the empty
      segment from a leading `/`) changes only the origin of
      the path, no node is renamed or chosen.
  N2  Segment-list join. The v98 typed-edit dialect writes a
      path as a list of segment strings (`["/", "/ip", ...]`,
      or a single-element list holding a whole path string).
      Concatenating the elements yields the same path as a
      string; purely representational.
  N3  Bare key-segment folding. In the source forms a list
      entry's key value sometimes appears as a bare path
      segment directly after the list node
      (`.../extended/guest-acl/rule`). In the task dialect a
      bare segment after a list node has no other possible
      denotation: the entry's child names are fixed by the
      schema (below), so a segment that is NOT one of those
      child names can only be the key value, and folding it
      into a bracket selector (`extended[guest-acl]`) is a
      change of notation for a value already present in the
      path. If the following segment IS a child name of the
      entry, the key is simply absent -> UNRESOLVED (N3 never
      guesses which entry was meant).
  N5  Named-key selector -> positional selector. A bracket
      written `GigabitEthernet[name=1/0/25]` names the key
      field and its value explicitly; the task dialect writes
      the same selector positionally (`[1/0/25]`) using the
      list's key order (KEYMAP). Rewriting is mechanical iff
      the named fields are exactly the list's key fields;
      values are copied verbatim, never altered.

Everything else is NOT normalized:

  * A list segment with no selector and no foldable key
    segment after it is UNRESOLVED: the key is absent from
    the path. The normalizer never looks the key up in the
    state S, in the requirements R, in a sibling edit's
    `key` field, or in the gold target -- any of those would
    be inference, not translation.
  * A `set` whose path does not end at a leaf, an
    `add_entry` whose path does not end at its list node, an
    unknown segment, an unknown op, a missing `new` value,
    or an `add_entry` key dict whose fields are not exactly
    the list's key fields: UNRESOLVED.
  * A fat `add_entry` payload (`new` carrying non-key leaf
    values) is NOT decomposed into add+set edits: that is an
    edit-structure transformation, not a path normalization.
    The path is normalized, the payload is passed through
    untouched (checker 2's applier creates entries from
    `key` only, exactly as it does for gold edits), and the
    case is flagged `fat_new` so the audit can report
    separately that its content was stated in the payload
    rather than in set edits.

The schema (node children, list keys) is the task dialect's
own, from DESIGN_RB.md's list/key table and state model; the
KEYMAP below is identical to checker 2's (verify_batch.py).
"""
from __future__ import annotations

import re

KEYMAP = {"GigabitEthernet": ["name"], "TenGigabitEthernet": ["name"],
          "configuration-entry": ["vlan-id"], "route": ["prefix", "mask"],
          "extended": ["name"], "rule": ["seq"]}

# node -> {child name: kind}; kind is "leaf", "keyleaf",
# "list", or "node:<child node id>".
NODES = {
    "root": {"interface": "node:interface", "vlan": "node:vlan",
             "ip": "node:ip", "ntp": "node:ntp"},
    "interface": {"GigabitEthernet": "list",
                  "TenGigabitEthernet": "list"},
    "iface_entry": {"name": "keyleaf", "ip-address": "leaf",
                    "ip-mask": "leaf", "switchport": "node:switchport",
                    "ospf": "node:ospf"},
    "switchport": {"mode": "leaf", "access-vlan": "leaf"},
    "ospf": {"process-id": "leaf", "area": "leaf"},
    "vlan": {"configuration-entry": "list"},
    "vlan_entry": {"vlan-id": "keyleaf"},
    "ip": {"route": "list", "access-list": "node:access-list",
           "name-servers": "leaf"},
    "route_entry": {"prefix": "keyleaf", "mask": "keyleaf",
                    "next-hop": "leaf"},
    "access-list": {"extended": "list"},
    "extended_entry": {"name": "keyleaf", "rule": "list"},
    "rule_entry": {"seq": "keyleaf", "action": "leaf",
                   "source": "leaf", "destination": "leaf"},
    "ntp": {"servers": "leaf"},
}
LIST_ENTRY = {"GigabitEthernet": "iface_entry",
              "TenGigabitEthernet": "iface_entry",
              "configuration-entry": "vlan_entry",
              "route": "route_entry",
              "extended": "extended_entry",
              "rule": "rule_entry"}


class Unresolved(Exception):
    """The path cannot be translated without inference."""


def split_segments(path: str) -> list[str]:
    """Bracket-aware split on '/' (selectors may contain '/')."""
    segs, depth, cur = [], 0, ""
    for ch in path:
        if ch == "[":
            depth += 1
        elif ch == "]":
            depth -= 1
        if ch == "/" and depth == 0:
            segs.append(cur)
            cur = ""
        else:
            cur += ch
    segs.append(cur)
    return segs


_SEG_RE = re.compile(r"^([^\[\]/]+)(?:\[(.*)\])?$")


def parse_segment(seg: str):
    m = _SEG_RE.match(seg)
    if not m:
        raise Unresolved(f"segment {seg!r} is not a name or name[selector]")
    return m.group(1), m.group(2)


def normalize_selector(list_name: str, raw: str, rules: set) -> str:
    """Bracket content -> positional form (N5). Values verbatim."""
    fields = KEYMAP[list_name]
    if "=" in raw:
        parts, depth, cur = [], 0, ""
        for ch in raw:
            if ch == "[":
                depth += 1
            elif ch == "]":
                depth -= 1
            if ch == "," and depth == 0:
                parts.append(cur)
                cur = ""
            else:
                cur += ch
        parts.append(cur)
        named = {}
        for p in parts:
            if "=" not in p:
                raise Unresolved(
                    f"selector [{raw}] mixes named and positional keys")
            f, v = p.split("=", 1)
            if f in named:
                raise Unresolved(f"selector [{raw}] repeats field {f}")
            named[f] = v
        if set(named) != set(fields):
            raise Unresolved(
                f"named selector fields {sorted(named)} != key fields "
                f"{fields} for list {list_name}")
        rules.add("N5")
        return ",".join(named[f] for f in fields)
    parts = raw.split(",")
    if len(parts) != len(fields):
        raise Unresolved(
            f"selector [{raw}] has {len(parts)} values, list "
            f"{list_name} takes {len(fields)} keys")
    return raw


def normalize_path(raw_path, op: str):
    """Returns (normalized_path, rules_used). Raises Unresolved."""
    rules: set = set()
    if isinstance(raw_path, list):
        if not all(isinstance(x, str) for x in raw_path):
            raise Unresolved("path is a list with non-string elements")
        joined = "".join(raw_path)
        rules.add("N2")
    elif isinstance(raw_path, str):
        joined = raw_path
    else:
        raise Unresolved(f"path is {type(raw_path).__name__}, "
                         "not a string or segment list")
    segs = [s for s in split_segments(joined) if s != ""]
    if segs and segs[0] == "native":
        segs = segs[1:]
        rules.add("N1")
    if not segs:
        raise Unresolved("path is empty after prefix removal")

    node = "root"
    pending = None  # bare list node awaiting its key segment
    out: list[str] = []
    for i, seg in enumerate(segs):
        last = i == len(segs) - 1
        if pending is not None:
            # This segment must be the pending list's key value (N3).
            entry_children = NODES[LIST_ENTRY[pending]]
            name, sel = parse_segment(seg)
            if sel is not None or name in entry_children:
                raise Unresolved(
                    f"key selector for list '{pending}' is absent "
                    f"(next segment {seg!r} is an entry child, not "
                    "a key value)")
            parts = name.split(",")
            if len(parts) != len(KEYMAP[pending]):
                raise Unresolved(
                    f"bare segment {name!r} cannot supply the "
                    f"{len(KEYMAP[pending])} keys of list '{pending}'")
            out.append(f"{pending}[{','.join(parts)}]")
            rules.add("N3")
            node = LIST_ENTRY[pending]
            pending = None
            # fall through: the folded segment is fully consumed
            continue
        name, sel = parse_segment(seg)
        children = NODES[node]
        if name not in children:
            raise Unresolved(
                f"segment {name!r} is not a child of node '{node}'")
        kind = children[name]
        if kind == "list":
            if sel is not None:
                out.append(
                    f"{name}[{normalize_selector(name, sel, rules)}]")
                node = LIST_ENTRY[name]
            else:
                pending = name
        elif kind.startswith("node:"):
            if sel is not None:
                raise Unresolved(
                    f"container segment {name!r} carries a selector")
            out.append(name)
            node = kind.split(":", 1)[1]
        else:  # leaf / keyleaf
            if sel is not None:
                raise Unresolved(
                    f"leaf segment {name!r} carries a selector")
            if not last:
                raise Unresolved(
                    f"path continues past leaf {name!r}")
            out.append(name)
            node = "LEAF"
    if pending is not None:
        if op != "add_entry":
            raise Unresolved(
                f"path ends at list '{pending}' with no key selector")
        out.append(pending)
    if op == "set" and node != "LEAF":
        raise Unresolved("set path does not end at a leaf")
    if op == "add_entry" and pending is None:
        raise Unresolved("add_entry path does not end at a list node")
    return "/".join(out), rules


def normalize_edit(edit):
    """Returns (normalized_edit, rules_used, fat_new_fields).

    Raises Unresolved. Only the path is rewritten; `key` and
    `new` are copied verbatim (fat payloads are flagged, not
    decomposed)."""
    if not isinstance(edit, dict):
        raise Unresolved("edit is not an object")
    op = edit.get("op")
    if op not in ("set", "add_entry"):
        raise Unresolved(f"op {op!r} is not in the task dialect")
    if "path" not in edit:
        raise Unresolved("edit has no path")
    npath, rules = normalize_path(edit["path"], op)
    out = dict(edit)
    out["path"] = npath
    fat: list[str] = []
    if op == "set":
        if "new" not in edit:
            raise Unresolved("set edit has no 'new' value")
    else:  # add_entry
        last_list = npath.rsplit("/", 1)[-1]
        fields = KEYMAP[last_list]
        key = edit.get("key")
        if not isinstance(key, dict) or set(key) != set(fields):
            raise Unresolved(
                f"add_entry key fields "
                f"{sorted(key) if isinstance(key, dict) else key!r} "
                f"!= key fields {fields} of list '{last_list}'")
        new = edit.get("new")
        if new is not None:
            if not isinstance(new, dict):
                raise Unresolved("add_entry 'new' is not an object")
            for f in fields:
                if f in new and new[f] != key[f]:
                    raise Unresolved(
                        f"add_entry 'new' contradicts 'key' on {f}")
            fat = sorted(set(new) - set(fields))
    return out, rules, fat
