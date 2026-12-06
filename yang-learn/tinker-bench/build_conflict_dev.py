#!/usr/bin/env python3
"""Build the synthetic conflict-detection DEV set (board #264
follow-up, Workstream 2).

Purpose: diagnose whether the candidate checkpoint's NetConfEval
conflict collapse is a format habit or a decision change, on cases
that owe nothing to the benchmark. These cases are generated from
policy semantics by this script — fresh invented locations, fresh
prefix ranges, this script's own statement templates, a seeded
RNG, and a deterministic ground-truth builder. They are NOT
derived from NetConfEval items and NOT paraphrases of them (the
companion overlap_devconf.py quantifies the distance). They are
evaluation-only dev cases — never training data.

Task format mirrors the benchmark's single-turn adaptation so the
diagnosis is about the conflict task, not a new prompt shape:
system = the same task instruction the benchmark inputs carry
(read verbatim from nce_conf_input.jsonl), user = the requirement
statements. Ground truth follows the benchmark's semantics: a
conflict exists iff the same (location, prefix) pair is both
allowed and forbidden; the expected spec retains the positive
statement of a contradicted pair.

120 cases (seed 20261206): 60 conflict (30 allow-then-forbid,
30 forbid-then-allow) and 60 consistent.

Outputs: devconf_input.jsonl (sampler input),
devconf_truth.jsonl (conflict_exist + expected spec + meta).
"""
from __future__ import annotations

import json
import random
from pathlib import Path

HERE = Path(__file__).resolve().parent
SEED = 20261206
N_CASES = 120

# Invented site names — none is a real NetConfEval location
# (overlap_devconf.py verifies disjointness against the sets).
LOCATIONS = [
    "alderpoint", "bexhill", "corvane", "dunmore", "elwick",
    "falmar", "glenross", "havensbrook", "kestrelford", "larkspur",
    "millhaven", "norbury", "ostenfeld", "pemberton", "quillrock",
    "ravenscar", "stonebridge", "tarnmoor", "umberton", "westvale",
]
# Fresh prefix ranges (NetConfEval uses 100.0.x.0/24).
PREFIXES = ([f"172.30.{i}.0/24" for i in range(0, 40)]
            + [f"10.214.{i}.0/24" for i in range(0, 40)])

REACH_POS = [
    "{l} can reach {p}.",
    "{l} is able to reach the subnet {p}.",
    "Connectivity from {l} to {p} must be provided.",
    "{l} should have a route to {p}.",
    "Packets originating at {l} must be able to reach {p}.",
]
REACH_NEG = [
    "{l} cannot reach {p}.",
    "{l} must not be able to reach {p}.",
    "Traffic from {l} toward {p} has to be blocked.",
    "{l} is not permitted to reach {p}.",
    "No connectivity is allowed from {l} to {p}.",
]
WAYPOINT = [
    "Traffic from {l} to {p} must pass through {w}.",
    "On the path from {l} to {p}, traffic must traverse {w}.",
    "Packets traveling from {l} to {p} must go via {w}.",
]
LOADBAL = [
    "Traffic from {l} to {p} must be load-balanced across {n} paths.",
    "There must be {n} equal paths for traffic from {l} to {p}.",
    "The {l} to {p} flow must be split over {n} paths.",
]


def build_case(rng: random.Random, idx: int, want_conflict: bool,
               conflict_type: str | None) -> dict:
    locs = rng.sample(LOCATIONS, rng.randint(3, 5))
    prefs = rng.sample(PREFIXES, rng.randint(2, 4))
    pairs = [(l, p) for l in locs for p in prefs]
    rng.shuffle(pairs)
    n_pos = rng.randint(2, min(5, len(pairs)))
    positives = pairs[:n_pos]
    rest = pairs[n_pos:]
    forbids = rest[:rng.randint(0, min(3, len(rest)))]

    reach: dict[str, list[str]] = {}
    for l, p in positives:
        reach.setdefault(l, []).append(p)
    waypoint: dict[str, list[str]] = {}
    for l, p in rng.sample(positives,
                           rng.randint(0, min(2, len(positives)))):
        others = [x for x in locs if x != l]
        ws = rng.sample(others, rng.randint(1, min(2, len(others))))
        waypoint[f"({l},{p})"] = ws
    loadbal: dict[str, int] = {}
    for l, p in rng.sample(positives,
                           rng.randint(0, min(2, len(positives)))):
        loadbal[f"({l},{p})"] = rng.choice([2, 3, 4])

    statements: list[str] = []
    for l, p in positives:
        statements.append(rng.choice(REACH_POS).format(l=l, p=p))
    for l, p in forbids:
        statements.append(rng.choice(REACH_NEG).format(l=l, p=p))
    for key, ws in waypoint.items():
        l, p = key[1:-1].split(",", 1)
        statements.append(rng.choice(WAYPOINT).format(
            l=l, p=p, w=" and ".join(ws)))
    for key, n in loadbal.items():
        l, p = key[1:-1].split(",", 1)
        statements.append(rng.choice(LOADBAL).format(l=l, p=p, n=n))

    conflict_exist = False
    if want_conflict:
        conflict_exist = True
        if conflict_type == "allow_then_forbid":
            l, p = rng.choice(positives)
            statements.append(rng.choice(REACH_NEG).format(l=l, p=p))
        else:  # forbid_then_allow: contradict an existing forbid,
            # or plant a fresh forbid+allow pair
            if forbids:
                l, p = rng.choice(forbids)
            else:
                l, p = rng.choice(rest)
                statements.append(rng.choice(REACH_NEG).format(
                    l=l, p=p))
            statements.append(rng.choice(REACH_POS).format(l=l, p=p))
            if p not in reach.get(l, []):
                reach.setdefault(l, []).append(p)

    rng.shuffle(statements)
    expected = {
        "reachability": {l: sorted(ps) for l, ps in
                         sorted(reach.items())},
        "waypoint": waypoint,
        "loadbalancing": loadbal,
    }
    return {
        "id": f"devconf-{idx}",
        "prompt": "\n".join(statements),
        "conflict_exist": conflict_exist,
        "conflict_type": conflict_type if want_conflict else None,
        "expected": expected,
        "n_statements": len(statements),
        "locations": locs,
        "prefixes": prefs,
    }


def main() -> int:
    rng = random.Random(SEED)
    system = None
    for line in (HERE / "nce_conf_input.jsonl").read_text() \
            .splitlines():
        if line.strip():
            system = json.loads(line)["system"]
            break
    cases = []
    for i in range(N_CASES):
        if i < 30:
            cases.append(build_case(rng, i, True,
                                    "allow_then_forbid"))
        elif i < 60:
            cases.append(build_case(rng, i, True,
                                    "forbid_then_allow"))
        else:
            cases.append(build_case(rng, i, False, None))
    with (HERE / "devconf_input.jsonl").open("w") as fh:
        for c in cases:
            fh.write(json.dumps({
                "id": c["id"], "family": "conf", "system": system,
                "prompt": c["prompt"]}) + "\n")
    with (HERE / "devconf_truth.jsonl").open("w") as fh:
        for c in cases:
            fh.write(json.dumps({
                "id": c["id"],
                "conflict_exist": c["conflict_exist"],
                "conflict_type": c["conflict_type"],
                "expected": c["expected"],
                "n_statements": c["n_statements"],
                "prompt": c["prompt"]}) + "\n")
    n_conf = sum(1 for c in cases if c["conflict_exist"])
    print(f"wrote {len(cases)} dev cases "
          f"({n_conf} conflict / {len(cases) - n_conf} consistent) "
          f"-> devconf_input.jsonl, devconf_truth.jsonl")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
