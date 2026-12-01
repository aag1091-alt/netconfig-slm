#!/usr/bin/env python3
"""Independent verifier for the v5 RS part (parts_v5/rs.jsonl,
profiles P23-P28): every verdict is re-evaluated by parsing the
rule text out of the prompt header and the tested value(s) out of
the question, with predicates written here."""
import ipaddress
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
CORPUS = HERE / "corpus"


def load_jsonl(p):
    return [json.loads(l) for l in Path(p).read_text().splitlines()
            if l.strip()] if Path(p).exists() else []


def evaluate(rec) -> bool | None:
    m = re.search(r"Deployment profile (P\d+) \(.*\): (.*?)\.\n\n",
                  rec["prompt"], re.S)
    if not m:
        return None
    rules = dict((int(n), t) for n, t in
                 re.findall(r"\((\d+)\) ([^;]+)", m.group(2)))
    ri = int(rec["fact"]["profile_rule"].split("(")[1].rstrip(")"))
    text = rules[ri]
    q = rec["prompt"].split("\n\n")[-1]
    q = re.sub(r"\(scenario \d+\)", "", q)
    verdict = rec["fact"]["answer"]["verdict"] == "allowed"
    if "falling threshold" in text:
        mm = re.search(r"rising threshold (\d+) and falling "
                       r"threshold (\d+)", q)
        return (float(mm.group(2)) < float(mm.group(1))) == verdict
    if "within fd00::/8" in text:
        mm = re.search(r"prefix ([\da-fA-F:]+/\d+)", q)
        net = ipaddress.ip_network(mm.group(1))
        return (net.network_address in
                ipaddress.ip_network("fd00::/8")) == verdict
    if "prefix lengths" in text:
        mm = re.search(r"/(\d+)\.", q)
        return (int(mm.group(1)) <= 64) == verdict
    if "link-local" in text:
        mm = re.search(r"is ([\da-fA-F:]+)\.", q)
        return (ipaddress.ip_address(mm.group(1)) in
                ipaddress.ip_network("fe80::/10")) == verdict
    if "in 10.0.0.0/8" in text:
        mm = re.search(r"(\d+\.\d+\.\d+\.\d+)", q)
        return (ipaddress.ip_address(mm.group(1)) in
                ipaddress.ip_network("10.0.0.0/8")) == verdict
    if "multiples of 10" in text:
        mm = re.search(r"set to (\d+)", q)
        return (int(mm.group(1)) % 10 == 0) == verdict
    cap = re.search(r"must not exceed (\d+)", text)
    floor = re.search(r"at least (\d+)", text)
    mm = re.search(r"set to (\d+)", q)
    if mm is None:
        return None
    v = float(mm.group(1))
    if cap:
        return (v <= float(cap.group(1))) == verdict
    if floor:
        return (v >= float(floor.group(1))) == verdict
    return None


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v5" / "rs.jsonl")
    errors = []
    seen = set()
    for r in records:
        if r["prompt"] in seen:
            errors.append(f"{r['id']}: internal duplicate prompt")
        seen.add(r["prompt"])
        res = evaluate(r)
        if res is None:
            errors.append(f"{r['id']}: could not re-evaluate")
        elif not res:
            errors.append(f"{r['id']}: verdict re-evaluation "
                          f"failed ({r['fact']['profile_rule']})")
    print(f"rs_v5: {len(records)} checked, {len(errors)} errors")
    for e in errors[:30]:
        print("  ERR", e)
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
