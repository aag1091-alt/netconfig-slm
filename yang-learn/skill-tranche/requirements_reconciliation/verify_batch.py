#!/usr/bin/env python3
"""Checker 2 — independent verification of batch1 (skill (b)).

Shares no logic with reconcile.py beyond JSON parsing. For
every record it:

1. Parses the rendered prompt back: the state JSON, the
   REQUIRE lines, and the request line (strict RT-template
   regexes, slots checked against the metadata entities).
   Parsed S and R must equal the metadata's formal S and R.
2. Re-derives assertions, required entries, missing fields,
   and contradictions from the formal R with its own
   per-feature code, and recomputes the expected outcome and
   the expected minimal edit set; the stored target must
   match exactly (including edit ordering).
3. For delta targets, applies the edits to the parsed S
   with an independent nested-state applier and checks
   per-feature satisfaction predicates (hand-written state
   navigation, not path algebra), preservation (the leaf
   diff touches exactly the edited paths), and minimality
   (dropping any single edit breaks satisfaction).
4. For no-op targets, checks S already satisfies the
   predicates and R is complete and self-consistent. For
   clarify targets, checks the named missing/conflicting
   leaf is genuinely the first such leaf in R.
5. Checks split discipline against ../reservation.json
   (feature assignment, reserved combinations, VLAN ranges,
   interface pools, hostname suffixes, prefix blocks, RT
   families).

Writes VERIFY_REPORT.json; exits non-zero on any failure.
"""
from __future__ import annotations

import ipaddress
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
RES = json.loads((HERE.parent / "reservation.json").read_text())
SKILL = RES["skills"]["requirements_reconciliation"]
BATCH = HERE / "batch1"

KEYMAP = {"GigabitEthernet": ["name"], "TenGigabitEthernet": ["name"],
          "configuration-entry": ["vlan-id"], "route": ["prefix", "mask"],
          "extended": ["name"], "rule": ["seq"]}
LEAF_LISTS = {"servers", "name-servers"}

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


def request_re(fam, feature):
    t = REQUEST[(fam, feature)]
    pat = re.escape(t).replace(r"\{ifname\}", r"(?P<ifname>.+?)") \
                      .replace(r"\{acl\}", r"(?P<acl>.+?)")
    return re.compile("^" + pat + "$")


# ---------------------------------------------------------------- flatten (v2)
def v_flatten(state):
    facts = {}

    def walk(node, prefix):
        if isinstance(node, dict):
            for k, v in node.items():
                p = f"{prefix}/{k}" if prefix else k
                if isinstance(v, list) and v and \
                        isinstance(v[0], dict) and k in KEYMAP:
                    for entry in v:
                        ks = ",".join(str(entry[f]) for f in KEYMAP[k])
                        ep = f"{p}[{ks}]"
                        facts[ep] = True
                        walk({kk: vv for kk, vv in entry.items()
                              if kk not in KEYMAP[k]}, ep)
                elif isinstance(v, list) and k in LEAF_LISTS:
                    facts[p] = sorted(v)
                else:
                    walk(v, p)
        else:
            facts[prefix] = node

    walk(state, "")
    return facts


# ---------------------------------------------------------------- assertions (v2)
def v_assertions(req):
    """Per-feature, hand-written. Returns (pairs, entries,
    missing): pairs = [(path, value)], entries = {entry_path:
    (list_path, key)}, missing = [path]."""
    f = req["feature"]
    pairs, entries, missing = [], {}, []
    if f in ("RB-F1", "RB-F2", "RB-F4"):
        it = req["itype"]
        base = f"interface/{it}[{req['interface']}]"
        entries[base] = (f"interface/{it}", {"name": req["interface"]})
        if f == "RB-F1":
            pairs.append((base + "/ip-address", req["address"]))
            if req["mask"] is None:
                missing.append(base + "/ip-mask")
            else:
                pairs.append((base + "/ip-mask", req["mask"]))
        elif f == "RB-F2":
            pairs.append((base + "/switchport/mode", "access"))
            if req["vlan"] is None:
                missing.append(base + "/switchport/access-vlan")
            else:
                pairs.append((base + "/switchport/access-vlan",
                              req["vlan"]))
                vep = f"vlan/configuration-entry[{req['vlan']}]"
                entries[vep] = ("vlan/configuration-entry",
                                {"vlan-id": req["vlan"]})
        else:
            pairs.append((base + "/ospf/process-id", req["process"]))
            if req["area"] is None:
                missing.append(base + "/ospf/area")
            else:
                pairs.append((base + "/ospf/area", req["area"]))
    elif f == "RB-F3":
        ep = f"ip/route[{req['prefix']},{req['mask']}]"
        entries[ep] = ("ip/route", {"prefix": req["prefix"],
                                    "mask": req["mask"]})
        if req["next_hop"] is None:
            missing.append(ep + "/next-hop")
        else:
            pairs.append((ep + "/next-hop", req["next_hop"]))
    elif f == "RB-F5":
        aep = f"ip/access-list/extended[{req['acl']}]"
        entries[aep] = ("ip/access-list/extended", {"name": req["acl"]})
        for r in req["rules"]:
            rep = f"{aep}/rule[{r['seq']}]"
            entries[rep] = (f"{aep}/rule", {"seq": r["seq"]})
            pairs += [(rep + "/action", r["action"]),
                      (rep + "/source", r["source"]),
                      (rep + "/destination", r["destination"])]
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
    return pairs, entries, missing


# ---------------------------------------------------------------- predicates (v2)
def _find(lst, **kw):
    for e in lst or []:
        if all(e.get(k) == v for k, v in kw.items()):
            return e
    return None


def satisfies(state, req):
    """Hand-written per-feature satisfaction over nested state."""
    f = req["feature"]
    if f in ("RB-F1", "RB-F2", "RB-F4"):
        e = _find(state.get("interface", {}).get(req["itype"], []),
                  name=req["interface"])
        if e is None:
            return False
        if f == "RB-F1":
            return e.get("ip-address") == req["address"] and \
                e.get("ip-mask") == req["mask"]
        if f == "RB-F2":
            sw = e.get("switchport", {})
            vlan_ok = _find(state.get("vlan", {})
                            .get("configuration-entry", []),
                            **{"vlan-id": req["vlan"]}) is not None
            return sw.get("mode") == "access" and \
                sw.get("access-vlan") == req["vlan"] and vlan_ok
        o = e.get("ospf", {})
        return o.get("process-id") == req["process"] and \
            o.get("area") == req["area"]
    if f == "RB-F3":
        e = _find(state.get("ip", {}).get("route", []),
                  prefix=req["prefix"], mask=req["mask"])
        return e is not None and e.get("next-hop") == req["next_hop"]
    if f == "RB-F5":
        a = _find(state.get("ip", {}).get("access-list", {})
                  .get("extended", []), name=req["acl"])
        if a is None:
            return False
        for r in req["rules"]:
            e = _find(a.get("rule", []), seq=r["seq"])
            if e is None or e.get("action") != r["action"] or \
                    e.get("source") != r["source"] or \
                    e.get("destination") != r["destination"]:
                return False
        return True
    if f == "RB-F6":
        ok = True
        if req.get("ntp") is not None:
            ok = ok and sorted(state.get("ntp", {})
                               .get("servers", [])) == sorted(req["ntp"])
        if req.get("dns") is not None:
            ok = ok and sorted(state.get("ip", {})
                               .get("name-servers", [])) == sorted(req["dns"])
        return ok
    raise ValueError(f)


# ---------------------------------------------------------------- applier (v2)
def _segments(path):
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


def _parse_seg(seg):
    m = re.match(r"^([^\[]+)(?:\[(.*)\])?$", seg)
    name, keystr = m.group(1), m.group(2)
    if keystr is None:
        return name, None
    vals = keystr.split(",")
    key = {}
    for fname, raw in zip(KEYMAP[name], vals):
        key[fname] = int(raw) if raw.lstrip("-").isdigit() else raw
    return name, key


def _nav(state, segs, create=False):
    node = state
    for seg in segs:
        name, key = _parse_seg(seg)
        if key is None:
            if create and name not in node:
                node[name] = {}
            node = node[name]
        else:
            lst = node.setdefault(name, []) if create else node[name]
            e = _find(lst, **key)
            if e is None:
                raise KeyError(seg)
            node = e
    return node


def v_apply(state, edits):
    import copy
    S = copy.deepcopy(state)
    for e in edits:
        if e["op"] == "add_entry":
            segs = _segments(e["path"])
            parent = _nav(S, segs[:-1], create=True)
            name, _ = _parse_seg(segs[-1])
            lst = parent.setdefault(name, [])
            if _find(lst, **e["key"]) is None:
                lst.append(dict(e["key"]))
        else:
            segs = _segments(e["path"])
            parent = _nav(S, segs[:-1], create=True)
            name, key = _parse_seg(segs[-1])
            assert key is None
            parent[name] = e["new"]
    return S


# ---------------------------------------------------------------- prompt parse
def parse_prompt(user):
    m = re.search(r"Device: (\S+)\n\nCurrent state S:\n(.*?)\n\n"
                  r"Supplied requirements R:\n(.*?)\n\nRequest: (.*?)"
                  r"\n\nRelevant YANG leaves", user, re.S)
    if not m:
        return None
    hostname, state_s, req_s, request = m.groups()
    pairs, missing = [], []
    for line in req_s.splitlines():
        mm = re.match(r"^- REQUIRE (.+?) = (.+)$", line)
        if not mm:
            return None
        path, raw = mm.groups()
        if raw.startswith("?"):
            missing.append(path)
            continue
        if raw.startswith("["):
            value = [x.strip() for x in raw[1:-1].split(",") if x.strip()]
        elif raw.lstrip("-").isdigit():
            value = int(raw)
        else:
            value = raw
        pairs.append((path, value))
    return {"hostname": hostname, "state": json.loads(state_s),
            "pairs": pairs, "missing": missing, "request": request}


# ---------------------------------------------------------------- discipline
def discipline(meta, errs):
    split, feat = meta["split"], meta["feature"]
    ff = SKILL["feature_families"]
    kind = meta["kind"]
    if ff[feat]["split"] != split:
        combo_ok = (feat == "RB-F2" and split == "dev" and
                    kind == "conflicting") or \
                   (feat == "RB-F2" and split == "holdout" and
                    kind == "missing-vlan")
        if not combo_ok:
            errs.append(f"feature {feat} not allowed in {split}")
    if kind == "contradiction" and (feat, split) not in \
            (("RB-F5", "dev"), ("RB-F6", "holdout")):
        errs.append("contradiction clarify outside reserved splits")
    if meta["state_family"] == "RS-conflicting" and feat == "RB-F2" \
            and split != "dev":
        errs.append("RS-conflicting x RB-F2 outside dev")
    P = SKILL["entity_families"]
    vlo, vhi = P["vlan_id_ranges"][split]
    blob = json.dumps(meta["state"]) + json.dumps(meta["requirements"])
    for v in re.findall(r'"access-vlan": (\d+)', blob):
        if not vlo <= int(v) <= vhi:
            errs.append(f"access-vlan {v} outside {split} range")
    for v in re.findall(r'"vlan-id": (\d+)', blob):
        if not vlo <= int(v) <= vhi:
            errs.append(f"vlan-id {v} outside {split} range")
    for v in re.findall(r'"vlan": (\d+)', blob):
        if not vlo <= int(v) <= vhi:
            errs.append(f"required vlan {v} outside {split} range")
    block = ipaddress.ip_network(P["prefix_blocks"][split][0])
    for ip in set(re.findall(r"\b\d{1,3}(?:\.\d{1,3}){3}\b", blob)):
        if ip == "255.255.255.0":
            continue
        if ipaddress.ip_address(ip) not in block:
            errs.append(f"address {ip} outside {split} block")
    iface_pool = P["interface_pools"][split]
    m = re.search(r"(\d+)/(\d+)/(\d+)-(\d+)$", iface_pool)
    lo_n, hi_n = int(m.group(3)), int(m.group(4))
    for name in re.findall(r'"(?:name|interface)": "(\d+/\d+/\d+)"', blob):
        if not lo_n <= int(name.split("/")[2]) <= hi_n:
            errs.append(f"interface {name} outside {split} pool")
    host = meta["entities"]["hostname"]
    hm = re.match(r"^(?:core|dist)-sw-(\d+)$", host)
    if not hm:
        errs.append(f"hostname {host} malformed")
    else:
        n = int(hm.group(1))
        want = {"train": (1, 39), "dev": (41, 59),
                "holdout": (61, 79)}[split]
        if not want[0] <= n <= want[1]:
            errs.append(f"hostname suffix {n} outside {split} range")
    if meta["frame"] not in SKILL["request_template_families"][split]:
        errs.append("frame outside split RT families")


# ---------------------------------------------------------------- main
def canon(e):
    return json.dumps(e, sort_keys=True)


def main() -> int:
    report = {"splits": {}, "failures": []}
    for split in ("train", "dev", "holdout"):
        records = [json.loads(l) for l in
                   (BATCH / f"{split}.jsonl").read_text().splitlines()
                   if l.strip()]
        metas = [json.loads(l) for l in
                 (BATCH / f"{split}_meta.jsonl").read_text().splitlines()
                 if l.strip()]
        assert len(records) == len(metas)
        n_fail = 0
        outcomes = {}
        for rec, meta in zip(records, metas):
            rid = meta["id"]
            errs = []
            discipline(meta, errs)
            user = rec["messages"][0]["content"]
            parsed = parse_prompt(user)
            if parsed is None:
                errs.append("prompt did not parse")
                parsed = {"state": None, "pairs": [], "missing": [],
                          "request": "", "hostname": ""}
            # text fidelity
            if parsed["state"] != meta["state"]:
                errs.append("parsed state != formal state")
            if parsed["hostname"] != meta["entities"]["hostname"]:
                errs.append("hostname mismatch")
            rx = request_re(meta["frame"], meta["feature"])
            rm = rx.match(parsed["request"])
            if not rm:
                errs.append("request does not match RT template")
            else:
                gd = rm.groupdict()
                if gd.get("ifname"):
                    want = meta["entities"]["itype"] + \
                        meta["entities"]["interface"]
                    if gd["ifname"] != want:
                        errs.append("request ifname slot mismatch")
                if gd.get("acl") and gd["acl"] != meta["entities"]["acl"]:
                    errs.append("request acl slot mismatch")
            # independent re-derivation from formal R
            pairs, entries, missing = [], {}, []
            for r in meta["requirements"]:
                p, e, m = v_assertions(r)
                pairs.extend(p)
                entries.update(e)
                missing.extend(m)
            if sorted(map(str, parsed["pairs"])) != \
                    sorted(map(str, pairs)):
                errs.append("parsed REQUIRE lines != derived assertions")
            if sorted(parsed["missing"]) != sorted(missing):
                errs.append("parsed missing != derived missing")
            facts = v_flatten(meta["state"])
            by_path = {}
            for pth, v in pairs:
                by_path.setdefault(pth, set()).add(
                    json.dumps(v, sort_keys=True))
            conflicts = sorted(p for p, vs in by_path.items()
                               if len(vs) > 1)
            target = meta["target"]
            stored = json.loads(rec["messages"][1]["content"])
            if stored != target:
                errs.append("record target != metadata target")
            outcomes[target["outcome"]] = \
                outcomes.get(target["outcome"], 0) + 1
            if missing:
                want = {"outcome": "clarify",
                        "reason": "missing-information",
                        "detail": sorted(missing)[0]}
                if target != want:
                    errs.append(f"expected clarify-missing {want}")
            elif conflicts:
                want = {"outcome": "clarify",
                        "reason": "contradictory-requirements",
                        "detail": conflicts[0]}
                if target != want:
                    errs.append(f"expected clarify-conflict {want}")
            else:
                assertions = dict(pairs)
                exp_adds = [{"op": "add_entry", "path": entries[ep][0],
                             "key": entries[ep][1],
                             "new": dict(entries[ep][1])}
                            for ep in sorted(entries)
                            if facts.get(ep) is not True]
                exp_sets = [{"op": "set", "path": pth,
                             "new": assertions[pth]}
                            for pth in sorted(assertions)
                            if facts.get(pth) != assertions[pth]]
                expected = exp_adds + exp_sets
                if not expected:
                    if target != {"outcome": "no-op", "edits": []}:
                        errs.append("expected no-op")
                    elif not all(satisfies(meta["state"], r)
                                 for r in meta["requirements"]):
                        errs.append("no-op but predicates fail on S")
                else:
                    if target.get("outcome") != "delta":
                        errs.append("expected delta")
                    elif [canon(e) for e in target["edits"]] != \
                            [canon(e) for e in expected]:
                        errs.append("edit set != independently "
                                    "derived minimal set")
                    else:
                        S2 = v_apply(meta["state"], target["edits"])
                        if not all(satisfies(S2, r)
                                   for r in meta["requirements"]):
                            errs.append("predicates fail after delta")
                        f0, f1 = v_flatten(meta["state"]), v_flatten(S2)
                        changed = {p for p in set(f0) | set(f1)
                                   if f0.get(p) != f1.get(p)}
                        touched = set()
                        for e in target["edits"]:
                            if e["op"] == "set":
                                touched.add(e["path"])
                            else:
                                for ep, (lp, key) in entries.items():
                                    if lp == e["path"] and \
                                            key == e["key"]:
                                        touched.add(ep)
                        if changed != touched:
                            errs.append(
                                f"preservation: changed {sorted(changed)}"
                                f" != touched {sorted(touched)}")
                        for i in range(len(target["edits"])):
                            sub = target["edits"][:i] + \
                                target["edits"][i + 1:]
                            try:
                                S3 = v_apply(meta["state"], sub)
                                still = all(satisfies(S3, r) for r
                                            in meta["requirements"])
                            except Exception:
                                still = False
                            if still:
                                errs.append(f"edit {i} not necessary")
            if errs:
                n_fail += 1
                report["failures"].append({"id": rid, "errors": errs})
        report["splits"][split] = {"records": len(records),
                                   "failures": n_fail,
                                   "outcomes": outcomes}
        print(f"{split}: {len(records)} records, {n_fail} failures, "
              f"outcomes {outcomes}")
    out = BATCH / "VERIFY_REPORT.json"
    out.write_text(json.dumps(report, indent=1) + "\n")
    print(f"wrote {out}")
    return 1 if report["failures"] else 0


if __name__ == "__main__":
    sys.exit(main())
