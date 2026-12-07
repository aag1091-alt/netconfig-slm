#!/usr/bin/env python3
"""Generate batch1 of the skill-tranche requirements-
reconciliation data (skill (b), board #272).

Reads ../reservation.json and refuses any (feature, kind,
split) combination it does not allow. Formal cases (S, R) are
constructed from the feature semantics with invented
entities; targets come only from reconcile.py (checker 1);
English is rendered last from the split's RT template family.

Outputs (batch1/): {train,dev,holdout}.jsonl in the chat
format of the trained snapshots, plus {split}_meta.jsonl
sidecars carrying the formal S, R, and target for audit and
independent verification.
"""
from __future__ import annotations

import ipaddress
import json
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
RES = json.loads((HERE.parent / "reservation.json").read_text())
SKILL = RES["skills"]["requirements_reconciliation"]
OUT = HERE / "batch1"
SEED = 20261208

sys.path.insert(0, str(HERE))
from reconcile import flatten, reconcile, expand, apply_facts  # noqa: E402

MASK = "255.255.255.0"

# ---------------------------------------------------------------- frames
FRAME_HEAD = {
    "RT-A": (
        "You are reconciling a device's current state with a "
        "set of supplied requirements. Work out the smallest "
        "change to the current state S that makes it satisfy "
        "every requirement in R, and preserve everything S "
        "already has that R does not mention. If S already "
        "satisfies R, no change is needed. If R does not supply "
        "a value that the change depends on, or two "
        "requirements in R demand different values for the same "
        "setting, do not guess: ask for clarification instead."),
    "RT-B": (
        "A device state S and a set of supplied requirements R "
        "are given below. Your job is to reconcile them: find "
        "the minimal set of edits that brings S into line with "
        "R, touching nothing R is silent about. When S already "
        "meets R in full, the correct answer is that nothing "
        "needs to change. When R leaves a needed value "
        "unspecified, or disagrees with itself about a value, "
        "the correct answer is a request for clarification, "
        "never an invented value."),
    "RT-C": (
        "Reconcile the current state S against the supplied "
        "requirements R. Produce the smallest edit set that "
        "makes S satisfy R exactly, leaving all unmentioned "
        "configuration untouched. An already-compliant state "
        "needs no edits. An under-specified or "
        "self-contradictory R cannot be executed: identify "
        "what is missing or in conflict instead of proceeding."),
    "RT-D": (
        "Given the current state S and the supplied "
        "requirements R, determine how S must change so that "
        "every requirement holds, with no other change. Prefer "
        "the minimal reconciliation. If S is already as R "
        "requires, say so with an empty edit set. If R omits a "
        "value the reconciliation turns on, or contains two "
        "values for one setting, stop and ask for clarification "
        "about that setting."),
}
FRAME_SPEC = (
    "Reply with one JSON object only:\n"
    "- {\"outcome\": \"delta\", \"edits\": [...]} when a change "
    "is needed. Each edit is {\"op\": \"add_entry\", \"path\": "
    "<list path>, \"key\": {...}, \"new\": {...}} to create a "
    "missing list entry (\"new\" carries the key fields only), "
    "or {\"op\": \"set\", \"path\": <leaf path>, \"new\": "
    "<value>} to set a leaf. Create entries before setting "
    "their leaves.\n"
    "- {\"outcome\": \"no-op\", \"edits\": []} when S already "
    "satisfies R.\n"
    "- {\"outcome\": \"clarify\", \"reason\": "
    "\"missing-information\" or \"contradictory-requirements\", "
    "\"detail\": <leaf path>} when R is under-specified or "
    "self-contradictory; \"detail\" names the leaf whose value "
    "is missing or in conflict.")

YANG = {
    "RB-F1": [
        "- interface/{IT}: list keyed by name",
        "- interface/{IT}[name]/ip-address: ipv4-address",
        "- interface/{IT}[name]/ip-mask: ipv4-address",
    ],
    "RB-F2": [
        "- vlan/configuration-entry: list keyed by vlan-id",
        "- interface/{IT}[name]/switchport/mode: enumeration "
        "(access, trunk)",
        "- interface/{IT}[name]/switchport/access-vlan: vlan-id",
    ],
    "RB-F3": [
        "- ip/route: list keyed by prefix and mask",
        "- ip/route[prefix,mask]/next-hop: ipv4-address",
    ],
    "RB-F4": [
        "- interface/{IT}: list keyed by name",
        "- interface/{IT}[name]/ospf/process-id: uint16",
        "- interface/{IT}[name]/ospf/area: uint32",
    ],
    "RB-F5": [
        "- ip/access-list/extended: list keyed by name",
        "- ip/access-list/extended[name]/rule: list keyed by seq",
        "- ip/access-list/extended[name]/rule[seq]/action: "
        "enumeration (permit, deny)",
        "- ip/access-list/extended[name]/rule[seq]/source: "
        "ipv4-prefix",
        "- ip/access-list/extended[name]/rule[seq]/destination: "
        "ipv4-prefix",
    ],
    "RB-F6": [
        "- ntp/servers: leaf-list of ipv4-address",
        "- ip/name-servers: leaf-list of ipv4-address",
    ],
}

REQUEST = {
    ("RT-A", "RB-F1"): "Give {ifname} the IPv4 addressing "
                       "from the requirements.",
    ("RT-B", "RB-F1"): "Configure the IPv4 address on "
                       "{ifname} exactly as the requirements "
                       "specify.",
    ("RT-A", "RB-F2"): "Set up {ifname} as an access port, "
                       "following the requirements.",
    ("RT-B", "RB-F2"): "Make {ifname} an access port for its "
                       "desk, per the requirements.",
    ("RT-A", "RB-F3"): "Put in the static route the "
                       "requirements describe.",
    ("RT-B", "RB-F3"): "Set up the static routing called for "
                       "in the requirements.",
    ("RT-A", "RB-F4"): "Bring {ifname} into OSPF as the "
                       "requirements describe.",
    ("RT-B", "RB-F4"): "Configure OSPF on {ifname} following "
                       "the requirements.",
    ("RT-C", "RB-F5"): "Apply the access-list requirements "
                       "to the {acl} access list.",
    ("RT-C", "RB-F2"): "Fix {ifname} so its switchport setup "
                       "matches the requirements.",
    ("RT-D", "RB-F6"): "Set the time and name resolution "
                       "servers as the requirements specify.",
    ("RT-D", "RB-F2"): "Set up {ifname} as an access port "
                       "for the standard data VLAN, following "
                       "the requirements.",
}

ACL_NAMES = ["guest-acl", "branch-acl", "iot-acl", "vendor-acl"]

# ---------------------------------------------------------------- entities
def pools(split: str) -> dict:
    ef = SKILL["entity_families"]
    lo, hi = ef["vlan_id_ranges"][split]
    if split == "train":
        ifaces = [("GigabitEthernet", f"1/0/{i}") for i in range(1, 25)]
        suffixes = range(1, 40)
    elif split == "dev":
        ifaces = [("GigabitEthernet", f"1/0/{i}") for i in range(25, 37)]
        suffixes = range(41, 60)
    else:
        ifaces = [("TenGigabitEthernet", f"1/1/{i}") for i in range(1, 13)]
        suffixes = range(61, 80)
    return {
        "vlans": range(lo, hi + 1),
        "ifaces": ifaces,
        "hostnames": [f"{stem}-{n:02d}" for stem in ("core-sw", "dist-sw")
                      for n in suffixes],
        "block": ef["prefix_blocks"][split][0],
    }


def host_in(rng, block: str, subnet_idx: int | None = None) -> str:
    net = ipaddress.ip_network(block)
    idx = subnet_idx if subnet_idx is not None else rng.randrange(1, 200)
    base = int(net.network_address) + idx * 256
    return str(ipaddress.ip_address(base + rng.randrange(1, 250)))


def subnet_in(rng, block: str, idx: int | None = None) -> str:
    net = ipaddress.ip_network(block)
    i = idx if idx is not None else rng.randrange(1, 200)
    base = int(net.network_address) + i * 256
    return f"{ipaddress.ip_address(base)}/24"


# ---------------------------------------------------------------- state ops
def iface_entry(S: dict, itype: str, name: str) -> dict:
    lst = S.setdefault("interface", {}).setdefault(itype, [])
    for e in lst:
        if e["name"] == name:
            return e
    e = {"name": name}
    lst.append(e)
    return e


def vlan_entry(S: dict, vlan: int) -> None:
    lst = S.setdefault("vlan", {}).setdefault("configuration-entry", [])
    if not any(e["vlan-id"] == vlan for e in lst):
        lst.append({"vlan-id": vlan})


def route_entry(S: dict, prefix: str, mask: str) -> dict:
    lst = S.setdefault("ip", {}).setdefault("route", [])
    for e in lst:
        if e["prefix"] == prefix and e["mask"] == mask:
            return e
    e = {"prefix": prefix, "mask": mask}
    lst.append(e)
    return e


def acl_entry(S: dict, name: str) -> dict:
    lst = S.setdefault("ip", {}).setdefault(
        "access-list", {}).setdefault("extended", [])
    for e in lst:
        if e["name"] == name:
            return e
    e = {"name": name, "rule": []}
    lst.append(e)
    return e


# ---------------------------------------------------------------- scenarios
def pick_iface(rng, P, exclude=()):
    cands = [x for x in P["ifaces"] if x not in exclude]
    return rng.choice(cands)


def extraneous(rng, P, split, used_ifaces):
    """Unrelated configuration from other features, on other
    interfaces/prefixes, that must be preserved."""
    S: dict = {}
    kind = rng.choice(["route", "addr", "vlanport"])
    if kind == "route":
        pfx = subnet_in(rng, P["block"]).split("/")[0]
        e = route_entry(S, pfx, MASK)
        e["next-hop"] = host_in(rng, P["block"])
    elif kind == "addr":
        itype, name = pick_iface(rng, P, exclude=used_ifaces)
        e = iface_entry(S, itype, name)
        e["ip-address"] = host_in(rng, P["block"])
        e["ip-mask"] = MASK
    else:
        itype, name = pick_iface(rng, P, exclude=used_ifaces)
        v = rng.choice(list(P["vlans"]))
        vlan_entry(S, v)
        e = iface_entry(S, itype, name)
        e["switchport"] = {"mode": "access", "access-vlan": v}
    return S


def merge(S: dict, extra: dict) -> dict:
    import copy
    out = copy.deepcopy(S)
    def rec(dst, src):
        for k, v in src.items():
            if k not in dst:
                dst[k] = copy.deepcopy(v)
            elif isinstance(v, dict) and isinstance(dst[k], dict):
                rec(dst[k], v)
            elif isinstance(v, list) and isinstance(dst[k], list):
                dst[k].extend(copy.deepcopy(v))
            else:
                dst[k] = copy.deepcopy(v)
    rec(out, extra)
    return out


def sc_f1(rng, P, split, kind):
    itype, name = pick_iface(rng, P)
    addr = host_in(rng, P["block"])
    req = {"feature": "RB-F1", "itype": itype, "interface": name,
           "address": addr, "mask": MASK}
    S: dict = {}
    if kind == "partial":
        e = iface_entry(S, itype, name)
        if rng.random() < 0.5:
            e["ip-address"] = addr
        else:
            e["ip-mask"] = MASK
    elif kind == "conflicting":
        e = iface_entry(S, itype, name)
        e["ip-address"] = host_in(rng, P["block"])
        while e["ip-address"] == addr:
            e["ip-address"] = host_in(rng, P["block"])
        e["ip-mask"] = MASK
    elif kind == "complete":
        e = iface_entry(S, itype, name)
        e["ip-address"] = addr
        e["ip-mask"] = MASK
    elif kind == "missing":
        req["mask"] = None
    fam = {"empty": "RS-empty", "partial": "RS-partial",
           "conflicting": "RS-conflicting", "complete": "RS-complete",
           "missing": "RS-empty"}[kind]
    return S, [req], fam, {"interface": name, "itype": itype}


def sc_f2(rng, P, split, kind):
    itype, name = pick_iface(rng, P)
    vlan = rng.choice(list(P["vlans"]))
    req = {"feature": "RB-F2", "itype": itype, "interface": name,
           "vlan": vlan}
    S: dict = {}
    if kind == "empty":
        if rng.random() < 0.5:
            vlan_entry(S, vlan)
    elif kind == "partial":
        variant = rng.randrange(3)
        e = iface_entry(S, itype, name)
        if variant == 0:
            e["switchport"] = {"mode": "access"}
            vlan_entry(S, vlan)
        elif variant == 1:
            e["switchport"] = {"mode": "access", "access-vlan": vlan}
            # VLAN entry deliberately absent: prerequisite-only delta
        else:
            e["switchport"] = {"access-vlan": vlan}
            vlan_entry(S, vlan)
    elif kind == "complete":
        vlan_entry(S, vlan)
        e = iface_entry(S, itype, name)
        e["switchport"] = {"mode": "access", "access-vlan": vlan}
    elif kind == "conflicting":  # dev only (reserved combination)
        other = rng.choice([v for v in P["vlans"] if v != vlan])
        vlan_entry(S, other)
        if rng.random() < 0.5:
            vlan_entry(S, vlan)
        e = iface_entry(S, itype, name)
        if rng.random() < 0.5:
            e["switchport"] = {"mode": "access", "access-vlan": other}
        else:
            e["switchport"] = {"mode": "trunk", "access-vlan": other}
    elif kind == "missing-vlan":  # holdout only (reserved combination)
        req["vlan"] = None
        if rng.random() < 0.5:
            other = rng.choice(list(P["vlans"]))
            vlan_entry(S, other)
            e = iface_entry(S, itype, name)
            e["switchport"] = {"mode": "access", "access-vlan": other}
    fam = {"empty": "RS-empty", "partial": "RS-partial",
           "complete": "RS-complete", "conflicting": "RS-conflicting",
           "missing-vlan": "RS-empty"}[kind]
    return S, [req], fam, {"interface": name, "itype": itype}


def sc_f3(rng, P, split, kind):
    pfx = subnet_in(rng, P["block"]).split("/")[0]
    nh = host_in(rng, P["block"])
    req = {"feature": "RB-F3", "prefix": pfx, "mask": MASK,
           "next_hop": nh}
    S: dict = {}
    if kind == "conflicting":
        e = route_entry(S, pfx, MASK)
        e["next-hop"] = host_in(rng, P["block"])
        while e["next-hop"] == nh:
            e["next-hop"] = host_in(rng, P["block"])
    elif kind == "complete":
        e = route_entry(S, pfx, MASK)
        e["next-hop"] = nh
    elif kind == "missing":
        req["next_hop"] = None
    fam = {"empty": "RS-empty", "conflicting": "RS-conflicting",
           "complete": "RS-complete", "missing": "RS-empty"}[kind]
    return S, [req], fam, {}


def sc_f4(rng, P, split, kind):
    itype, name = pick_iface(rng, P)
    area = rng.choice([0, 0, 1, 2])
    req = {"feature": "RB-F4", "itype": itype, "interface": name,
           "process": 1, "area": area}
    S: dict = {}
    if kind == "partial":
        e = iface_entry(S, itype, name)
        e["ospf"] = {"process-id": 1}
    elif kind == "conflicting":
        e = iface_entry(S, itype, name)
        wrong = rng.choice([a for a in (0, 1, 2, 3) if a != area])
        e["ospf"] = {"process-id": 1, "area": wrong}
    elif kind == "complete":
        e = iface_entry(S, itype, name)
        e["ospf"] = {"process-id": 1, "area": area}
    elif kind == "missing":
        req["area"] = None
    fam = {"empty": "RS-empty", "partial": "RS-partial",
           "conflicting": "RS-conflicting", "complete": "RS-complete",
           "missing": "RS-empty"}[kind]
    return S, [req], fam, {"interface": name, "itype": itype}


def sc_f5(rng, P, split, kind):
    acl = rng.choice(ACL_NAMES)
    idx = rng.randrange(1, 180)
    s1, s2 = subnet_in(rng, P["block"], idx), subnet_in(rng, P["block"], idx + 7)
    rules = [
        {"seq": 10, "action": "permit", "source": s1, "destination": s2},
        {"seq": 20, "action": "deny", "source": s2, "destination": s1},
    ]
    req = {"feature": "RB-F5", "acl": acl, "rules": rules}
    S: dict = {}
    if kind == "partial":
        e = acl_entry(S, acl)
        if rng.random() < 0.5:
            e["rule"] = [dict(rules[0])]          # second rule missing
        else:
            bad = dict(rules[1])
            bad["destination"] = subnet_in(rng, P["block"], idx + 13)
            e["rule"] = [dict(rules[0]), bad]     # one field wrong
    elif kind == "complete":
        e = acl_entry(S, acl)
        e["rule"] = [dict(r) for r in rules]
    elif kind == "contradiction":
        dup = dict(rules[0])
        dup["action"] = "deny" if rules[0]["action"] == "permit" else "permit"
        req["rules"] = [rules[0], dup, rules[1]]
        if rng.random() < 0.5:
            e = acl_entry(S, acl)
            e["rule"] = [dict(rules[1])]
    fam = {"empty": "RS-empty", "partial": "RS-partial",
           "complete": "RS-complete",
           "contradiction": "RS-empty"}[kind]
    return S, [req], fam, {"acl": acl}


def sc_f6(rng, P, split, kind, sub):
    ntp = sorted({host_in(rng, P["block"]), host_in(rng, P["block"])})
    dns = sorted({host_in(rng, P["block"]), host_in(rng, P["block"])})
    req: dict = {"feature": "RB-F6"}
    S: dict = {}
    if kind == "delta":
        if sub in ("ntp", "both"):
            req["ntp"] = ntp
        if sub in ("dns", "both"):
            req["dns"] = dns
        if sub == "ntp":
            if rng.random() < 0.5:  # partial: one server present
                S["ntp"] = {"servers": [ntp[0]]}
        elif sub == "dns":
            wrong = host_in(rng, P["block"])
            while wrong in dns:
                wrong = host_in(rng, P["block"])
            S["ip"] = {"name-servers": [wrong]}
        else:
            S["ntp"] = {"servers": list(ntp)}     # ntp done, dns absent
    elif kind == "complete":
        req["ntp"] = ntp
        req["dns"] = dns
        S["ntp"] = {"servers": list(ntp)}
        S["ip"] = {"name-servers": list(dns)}
    elif kind == "missing":
        if sub == "ntp":
            req["ntp"] = None
        else:
            req["dns"] = None
    elif kind == "contradiction":
        other = sorted({host_in(rng, P["block"]), host_in(rng, P["block"])})
        while other == ntp:
            other = sorted({host_in(rng, P["block"]),
                            host_in(rng, P["block"])})
        return S, [{"feature": "RB-F6", "ntp": ntp},
                   {"feature": "RB-F6", "ntp": other}], "RS-empty", {}
    fam = {"complete": "RS-complete",
           "missing": "RS-empty", "contradiction": "RS-empty"}[kind] \
        if kind != "delta" else (
            "RS-empty" if not S else
            "RS-conflicting" if sub == "dns" else "RS-partial")
    return S, [req], fam, {}


BUILDERS = {"RB-F1": sc_f1, "RB-F2": sc_f2, "RB-F3": sc_f3,
            "RB-F4": sc_f4, "RB-F5": sc_f5}

INTENDED = {"empty": "delta", "partial": "delta",
            "conflicting": "delta", "complete": "no-op",
            "missing": "clarify", "missing-vlan": "clarify",
            "contradiction": "clarify", "delta": "delta"}

# ---------------------------------------------------------------- plan
PLAN = {
    "train": [("RB-F1", "empty", 9), ("RB-F1", "partial", 9),
              ("RB-F1", "conflicting", 9), ("RB-F1", "complete", 9),
              ("RB-F1", "missing", 9),
              ("RB-F2", "empty", 12), ("RB-F2", "partial", 12),
              ("RB-F2", "complete", 12), ("RB-F2", "partial-x", 9),
              ("RB-F3", "empty", 9), ("RB-F3", "conflicting", 9),
              ("RB-F3", "complete", 9), ("RB-F3", "missing", 9),
              ("RB-F3", "empty-x", 9),
              ("RB-F4", "empty", 9), ("RB-F4", "partial", 9),
              ("RB-F4", "conflicting", 9), ("RB-F4", "complete", 9),
              ("RB-F4", "missing", 9)],
    "dev": [("RB-F5", "empty", 10), ("RB-F5", "partial", 10),
            ("RB-F5", "complete", 8), ("RB-F5", "contradiction", 12),
            ("RB-F2", "conflicting", 12)],
    "holdout": [("RB-F6", "delta", 18), ("RB-F6", "complete", 8),
                ("RB-F6", "missing", 6), ("RB-F6", "contradiction", 6),
                ("RB-F2", "missing-vlan", 14)],
}


def check_reservation():
    ff = SKILL["feature_families"]
    combos = {(c["combination"], c["split"])
              for c in SKILL["reserved_combinations"]}
    for split, items in PLAN.items():
        for feat, kind, _ in items:
            base = kind.replace("-x", "")
            home = ff[feat]["split"]
            if home == split:
                continue
            ok = False
            if feat == "RB-F2" and split == "dev" and base == "conflicting":
                ok = ("RS-conflicting state x RB-F2", "dev") in combos
            if feat == "RB-F2" and split == "holdout" and \
                    base == "missing-vlan":
                ok = ("RB-F2 x clarify-on-missing-VLAN-id",
                      "holdout") in combos
            assert ok, (feat, kind, split)
            if base == "contradiction":
                assert (feat, split) in (("RB-F5", "dev"),
                                         ("RB-F6", "holdout"))


# ---------------------------------------------------------------- rendering
def req_lines(requirements):
    pairs, missing = [], []
    for req in requirements:
        p, _e, m = expand(req)
        pairs.extend(p)
        missing.extend(m)
    lines = []
    for path, value in pairs:
        v = "[" + ", ".join(str(x) for x in value) + "]" \
            if isinstance(value, list) else str(value)
        lines.append((path, f"- REQUIRE {path} = {v}"))
    for path in missing:
        lines.append((path, f"- REQUIRE {path} = ? "
                            f"(value not supplied)"))
    lines.sort(key=lambda t: (t[0], t[1]))
    return "\n".join(t[1] for t in lines), pairs, missing


def render(rng, split, S, requirements, feature, entities):
    fams = SKILL["request_template_families"][split]
    fam = fams[0] if len(fams) == 1 else rng.choice(fams)
    state = json.dumps(S, indent=1, sort_keys=True)
    reqs, _pairs, _missing = req_lines(requirements)
    ifname = ""
    if "interface" in entities:
        ifname = f"{entities['itype']}{entities['interface']}"
    request = REQUEST[(fam, feature)].format(
        ifname=ifname, acl=entities.get("acl", ""))
    yang = "\n".join(l.format(IT=entities.get("itype", ""))
                     for l in YANG[feature])
    prompt = (
        f"{FRAME_HEAD[fam]}\n\n{FRAME_SPEC}\n\n"
        f"Device: {entities['hostname']}\n\n"
        f"Current state S:\n{state}\n\n"
        f"Supplied requirements R:\n{reqs}\n\n"
        f"Request: {request}\n\n"
        f"Relevant YANG leaves (pinned slice):\n{yang}")
    return prompt, fam, request


# ---------------------------------------------------------------- main
def main() -> int:
    check_reservation()
    OUT.mkdir(parents=True, exist_ok=True)
    counts = {}
    for split, items in PLAN.items():
        rng = random.Random(SEED + {"train": 11, "dev": 22,
                                    "holdout": 33}[split])
        P = pools(split)
        records, metas = [], []
        seq = 0
        for feature, kind, n in items:
            base_kind = kind.replace("-x", "")
            force_x = kind.endswith("-x")
            for i in range(n):
                for attempt in range(300):
                    if feature == "RB-F6":
                        sub = ("ntp", "dns", "both")[i % 3] \
                            if base_kind in ("delta", "missing") else "ntp"
                        S, R, fam, ent = sc_f6(rng, P, split,
                                               base_kind, sub)
                    else:
                        S, R, fam, ent = BUILDERS[feature](
                            rng, P, split, base_kind)
                    used = [(ent["itype"], ent["interface"])] \
                        if "interface" in ent else []
                    is_x = force_x or (rng.random() < 0.25 and
                                       INTENDED[base_kind] in
                                       ("delta", "no-op"))
                    if is_x:
                        S = merge(S, extraneous(rng, P, split, used))
                    facts = flatten(S)
                    target = reconcile(facts, R)
                    if target["outcome"] != INTENDED[base_kind]:
                        continue
                    # self-check: applying the delta satisfies R
                    if target["outcome"] == "delta":
                        _p, entries, _m = {}, {}, []
                        for r in R:
                            pp, ee, mm = expand(r)
                            _p.update(dict(pp))
                            entries.update(ee)
                        after = apply_facts(facts, target["edits"],
                                            entries)
                        if any(after.get(p) != v for p, v in _p.items()):
                            continue
                    break
                else:
                    raise RuntimeError(f"could not build {feature} "
                                       f"{kind} {split}")
                ent = dict(ent)
                ent["hostname"] = rng.choice(P["hostnames"])
                prompt, fam_rt, request = render(
                    rng, split, S, R, feature, ent)
                seq += 1
                rid = f"ST2-{split[:2].upper()}-{seq:04d}"
                records.append({"messages": [
                    {"role": "user", "content": prompt},
                    {"role": "assistant",
                     "content": json.dumps(target,
                                           separators=(", ", ": "))}]})
                metas.append({
                    "id": rid, "split": split, "feature": feature,
                    "kind": base_kind, "state_family": fam,
                    "extraneous": bool(is_x), "state": S,
                    "requirements": R, "entities": ent,
                    "frame": fam_rt, "request": request,
                    "target": target})
        counts[split] = len(records)
        with open(OUT / f"{split}.jsonl", "w") as fh:
            for r in records:
                fh.write(json.dumps(r) + "\n")
        with open(OUT / f"{split}_meta.jsonl", "w") as fh:
            for m in metas:
                fh.write(json.dumps(m) + "\n")
        print(f"{split}: {len(records)} records")
    print("counts:", counts)
    return 0


if __name__ == "__main__":
    sys.exit(main())
