#!/usr/bin/env python3
"""Checker 2 — independent verification of batch1.

Shares no logic with checker.py beyond CIDR parsing. For every
record it:

1. Parses the rendered English back into formal statements
   with strict per-template regexes and requires an exact
   match with the metadata's formal policy (text fidelity).
2. Recomputes the label by ATOMIZATION: per location, split
   the union of prefixes at every boundary, evaluate each
   atom by scanning the statement list in order, and derive
   contradiction pairs / winners / full-vs-partial geometry
   from atom coverage. The recomputation is done from BOTH
   the metadata policy and the parsed-back policy.
3. Requires stored label == recomputed label == the record's
   assistant content.
4. Checks split discipline against ../reservation.json
   (locations, prefix blocks, rule family, templates).
5. Checks contrast-group structure from the metadata alone:
   base/order-swap share a statement multiset and flip the
   winner; action-flip changes exactly one action;
   prefix-disjoint changes exactly one prefix; toggles are
   conflict-free.

Writes VERIFY_REPORT.json; exits non-zero on any failure.
"""
from __future__ import annotations

import ipaddress
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
RES = json.loads((HERE.parent / "reservation.json").read_text())
SKILL = RES["skills"]["conflict_order"]
BATCH = HERE / "batch1"

# ---------------------------------------------------------------- parse-back
PATTERNS = {
    ("ST-A", "allow"): re.compile(
        r"^Allow traffic from (\S+) to (\S+)\.$"),
    ("ST-A", "forbid"): re.compile(
        r"^Forbid traffic from (\S+) to (\S+)\.$"),
    ("ST-B", "allow"): re.compile(
        r"^Traffic from (\S+) destined for (\S+) is permitted\.$"),
    ("ST-B", "forbid"): re.compile(
        r"^Traffic from (\S+) destined for (\S+) is denied\.$"),
    ("ST-C", "allow"): re.compile(
        r"^(\S+) may send traffic to (\S+)\.$"),
    ("ST-C", "forbid"): re.compile(
        r"^(\S+) must not send traffic to (\S+)\.$"),
    ("ST-D", "allow"): re.compile(
        r"^Permit packets sourced from (\S+) whose destination "
        r"lies in (\S+)\.$"),
    ("ST-D", "forbid"): re.compile(
        r"^Drop packets sourced from (\S+) whose destination "
        r"lies in (\S+)\.$"),
}


def parse_line(text: str, fam: str):
    for action in ("allow", "forbid"):
        m = PATTERNS[(fam, action)].match(text)
        if m:
            loc, prefix = m.group(1), m.group(2)
            if fam == "ST-C":
                loc = loc.lower()
            return {"action": action, "location": loc,
                    "prefix": prefix}
    return None


# ---------------------------------------------------------------- atomization
def label_by_atoms(policy: list[dict]) -> dict:
    """Independent label derivation. For each location, cut the
    union of its prefixes at every prefix boundary into atoms;
    a pair (i, j) contradicts iff some atom is covered by both;
    overlap is full iff every atom of prefix_j is covered by
    prefix_i."""
    by_loc: dict[str, list[int]] = defaultdict(list)
    for idx, s in enumerate(policy):
        by_loc[s["location"]].append(idx)
    pairs: dict[tuple[int, int], dict] = {}
    for loc, idxs in by_loc.items():
        nets = {i: ipaddress.ip_network(policy[i]["prefix"])
                for i in idxs}
        points = sorted({
            p for net in nets.values()
            for p in (int(net.network_address),
                      int(net.broadcast_address) + 1)})
        atoms = list(zip(points, points[1:]))
        cover = {i: set() for i in idxs}   # stmt -> atom indices
        for ai, (lo, _hi) in enumerate(atoms):
            addr = ipaddress.ip_address(lo)
            for i in idxs:
                if addr in nets[i]:
                    cover[i].add(ai)
        for a in idxs:
            for b in idxs:
                if a >= b:
                    continue
                if policy[a]["action"] == policy[b]["action"]:
                    continue
                shared = cover[a] & cover[b]
                if not shared:
                    continue
                full = cover[b] <= cover[a]
                pairs[(a, b)] = {
                    "earlier": a + 1, "later": b + 1,
                    "winner": policy[a]["action"],
                    "overlap": "full" if full else "partial"}
    contradictions = sorted(pairs.values(),
                            key=lambda c: (c["later"], c["earlier"]))
    return {"conflict": bool(contradictions),
            "contradictions": contradictions}


# ---------------------------------------------------------------- checks
def triples(policy):
    return [(s["action"], s["location"], s["prefix"]) for s in policy]


def check_group(metas):
    """Contrast-group structural checks from metadata alone."""
    problems = []
    by_group: dict[str, dict[str, dict]] = defaultdict(dict)
    for m in metas:
        if m["variant"] != "control":
            by_group[m["group"]][m["variant"]] = m
    for gid, vs in by_group.items():
        if set(vs) != {"base", "order-swap", "action-flip",
                       "prefix-disjoint"}:
            problems.append(f"{gid}: variants {sorted(vs)}")
            continue
        base, swap = vs["base"], vs["order-swap"]
        if sorted(triples(base["statements"])) != \
                sorted(triples(swap["statements"])):
            problems.append(f"{gid}: swap changed the statement set")
        bl, sl = base["label"], swap["label"]
        if not (bl["conflict"] and sl["conflict"]):
            problems.append(f"{gid}: base/swap not both conflict")
        elif len(bl["contradictions"]) == 1 and \
                len(sl["contradictions"]) == 1:
            if bl["contradictions"][0]["winner"] == \
                    sl["contradictions"][0]["winner"]:
                problems.append(f"{gid}: swap did not flip winner")
        for name in ("action-flip", "prefix-disjoint"):
            v = vs[name]
            if v["label"]["conflict"]:
                problems.append(f"{gid}: {name} still conflict")
            diffs = [(x, y) for x, y in zip(triples(base["statements"]),
                                            triples(v["statements"]))
                     if x != y]
            if len(diffs) != 1:
                problems.append(
                    f"{gid}: {name} differs in {len(diffs)} statements")
            elif name == "action-flip" and \
                    diffs[0][0][1:] != diffs[0][1][1:]:
                problems.append(f"{gid}: action-flip changed more "
                                "than the action")
            elif name == "prefix-disjoint" and \
                    diffs[0][0][:2] != diffs[0][1][:2]:
                problems.append(f"{gid}: prefix-disjoint changed "
                                "more than the prefix")
    return problems


def main() -> int:
    report = {"splits": {}, "group_problems": [], "failures": []}
    all_metas = []
    for split in ("train", "dev", "holdout"):
        records = [json.loads(l) for l in
                   (BATCH / f"{split}.jsonl").read_text().splitlines()
                   if l.strip()]
        metas = [json.loads(l) for l in
                 (BATCH / f"{split}_meta.jsonl").read_text().splitlines()
                 if l.strip()]
        assert len(records) == len(metas)
        loc_pool = set(SKILL["locations"][split])
        blocks = [ipaddress.ip_network(b)
                  for b in SKILL["prefix_blocks"][split]]
        fam_split = SKILL["rule_families"]
        tmpl_pool = set(SKILL["statement_template_families"][split])
        n_fail = 0
        for rec, meta in zip(records, metas):
            rid = meta["id"]
            errs = []
            # split discipline
            if fam_split[meta["family"]]["split"] not in (
                    split, "all-splits-controls"):
                errs.append("family not allowed for split")
            for s in meta["statements"]:
                if s["location"] not in loc_pool:
                    errs.append(f"location {s['location']} not in pool")
                net = ipaddress.ip_network(s["prefix"])
                if not any(net.subnet_of(b) for b in blocks):
                    errs.append(f"prefix {s['prefix']} outside blocks")
            if not set(meta["templates"]) <= tmpl_pool:
                errs.append("template outside split pool")
            if meta["instruction"] != \
                    SKILL["instruction_template_families"][split][0]:
                errs.append("wrong instruction family")
            # parse-back
            user = rec["messages"][0]["content"]
            lines = re.findall(r"(?m)^\d+\.\s+(.*)$", user)
            if len(lines) != len(meta["statements"]):
                errs.append(f"{len(lines)} rendered lines vs "
                            f"{len(meta['statements'])} statements")
                parsed = None
            else:
                parsed = [parse_line(t, fam) for t, fam in
                          zip(lines, meta["templates"])]
                if any(p is None for p in parsed):
                    errs.append("a rendered line failed to parse")
                elif parsed != meta["statements"]:
                    errs.append("parsed-back policy != formal policy")
            # label recomputation, two sources
            lab_meta = label_by_atoms(meta["statements"])
            if lab_meta != meta["label"]:
                errs.append("label != atomization(formal)")
            if parsed is not None and all(parsed):
                if label_by_atoms(parsed) != meta["label"]:
                    errs.append("label != atomization(parsed)")
            stored = json.loads(rec["messages"][1]["content"])
            if stored != meta["label"]:
                errs.append("record label != metadata label")
            if errs:
                n_fail += 1
                report["failures"].append({"id": rid, "errors": errs})
        report["splits"][split] = {"records": len(records),
                                   "failures": n_fail}
        all_metas.extend(metas)
        print(f"{split}: {len(records)} records, {n_fail} failures")
    gp = check_group(all_metas)
    report["group_problems"] = gp
    print(f"group problems: {len(gp)}")
    for p in gp[:10]:
        print(" ", p)
    out = HERE / "batch1" / "VERIFY_REPORT.json"
    out.write_text(json.dumps(report, indent=1) + "\n")
    print(f"wrote {out}")
    bad = gp or report["failures"]
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
