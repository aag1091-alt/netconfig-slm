#!/usr/bin/env python3
"""Checker 1 — the conflict-order labeler.

Implements the semantics in ../DESIGN.md directly with
ipaddress interval algebra. This is the only component allowed
to assign labels during generation.

A statement is a dict {"action": "allow"|"forbid",
"location": str, "prefix": "a.b.c.d/n"}. A policy is an
ordered list of statements, evaluated first-match.

label(policy) -> {"conflict": bool, "contradictions":
  [{"earlier": i, "later": j, "winner": action_i,
    "overlap": "full"|"partial"}, ...]}
with 1-based indices and pairs sorted by (later, earlier).
"""
from __future__ import annotations

import ipaddress


def label(policy: list[dict]) -> dict:
    nets = [ipaddress.ip_network(s["prefix"]) for s in policy]
    contradictions = []
    for i in range(len(policy)):
        for j in range(i + 1, len(policy)):
            if policy[i]["location"] != policy[j]["location"]:
                continue
            if policy[i]["action"] == policy[j]["action"]:
                continue
            if not nets[i].overlaps(nets[j]):
                continue
            overlap = "full" if nets[j].subnet_of(nets[i]) else "partial"
            contradictions.append({
                "earlier": i + 1,
                "later": j + 1,
                "winner": policy[i]["action"],
                "overlap": overlap,
            })
    contradictions.sort(key=lambda c: (c["later"], c["earlier"]))
    return {"conflict": bool(contradictions),
            "contradictions": contradictions}


def label_json(policy: list[dict]) -> str:
    import json
    return json.dumps(label(policy), separators=(", ", ": "))


if __name__ == "__main__":
    # Smoke checks against hand-computed cases.
    p = [{"action": "forbid", "location": "x", "prefix": "10.0.0.0/24"},
         {"action": "allow", "location": "x", "prefix": "10.0.0.0/24"}]
    assert label(p) == {"conflict": True, "contradictions": [
        {"earlier": 1, "later": 2, "winner": "forbid",
         "overlap": "full"}]}, label(p)
    p2 = [{"action": "allow", "location": "x", "prefix": "10.0.0.0/24"},
          {"action": "forbid", "location": "x", "prefix": "10.0.0.0/23"}]
    assert label(p2)["contradictions"][0]["overlap"] == "partial"
    p3 = [{"action": "allow", "location": "x", "prefix": "10.0.0.0/24"},
          {"action": "allow", "location": "x", "prefix": "10.0.0.0/24"}]
    assert label(p3) == {"conflict": False, "contradictions": []}
    print("checker smoke OK")
