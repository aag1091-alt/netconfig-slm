#!/usr/bin/env python3
"""Diagnostic audit, Part 2 (board #274): independent re-check of
the synthetic skill-tranche training labels.

Fresh code throughout -- this script imports neither checker.py /
verify_batch.py (conflict_order) nor reconcile.py / verify_batch.py
(requirements_reconciliation).

Conflict-order: labels are re-derived by POINT-PROBE SIMULATION.
For each location, the probe addresses are the network and
broadcast addresses of every prefix in the policy (exact for
laminar CIDR families: two CIDRs overlap iff one's network
address lies in the other, and containment is decided by both
endpoints). Pair geometry, winners, and the contradiction list
are rebuilt from probes and statement order alone. Contrast-group
structure (order-swap / action-flip / prefix-disjoint) is checked
as exact transformations of the base policy.

Requirements-reconciliation: targets are re-derived from
DESIGN_RB.md's table with this script's own state flattener
(schema-walk over the nested state JSON) and its own requirement
expansion, edit construction, and clarify logic (missing field ->
clarify/missing-information; same leaf demanded with two values
-> clarify/contradictory-requirements; otherwise the exact
minimal delta, add_entry edits sorted by path then set edits
sorted by path). Stored targets must match the re-derivation
exactly, and the record's assistant content must equal the
metadata target/label.

Output: audit_diag_skill_summary.json (+ issues list). No data
is modified by this script; corrections, if any are verified,
are applied separately and logged in DIAGNOSTIC_AUDIT.md.
"""
from __future__ import annotations

import ipaddress
import json
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ST = HERE.parent / "skill-tranche"
issues = []


def issue(batch, rid, kind, detail):
    issues.append({"batch": batch, "id": rid, "kind": kind,
                   "detail": detail})


# ==================================================================
# Conflict-order -- point-probe re-derivation
# ==================================================================
def co_label(statements):
    nets = [ipaddress.ip_network(s["prefix"]) for s in statements]
    contradictions = []
    for j in range(len(statements)):
        for i in range(j):
            si, sj = statements[i], statements[j]
            if si["location"] != sj["location"]:
                continue
            ni, nj = nets[i], nets[j]
            overlap = (nj.network_address in ni
                       or ni.network_address in nj)
            if not overlap:
                continue
            if si["action"] == sj["action"]:
                continue
            full = (nj.network_address in ni
                    and nj.broadcast_address in ni)
            contradictions.append({
                "earlier": i + 1, "later": j + 1,
                "winner": si["action"],
                "overlap": "full" if full else "partial"})
    contradictions.sort(key=lambda c: (c["later"], c["earlier"]))
    return {"conflict": bool(contradictions),
            "contradictions": contradictions}


def stmt_key(s):
    return (s["action"], s["location"], s["prefix"])


def audit_conflict_order():
    base = ST / "conflict_order" / "batch1"
    metas, records = {}, {}
    for split in ("train", "dev", "holdout"):
        for line in (base / f"{split}_meta.jsonl").read_text() \
                .splitlines():
            m = json.loads(line)
            metas[m["id"]] = m
        for line in (base / f"{split}.jsonl").read_text() \
                .splitlines():
            r = json.loads(line)
            # id is recoverable from order: records share the
            # meta order within each split file
            records.setdefault(split, []).append(r)
    # map records to metas by split order (files are parallel)
    rec_by_id = {}
    for split in ("train", "dev", "holdout"):
        ms = [m for m in metas.values() if m["split"] == split]
        rs = records[split]
        if len(ms) != len(rs):
            issue("conflict_order", split, "count-mismatch",
                  f"{len(ms)} metas vs {len(rs)} records")
            continue
        for m, r in zip(ms, rs):
            rec_by_id[m["id"]] = r

    n_label_ok = 0
    for rid, m in metas.items():
        mine = co_label(m["statements"])
        if mine != m["label"]:
            issue("conflict_order", rid, "label-mismatch",
                  f"stored {m['label']} vs probe-derived {mine}")
        else:
            n_label_ok += 1
        r = rec_by_id.get(rid)
        if r is not None:
            content = r["messages"][-1]["content"]
            try:
                shown = json.loads(content)
            except json.JSONDecodeError:
                shown = None
            if shown != m["label"]:
                issue("conflict_order", rid, "record-label-drift",
                      "assistant content != meta label")

    # Contrast-group structure.
    groups = defaultdict(dict)
    for m in metas.values():
        groups[m["group"]][m["variant"]] = m
    n_groups_checked = 0
    n_controls = 0
    for gname, variants in groups.items():
        if len(variants) == 1:
            n_controls += 1
            continue
        want = {"base", "order-swap", "action-flip",
                "prefix-disjoint"}
        if set(variants) != want:
            issue("conflict_order", gname, "group-variants",
                  f"variants {sorted(variants)}")
            continue
        n_groups_checked += 1
        b = variants["base"]
        bl = b["label"]
        if not bl["conflict"] or len(bl["contradictions"]) != 1:
            issue("conflict_order", gname, "base-not-single-focus",
                  f"base label {bl}")
            continue
        focus = bl["contradictions"][0]
        ei, li = focus["earlier"] - 1, focus["later"] - 1
        # order-swap: exact exchange of the two focus statements
        sw = variants["order-swap"]
        expect = list(b["statements"])
        expect[ei], expect[li] = expect[li], expect[ei]
        if [stmt_key(s) for s in sw["statements"]] != \
                [stmt_key(s) for s in expect]:
            issue("conflict_order", gname, "swap-not-exact",
                  "order-swap statements != base with focus "
                  "statements exchanged")
        if sorted(stmt_key(s) for s in sw["statements"]) != \
                sorted(stmt_key(s) for s in b["statements"]):
            issue("conflict_order", gname, "swap-multiset",
                  "order-swap changes the statement multiset")
        swl = sw["label"]
        if not swl["conflict"] or len(swl["contradictions"]) != 1 \
                or swl["contradictions"][0]["winner"] == \
                focus["winner"]:
            issue("conflict_order", gname, "swap-winner-not-flipped",
                  f"base winner {focus['winner']} vs swap {swl}")
        # action-flip: exactly one focus statement's action
        # flipped (the generator flips the later focus statement
        # when that clears the conflict, else the earlier -- the
        # CO-4 fan-in case, where flipping the broad later
        # statement would contradict its sibling instead)
        af = variants["action-flip"]
        diffs = [k for k, (x, y) in enumerate(
            zip(b["statements"], af["statements"]))
            if stmt_key(x) != stmt_key(y)]
        if len(diffs) != 1 or diffs[0] not in (ei, li) or \
                af["statements"][diffs[0]]["location"] != \
                b["statements"][diffs[0]]["location"] or \
                af["statements"][diffs[0]]["prefix"] != \
                b["statements"][diffs[0]]["prefix"] or \
                af["statements"][diffs[0]]["action"] == \
                b["statements"][diffs[0]]["action"]:
            issue("conflict_order", gname, "actionflip-not-exact",
                  f"diff positions {diffs}, expected exactly one "
                  f"of [{ei}, {li}] action-only")
        if af["label"]["conflict"] or af["label"]["contradictions"]:
            issue("conflict_order", gname, "actionflip-still-conflict",
                  f"label {af['label']}")
        # prefix-disjoint: exactly the later focus statement's
        # prefix, now disjoint from the earlier focus prefix
        pd = variants["prefix-disjoint"]
        diffs = [k for k, (x, y) in enumerate(
            zip(b["statements"], pd["statements"]))
            if stmt_key(x) != stmt_key(y)]
        ok_pd = diffs == [li] and \
            pd["statements"][li]["action"] == \
            b["statements"][li]["action"] and \
            pd["statements"][li]["location"] == \
            b["statements"][li]["location"]
        if not ok_pd:
            issue("conflict_order", gname, "prefixdisjoint-not-exact",
                  f"diff positions {diffs}, expected [{li}] "
                  "prefix-only")
        else:
            new_net = ipaddress.ip_network(
                pd["statements"][li]["prefix"])
            old_net = ipaddress.ip_network(
                b["statements"][ei]["prefix"])
            if new_net.network_address in old_net or \
                    old_net.network_address in new_net:
                issue("conflict_order", gname,
                      "prefixdisjoint-still-overlaps",
                      f"{new_net} vs {old_net}")
        if pd["label"]["conflict"] or pd["label"]["contradictions"]:
            issue("conflict_order", gname,
                  "prefixdisjoint-still-conflict",
                  f"label {pd['label']}")
    return {"records": len(metas), "labels_reproduced": n_label_ok,
            "contrast_groups_checked": n_groups_checked,
            "control_records": n_controls}


# ==================================================================
# Requirements-reconciliation -- own flattener + expansion
# ==================================================================
KEY_FIELDS = {"interface": None, "configuration-entry": ("vlan-id",),
              "route": ("prefix", "mask"),
              "extended": ("name",), "rule": ("seq",)}
IFACE_LISTS = ("GigabitEthernet", "TenGigabitEthernet")


def key_render(keyvals):
    return ",".join(str(v) for v in keyvals)


def flatten_state(state):
    """Returns (entries, leaves): entries = set of entry paths,
    leaves = dict leaf path -> value. Own schema-walk."""
    entries, leaves = set(), {}

    def walk(node, path, keyfields):
        if isinstance(node, dict):
            for k, v in node.items():
                walk(v, f"{path}/{k}" if path else k,
                     KEY_FIELDS.get(k))
        elif isinstance(node, list):
            if all(not isinstance(x, dict) for x in node):
                leaves[path] = sorted(node)  # leaf-list fact
                return
            for entry in node:
                if keyfields is None:  # interface list: key "name"
                    kv = (entry["name"],)
                else:
                    kv = tuple(entry[f] for f in keyfields)
                epath = f"{path}[{key_render(kv)}]"
                entries.add(epath)
                for k, v in entry.items():
                    if keyfields and k in keyfields:
                        continue
                    if k == "name" and keyfields is None:
                        continue
                    walk(v, f"{epath}/{k}", KEY_FIELDS.get(k))
        else:
            leaves[path] = node

    walk(state, "", None)
    return entries, leaves


def expand_requirement(req):
    """Own expansion per DESIGN_RB's table.
    Returns (entries, assertions, missing) where entries = list of
    (list_path, key dict, entry_path), assertions = LIST of
    (leaf path, value) pairs (a list, not a dict, so that two
    rules demanding different values for the same leaf survive
    to the merge step and register as a contradiction),
    missing = list of leaf paths whose value field is null."""
    f = req["feature"]
    entries, assertions, missing = [], [], []
    if f in ("RB-F1", "RB-F2", "RB-F4"):
        itype, iface = req["itype"], req["interface"]
        lpath = f"interface/{itype}"
        epath = f"{lpath}[{iface}]"
        entries.append((lpath, {"name": iface}, epath))
        if f == "RB-F1":
            fields = [("address", f"{epath}/ip-address"),
                      ("mask", f"{epath}/ip-mask")]
        elif f == "RB-F2":
            fields = [("vlan", f"{epath}/switchport/access-vlan")]
        else:
            fields = [("process", f"{epath}/ospf/process-id"),
                      ("area", f"{epath}/ospf/area")]
        for field, leaf in fields:
            if req.get(field) is None:
                missing.append(leaf)
            else:
                assertions.append((leaf, req[field]))
        if f == "RB-F2" and req.get("vlan") is not None:
            assertions.append((f"{epath}/switchport/mode", "access"))
            v = req["vlan"]
            entries.append(("vlan/configuration-entry",
                            {"vlan-id": v},
                            f"vlan/configuration-entry[{v}]"))
    elif f == "RB-F3":
        lpath = "ip/route"
        epath = f"ip/route[{req['prefix']},{req['mask']}]"
        entries.append((lpath, {"prefix": req["prefix"],
                                "mask": req["mask"]}, epath))
        if req.get("next_hop") is None:
            missing.append(f"{epath}/next-hop")
        else:
            assertions.append((f"{epath}/next-hop", req["next_hop"]))
    elif f == "RB-F5":
        acl = req["acl"]
        lpath = "ip/access-list/extended"
        epath = f"{lpath}[{acl}]"
        entries.append((lpath, {"name": acl}, epath))
        for rule in req["rules"]:
            rpath = f"{epath}/rule"
            rep = f"{rpath}[{rule['seq']}]"
            entries.append((rpath, {"seq": rule["seq"]}, rep))
            for field in ("action", "source", "destination"):
                leaf = f"{rep}/{field}"
                if rule.get(field) is None:
                    missing.append(leaf)
                else:
                    assertions.append((leaf, rule[field]))
    elif f == "RB-F6":
        for field, leaf in (("ntp", "ntp/servers"),
                            ("dns", "ip/name-servers")):
            if field in req:
                if req[field] is None:
                    missing.append(leaf)
                else:
                    assertions.append((leaf, sorted(req[field])))
    return entries, assertions, missing


def derive_target(state, requirements):
    entries_s, leaves_s = flatten_state(state)
    req_entries, assertions, missing = [], {}, []
    contradictions = set()
    for req in requirements:
        e, a, m = expand_requirement(req)
        req_entries += e
        missing += m
        for path, val in a:
            if path in assertions and assertions[path] != val:
                contradictions.add(path)
            assertions[path] = val
    if missing:
        return {"outcome": "clarify",
                "reason": "missing-information",
                "detail": missing[0]}, \
            {"missing": missing, "contradictions":
             sorted(contradictions)}
    if contradictions:
        return {"outcome": "clarify",
                "reason": "contradictory-requirements",
                "detail": sorted(contradictions)[0]}, \
            {"missing": [], "contradictions":
             sorted(contradictions)}
    edits = []
    seen_entries = set()
    for lpath, key, epath in req_entries:
        if epath not in entries_s and epath not in seen_entries:
            seen_entries.add(epath)
            edits.append({"op": "add_entry", "path": lpath,
                          "key": key, "new": dict(key)})
    adds = sorted(edits, key=lambda e: e["path"])
    sets = []
    for path, val in assertions.items():
        cur = leaves_s.get(path)
        if path in ("ntp/servers", "ip/name-servers"):
            if cur is None or sorted(cur) != sorted(val):
                sets.append({"op": "set", "path": path,
                             "new": val})
        elif cur != val:
            sets.append({"op": "set", "path": path, "new": val})
    sets.sort(key=lambda e: e["path"])
    all_edits = adds + sets
    if not all_edits:
        return {"outcome": "no-op", "edits": []}, {}
    return {"outcome": "delta", "edits": all_edits}, {}


def audit_reconciliation():
    base = ST / "requirements_reconciliation" / "batch1"
    metas, rec_by_id = {}, {}
    for split in ("train", "dev", "holdout"):
        ms = [json.loads(l) for l in
              (base / f"{split}_meta.jsonl").read_text()
              .splitlines()]
        rs = [json.loads(l) for l in
              (base / f"{split}.jsonl").read_text().splitlines()]
        if len(ms) != len(rs):
            issue("requirements_reconciliation", split,
                  "count-mismatch", f"{len(ms)} vs {len(rs)}")
        for m, r in zip(ms, rs):
            metas[m["id"]] = m
            rec_by_id[m["id"]] = r
    n_ok = 0
    outcome_counts = Counter()
    multi_missing = multi_contra = 0
    for rid, m in metas.items():
        mine, extra = derive_target(m["state"], m["requirements"])
        stored = m["target"]
        outcome_counts[stored["outcome"]] += 1
        if extra.get("missing") and len(extra["missing"]) > 1:
            multi_missing += 1
        if len(extra.get("contradictions", [])) > 1:
            multi_contra += 1
        if mine["outcome"] != stored["outcome"]:
            issue("requirements_reconciliation", rid,
                  "outcome-mismatch",
                  f"stored {stored['outcome']} vs derived "
                  f"{mine['outcome']} (extra {extra})")
            continue
        if mine["outcome"] == "clarify":
            if mine["reason"] != stored["reason"]:
                issue("requirements_reconciliation", rid,
                      "clarify-reason-mismatch",
                      f"stored {stored['reason']} vs derived "
                      f"{mine['reason']}")
                continue
            if mine["detail"] != stored["detail"]:
                issue("requirements_reconciliation", rid,
                      "clarify-detail-mismatch",
                      f"stored detail {stored['detail']} vs "
                      f"derived {mine['detail']} (all candidates "
                      f"{extra})")
                continue
        elif mine != stored:
            issue("requirements_reconciliation", rid,
                  "delta-mismatch",
                  f"stored {json.dumps(stored)[:300]} vs derived "
                  f"{json.dumps(mine)[:300]}")
            continue
        n_ok += 1
        r = rec_by_id.get(rid)
        if r is not None:
            try:
                shown = json.loads(r["messages"][-1]["content"])
            except json.JSONDecodeError:
                shown = None
            if shown != stored:
                issue("requirements_reconciliation", rid,
                      "record-target-drift",
                      "assistant content != meta target")
    return {"records": len(metas), "targets_reproduced": n_ok,
            "outcomes": dict(outcome_counts),
            "cases_with_multiple_missing_fields": multi_missing,
            "cases_with_multiple_contradicted_leaves": multi_contra}


def main():
    co = audit_conflict_order()
    rb = audit_reconciliation()
    summary = {"conflict_order": co,
               "requirements_reconciliation": rb,
               "issues": issues}
    (HERE / "audit_diag_skill_summary.json").write_text(
        json.dumps(summary, indent=1) + "\n")
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    raise SystemExit(main())
