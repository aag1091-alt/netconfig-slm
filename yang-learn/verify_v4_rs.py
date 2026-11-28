#!/usr/bin/env python3
"""Independent verifier for the v4 RS batch (parts_v4/rs.jsonl).

Fresh checker code: for every record, re-parses the tested value
from the question text and re-evaluates the profile rule with
predicates implemented here from the profile semantics (not the
generator's code); compares verdict, completion wording and rule
citation; checks prompt uniqueness and that each profile header
matches the canonical rule texts.
"""
import ipaddress
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
CORPUS = HERE / "corpus"


def load_jsonl(p):
    return [json.loads(l) for l in Path(p).read_text().splitlines()
            if l.strip()] if Path(p).exists() else []


def grab(q, pat, cast=str):
    m = re.search(pat, q)
    if not m:
        raise ValueError(f"no match {pat!r} in {q!r}")
    return cast(m.group(1))


def in_net(ip, cidr):
    return ipaddress.ip_address(ip) in ipaddress.ip_network(cidr)


CHECKS = {
    ("P15", 1): lambda q: grab(q, r"primary mask (\S+)\.") in
        {"255.255.255.0", "255.255.255.128", "255.255.255.192"},
    ("P15", 2): lambda q: grab(q, r"ip mtu (\d+)\.", int) <= 1500,
    ("P15", 3): lambda q: grab(q, r"with (\d+) secondary", int) <= 2,
    ("P15", 4): lambda q: in_net(grab(q, r"helper address (\S+)\."),
                                 "10.0.0.0/8"),
    ("P16", 1): lambda q: grab(q, r"metric (\d+)\.", int) <= 10,
    ("P16", 2): lambda q: in_net(grab(q, r"next hop (\S+)\."),
                                 "10.0.0.0/8"),
    ("P16", 3): lambda q: grab(q, r"tag (\d+)\.", int) <= 999,
    ("P16", 4): lambda q: grab(q, r"uses mask (\S+)\.") !=
        "255.255.255.255",
    ("P17", 1): lambda q: grab(q, r"process-id (\d+)\.", int) == 1,
    ("P17", 2): lambda q: grab(q, r"uses area (\S+)\.") in
        {"0", "1", "0.0.0.0", "0.0.0.1"},
    ("P17", 3): lambda q: in_net(grab(q, r"router-id (\S+)\."),
                                 "10.255.0.0/16"),
    ("P17", 4): lambda q: grab(q, r"default cost (\d+)\.", int)
        <= 100,
    ("P18", 1): lambda q: not (
        "permits protocol ip from any source to any destination"
        in q),
    ("P18", 2): lambda q: grab(q, r"destination port (\d+)\.",
                               int) <= 1024,
    ("P18", 3): lambda q: grab(q, r"has action (\w+)\.") == "deny",
    ("P18", 4): lambda q: grab(q, r"wildcard mask (\S+)\.") in
        {"0.0.0.0", "0.0.0.63", "0.0.0.127", "0.0.0.255"},
    ("P19", 1): lambda q: in_net(grab(q, r"primary address "
                                      r"(\S+)\."), "10.20.0.0/16"),
    ("P19", 2): lambda q: ipaddress.ip_network(
        grab(q, r"IPv6 prefix (\S+)\."), strict=False
        ).network_address in ipaddress.ip_network("fd00:20::/32"),
    ("P19", 3): lambda q: grab(q, r"with (\d+) secondary", int)
        == 0,
    ("P19", 4): lambda q: in_net(grab(q, r"link-local address "
                                      r"(\S+)\."), "fe80::/16"),
    ("P20", 1): lambda q: "without a tag" not in q,
    ("P20", 2): lambda q: grab(q, r"wildcard mask (\S+)\.") in
        {"0.0.0.255", "0.0.255.255"},
    ("P20", 3): lambda q: grab(q, r"ACL named (\S+) is") in
        {"EDGE-IN", "EDGE-OUT", "MGMT-ACCESS"},
    ("P20", 4): lambda q: "without an explicit router-id" not in q,
}

RULE_TEXT_SNIPPETS = {
    ("P15", 1): "primary IPv4 masks are restricted to",
    ("P15", 2): "ip mtu must not exceed 1500",
    ("P15", 3): "at most 2 secondary IPv4",
    ("P15", 4): "helper addresses must be in 10.0.0.0/8",
    ("P16", 1): "static route metrics must not exceed 10",
    ("P16", 2): "static route next hops must be in 10.0.0.0/8",
    ("P16", 3): "static route tags must not exceed 999",
    ("P16", 4): "must not be /32 host routes",
    ("P17", 1): "the OSPF process-id must be 1",
    ("P17", 2): "must use area 0 or area 1",
    ("P17", 3): "router-ids must be in 10.255.0.0/16",
    ("P17", 4): "default costs must not exceed 100",
    ("P18", 1): "no ACE may permit protocol ip from any source",
    ("P18", 2): "permitted destination ports must not exceed 1024",
    ("P18", 3): "lowest-sequence rule of every ACL must be a deny",
    ("P18", 4): "ACE source wildcard masks are restricted to",
    ("P19", 1): "primary IPv4 addresses must come from "
                "10.20.0.0/16",
    ("P19", 2): "IPv6 prefixes must come from fd00:20::/32",
    ("P19", 3): "must not have secondary IPv4 addresses",
    ("P19", 4): "link-local addresses must be in fe80::/16",
    ("P20", 1): "every static route must carry a tag",
    ("P20", 2): "OSPF network wildcard masks are restricted to",
    ("P20", 3): "extended ACL names must come from the approved "
                "set",
    ("P20", 4): "every OSPF process must have an explicit "
                "router-id",
}


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v4" / "rs.jsonl")
    errors = []
    prior = set()
    for fn in ("train", "dev", "test", "benchmark",
               "train_v2_additions", "dev_v2_additions",
               "train_v3_additions", "dev_v3_additions",
               "held_out_v3", "holdout_v4"):
        for r in load_jsonl(CORPUS / f"{fn}.jsonl"):
            prior.add(r["prompt"])
    for fn in ("held_out.jsonl", "records.jsonl"):
        for r in load_jsonl(HERE / fn):
            prior.add(r["prompt"])
    for name in ("pm", "iv_ip", "iv_route", "srte_ip",
                 "srte_acl_ospf"):
        for r in load_jsonl(CORPUS / "parts_v4" / f"{name}.jsonl"):
            prior.add(r["prompt"])
    seen = set()
    for r in records:
        rid = r["id"]
        if r["prompt"] in seen or r["prompt"] in prior:
            errors.append(f"{rid}: prompt collision")
        seen.add(r["prompt"])
        m = re.match(r"P(\d+) rule \((\d)\)",
                     r["fact"]["profile_rule"].replace("P", "P", 1))
        pid = r["fact"]["profile_rule"].split()[0]
        rn = int(re.search(r"rule \((\d)\)",
                           r["fact"]["profile_rule"]).group(1))
        key = (pid, rn)
        header, _, question = r["prompt"].rpartition("\n\n")
        if RULE_TEXT_SNIPPETS[key] not in header:
            errors.append(f"{rid}: header missing rule text for "
                          f"{key}")
        if f"Deployment profile {pid} " not in header:
            errors.append(f"{rid}: header profile id mismatch")
        try:
            expected = CHECKS[key](question)
        except Exception as exc:
            errors.append(f"{rid}: verifier parse failed: {exc}")
            continue
        want_verdict = "allowed" if expected else "not_allowed"
        if r["fact"]["answer"]["verdict"] != want_verdict:
            errors.append(f"{rid}: verdict "
                          f"{r['fact']['answer']['verdict']} != "
                          f"recomputed {want_verdict} for "
                          f"{question!r}")
        want_start = "Yes. " if expected else "No. "
        if not r["completion"].startswith(want_start):
            errors.append(f"{rid}: completion does not start "
                          f"{want_start!r}")
        if f"profile {pid} rule ({rn})" not in r["completion"]:
            errors.append(f"{rid}: completion lacks rule citation")
        if r["validation"] != {"tool": "none",
                               "note": "profile rule, not base "
                                       "schema"}:
            errors.append(f"{rid}: validation block mismatch")
    print(f"checked {len(records)} RS records; {len(errors)} errors")
    for e in errors[:30]:
        print("ERR:", e)
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
