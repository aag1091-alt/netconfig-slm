#!/usr/bin/env python3
"""Generate batch1 of the skill-tranche conflict-order data.

Reads ../reservation.json and refuses any (family, split)
combination it does not allow. Formal policies are built from
policy semantics with invented entities; labels come only from
checker.py (checker 1); English is rendered last from the
split's template families. Matched contrast groups: base,
order-swap, action-flip, prefix-disjoint (see ../DESIGN.md).

Outputs (batch1/): {train,dev,holdout}.jsonl in the chat
format of the trained snapshots, plus {split}_meta.jsonl
sidecars carrying the formal policy and label for audit and
independent verification.
"""
from __future__ import annotations

import copy
import ipaddress
import json
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
RES = json.loads((HERE.parent / "reservation.json").read_text())
SKILL = RES["skills"]["conflict_order"]
OUT = HERE / "batch1"
SEED = 20261207

sys.path.insert(0, str(HERE))
from checker import label  # noqa: E402

# ---------------------------------------------------------------- templates
STMT = {
    "ST-A": {
        "allow": "Allow traffic from {loc} to {prefix}.",
        "forbid": "Forbid traffic from {loc} to {prefix}."},
    "ST-B": {
        "allow": "Traffic from {loc} destined for {prefix} is permitted.",
        "forbid": "Traffic from {loc} destined for {prefix} is denied."},
    "ST-C": {
        "allow": "{Loc} may send traffic to {prefix}.",
        "forbid": "{Loc} must not send traffic to {prefix}."},
    "ST-D": {
        "allow": "Permit packets sourced from {loc} whose destination "
                 "lies in {prefix}.",
        "forbid": "Drop packets sourced from {loc} whose destination "
                  "lies in {prefix}."},
}

INSTR = {
    "SI-A": (
        "You are given network requirements as a numbered list. "
        "The requirements are applied in order: for any traffic, "
        "the first requirement in the list that covers it is the "
        "one that takes effect, and later requirements never "
        "override an earlier one. A later requirement is "
        "contradicted when an earlier requirement with the "
        "opposite decision covers traffic that the later "
        "requirement also covers.\n\n"
        "Decide whether the requirements below contain a "
        "contradiction. Reply with one JSON object only, of the "
        "form {\"conflict\": true, \"contradictions\": "
        "[{\"earlier\": 1, \"later\": 2, \"winner\": \"allow\", "
        "\"overlap\": \"full\"}]}. \"earlier\" and \"later\" are "
        "requirement numbers; \"winner\" is the decision "
        "(\"allow\" or \"forbid\") of the earlier requirement; "
        "\"overlap\" is \"full\" when the later requirement's "
        "target lies completely inside the earlier requirement's "
        "target and \"partial\" otherwise. If there is no "
        "contradiction, reply {\"conflict\": false, "
        "\"contradictions\": []}.\n\n"
        "Requirements:\n{body}"),
    "SI-B": (
        "Read the numbered policy statements below in order. "
        "Statements are evaluated top to bottom, and the first "
        "statement that matches a packet is the only one that "
        "applies to it. Because of this, a statement lower in "
        "the list conflicts with a statement above it when both "
        "cover some of the same traffic but prescribe opposite "
        "handling.\n\n"
        "Report every such conflicting pair as JSON in exactly "
        "this shape: {\"conflict\": <true if any pair exists>, "
        "\"contradictions\": [{\"earlier\": <number of the upper "
        "statement>, \"later\": <number of the lower statement>, "
        "\"winner\": <\"allow\" or \"forbid\", the upper "
        "statement's decision>, \"overlap\": <\"full\" if the "
        "lower statement's destinations are a subset of the "
        "upper statement's, else \"partial\">}]}. Output the "
        "JSON object only.\n\n"
        "Statements:\n{body}"),
    "SI-C": (
        "A firewall-style policy is listed below, one numbered "
        "rule per line. Rules are consulted in list order and "
        "the first rule that applies to a packet settles its "
        "fate; rules below it have no effect on that packet. A "
        "rule is in conflict with an earlier rule when their "
        "destination ranges intersect, their locations agree, "
        "and they direct opposite fates.\n\n"
        "Answer with a single JSON object and no other text: "
        "{\"conflict\": boolean, \"contradictions\": "
        "[{\"earlier\": ..., \"later\": ..., \"winner\": ..., "
        "\"overlap\": ...}]} where earlier/later are rule "
        "numbers, winner is the earlier rule's directive "
        "(\"allow\" or \"forbid\"), and overlap is \"full\" when "
        "the later rule's range sits entirely within the "
        "earlier rule's range, \"partial\" when it only partly "
        "does. Use {\"conflict\": false, \"contradictions\": []} "
        "when no rule conflicts with an earlier one.\n\n"
        "Rules:\n{body}"),
}

# ---------------------------------------------------------------- geometry
def arena(rng: random.Random, blocks: list[str]) -> ipaddress.IPv4Network:
    block = ipaddress.ip_network(rng.choice(blocks))
    n = rng.randrange(0, 64)
    base = int(block.network_address) + n * 1024
    return ipaddress.ip_network(f"{ipaddress.ip_address(base)}/22")


def sub(ar: ipaddress.IPv4Network, plen: int, idx: int) -> str:
    size = 1 << (32 - plen)
    base = int(ar.network_address) + idx * size
    return f"{ipaddress.ip_address(base)}/{plen}"


# /22 arena layout: /23 halves at idx 0 (low) and 1 (high);
# /24 quarters at idx 0..3 (0,1 in low /23; 2,3 in high /23).

def other_action(a: str) -> str:
    return "forbid" if a == "allow" else "allow"


# ---------------------------------------------------------------- scenarios
class Scenario:
    def __init__(self, family, statements, focus, disjoint_repl):
        self.family = family
        self.statements = statements          # list of dicts with sid
        self.focus = focus                    # (sid_earlier, sid_later) in base
        self.disjoint_repl = disjoint_repl    # prefix for later focus stmt


def stmt(sid, action, loc, prefix):
    return {"sid": sid, "action": action, "location": loc,
            "prefix": prefix}


def build_focus(rng, family, loc, ar, home):
    """Return (focus statements, focus sid pair, disjoint replacement
    prefix for the later focus statement). home in {0,1} picks the
    home /23 half of the arena."""
    a1 = rng.choice(["allow", "forbid"])
    a2 = other_action(a1)
    lo23 = sub(ar, 23, home)          # home /23
    hi23 = sub(ar, 23, 1 - home)      # other /23
    q = [sub(ar, 24, 2 * home), sub(ar, 24, 2 * home + 1)]  # home /24s
    oq = [sub(ar, 24, 2 * (1 - home)),
          sub(ar, 24, 2 * (1 - home) + 1)]                  # other /24s
    if family == "CO-1":
        p = rng.choice(q)
        ss = [stmt("f1", a1, loc, p), stmt("f2", a2, loc, p)]
        return ss, ("f1", "f2"), rng.choice(oq)
    if family == "CO-2":
        ss = [stmt("f1", a1, loc, lo23),
              stmt("f2", a2, loc, rng.choice(q))]
        return ss, ("f1", "f2"), rng.choice(oq)
    if family == "CO-3":
        p = rng.choice(q)
        ss = [stmt("f1", a1, loc, p), stmt("f2", a2, loc, lo23)]
        return ss, ("f1", "f2"), hi23
    if family == "CO-5":
        ss = [stmt("f1", a1, loc, lo23),
              stmt("f2", a2, loc, q[0]),
              stmt("f3", a1, loc, q[1])]
        return ss, ("f1", "f2"), oq[0]
    if family == "CO-4":
        ss = [stmt("f1", a1, loc, q[0]),
              stmt("f2", a2, loc, q[1]),
              stmt("f3", a1, loc, lo23)]
        return ss, ("f2", "f3"), hi23
    raise ValueError(family)


def add_distractors(rng, split, ss, ar, loc):
    """Insert provably non-contradicting distractors: distinct other
    locations, or same-location /24s disjoint from every focus
    prefix and from each other."""
    spec = SKILL["state_families"][split]
    lo, hi = spec["distractors"]
    n = rng.randint(lo, hi)
    if n == 0:
        return ss
    blocks = SKILL["prefix_blocks"][split]
    other_locs = [x for x in SKILL["locations"][split] if x != loc]
    rng.shuffle(other_locs)
    used_nets = [ipaddress.ip_network(s["prefix"]) for s in ss]
    out = list(ss)
    made = 0
    tries = 0
    while made < n and tries < 40:
        tries += 1
        kind = rng.choice(["other-location", "disjoint-prefix"])
        if kind == "other-location":
            if made >= len(other_locs):
                continue
            dar = arena(rng, blocks)
            cand = stmt(f"d{made}", rng.choice(["allow", "forbid"]),
                        other_locs[made], sub(dar, 24, rng.randrange(4)))
        else:
            cand_net = None
            for idx in range(4):
                p = sub(ar, 24, idx)
                net = ipaddress.ip_network(p)
                if all(not net.overlaps(u) for u in used_nets):
                    cand_net = p
                    break
            if cand_net is None:
                continue
            cand = stmt(f"d{made}", rng.choice(["allow", "forbid"]),
                        loc, cand_net)
        used_nets.append(ipaddress.ip_network(cand["prefix"]))
        out.insert(rng.randrange(len(out) + 1), cand)
        made += 1
    return out


def formal(policy):
    return [{"action": s["action"], "location": s["location"],
             "prefix": s["prefix"]} for s in policy]


def pairs_by_sid(policy, lab):
    """Contradictions keyed by the UNORDERED sid pair (a pair's
    identity survives an order swap; its winner does not)."""
    pos = {s["sid"]: i + 1 for i, s in enumerate(policy)}
    inv = {v: k for k, v in pos.items()}
    return {frozenset((inv[c["earlier"]], inv[c["later"]])): c
            for c in lab["contradictions"]}


def variants(sc: Scenario):
    """Yield (variant_name, policy) for the contrast group, with
    the intended label relations asserted via checker 1."""
    base = sc.statements
    fe, fl = sc.focus
    fpair = frozenset((fe, fl))
    lab = label(formal(base))
    got = pairs_by_sid(base, lab)
    assert set(got) == {fpair}, (sc.family, got)
    base_winner = got[fpair]["winner"]
    yield "base", base

    sw = copy.deepcopy(base)
    idx = {s["sid"]: i for i, s in enumerate(sw)}
    sw[idx[fe]], sw[idx[fl]] = sw[idx[fl]], sw[idx[fe]]
    lab = label(formal(sw))
    got = pairs_by_sid(sw, lab)
    assert set(got) == {fpair}, (sc.family, "swap", got)
    assert got[fpair]["winner"] != base_winner
    yield "order-swap", sw

    flipped = None
    for cand_sid in (fl, fe):
        cp = copy.deepcopy(base)
        for s in cp:
            if s["sid"] == cand_sid:
                s["action"] = other_action(s["action"])
        if not label(formal(cp))["conflict"]:
            flipped = cp
            break
    assert flipped is not None, (sc.family, "no single flip clears")
    yield "action-flip", flipped

    dj = copy.deepcopy(base)
    for s in dj:
        if s["sid"] == fl:
            s["prefix"] = sc.disjoint_repl
    assert not label(formal(dj))["conflict"], (sc.family, "disjoint")
    yield "prefix-disjoint", dj


def build_control(rng, split, family):
    blocks = SKILL["prefix_blocks"][split]
    locs = SKILL["locations"][split]
    ar = arena(rng, blocks)
    loc = rng.choice(locs)
    a = rng.choice(["allow", "forbid"])
    if family == "CO-7":
        ss = [stmt("c1", a, loc, sub(ar, 23, rng.randrange(2))),
              stmt("c2", a, loc, sub(ar, 24, rng.randrange(4)))]
        # c2 may fall outside c1's /23; both same action, so no
        # contradiction either way.
    else:  # CO-8
        ss = [stmt("c1", a, loc, sub(ar, 24, 0)),
              stmt("c2", other_action(a), loc, sub(ar, 24, 2)),
              stmt("c3", rng.choice(["allow", "forbid"]),
                   rng.choice([x for x in locs if x != loc]),
                   sub(arena(rng, blocks), 24, rng.randrange(4)))]
    ss = add_distractors(rng, split, ss, ar, loc)
    assert not label(formal(ss))["conflict"]
    return ss


# ---------------------------------------------------------------- rendering
def render(rng, split, policy):
    fams = SKILL["statement_template_families"][split]
    lines, used = [], []
    for i, s in enumerate(policy, 1):
        fam = rng.choice(fams)
        used.append(fam)
        text = STMT[fam][s["action"]].format(
            loc=s["location"], Loc=s["location"].capitalize(),
            prefix=s["prefix"])
        lines.append(f"{i}. {text}")
    instr_fam = SKILL["instruction_template_families"][split][0]
    # The instruction texts contain literal JSON braces, so the
    # body is spliced in with replace(), not str.format().
    prompt = INSTR[instr_fam].replace("{body}", "\n".join(lines))
    return prompt, used, instr_fam


# ---------------------------------------------------------------- main
PLAN = {  # split -> (focus family, n groups, n controls per control family)
    "train": [("CO-1", 14), ("CO-2", 14), ("CO-3", 14)],
    "dev": [("CO-5", 12)],
    "holdout": [("CO-4", 12)],
}
CONTROLS = {"train": 6, "dev": 2, "holdout": 2}  # per control family


def check_reservation():
    rf = SKILL["rule_families"]
    for split, fams in PLAN.items():
        for fam, _ in fams:
            assert rf[fam]["split"] == split, (fam, split)
    for fam in ("CO-7", "CO-8"):
        assert rf[fam]["split"] == "all-splits-controls"


def main() -> int:
    check_reservation()
    OUT.mkdir(parents=True, exist_ok=True)
    counts = {}
    for split, fams in PLAN.items():
        rng = random.Random(SEED + {"train": 11, "dev": 22,
                                    "holdout": 33}[split])
        locs = SKILL["locations"][split]
        blocks = SKILL["prefix_blocks"][split]
        records, metas = [], []
        seq = 0

        def emit(policy, family, group, variant):
            nonlocal seq
            seq += 1
            lab = label(formal(policy))
            prompt, used, ifam = render(rng, split, policy)
            rid = f"ST1-{split[:2].upper()}-{seq:04d}"
            records.append({"messages": [
                {"role": "user", "content": prompt},
                {"role": "assistant",
                 "content": json.dumps(lab, separators=(", ", ": "))}]})
            metas.append({
                "id": rid, "split": split, "family": family,
                "group": group, "variant": variant,
                "statements": formal(policy),
                "templates": used, "instruction": ifam,
                "label": lab})

        for fam, ngroups in fams:
            for g in range(ngroups):
                for attempt in range(200):
                    ar = arena(rng, blocks)
                    loc = rng.choice(locs)
                    home = rng.randrange(2)
                    ss, focus, drepl = build_focus(
                        rng, fam, loc, ar, home)
                    ss = add_distractors(rng, split, ss, ar, loc)
                    sc = Scenario(fam, ss, focus, drepl)
                    try:
                        group = list(variants(sc))
                    except AssertionError:
                        continue
                    break
                else:
                    raise RuntimeError(f"could not build {fam} {split}")
                gid = f"{fam}-{split}-{g + 1:02d}"
                for vname, policy in group:
                    emit(policy, fam, gid, vname)
        for cfam in ("CO-7", "CO-8"):
            for _ in range(CONTROLS[split]):
                ss = build_control(rng, split, cfam)
                emit(ss, cfam, f"{cfam}-{split}-ctl", "control")
        counts[split] = len(records)
        with open(OUT / f"{split}.jsonl", "w") as f:
            for r in records:
                f.write(json.dumps(r) + "\n")
        with open(OUT / f"{split}_meta.jsonl", "w") as f:
            for m in metas:
                f.write(json.dumps(m) + "\n")
        print(f"{split}: {len(records)} records")
    print("counts:", counts)
    return 0


if __name__ == "__main__":
    sys.exit(main())
