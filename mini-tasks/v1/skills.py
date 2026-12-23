"""Two small rules-only skills. Offline, restricted English, no calls to a model."""
import argparse
import ipaddress
import json
from pathlib import Path
import re


def switch(text, ports):
    """Draft one change. An unsupported instruction returns None."""
    first, sep, rest = text.strip().lower().partition(".")
    patterns = [
        r"(?:set|change) the (?P<f>data|voice) vlan on port (?P<p>\d+) to (?P<n>\d+)",
        r"on port (?P<p>\d+), (?:set|change) the (?P<f>data|voice) vlan to (?P<n>\d+)",
        r"move port (?P<p>\d+) to (?P<f>data|voice) vlan (?P<n>\d+)",
    ]
    match = next((m for rx in patterns if (m := re.fullmatch(rx, first))), None)
    if not match:
        return None
    p, f, n = match["p"], match["f"], int(match["n"])
    if p not in ports or not 1 <= n <= 4094:
        return None
    old = ports[p].get(f)
    if type(old) is not int or not 1 <= old <= 4094:
        return None
    rest = rest.strip().removesuffix(".")
    stop = {"don't change anything", "make no changes", "cancel the whole request"}
    keep = {"", "don't change anything else", "make no other changes"}
    if rest in stop or old == n:
        return {"edits": []}
    if rest not in keep:
        guard = re.fullmatch(r"(?:don't touch|leave|cancel only the work on) port (\d+)(?: alone)?"
                             r"|port (\d+) is protected", rest)
        if not guard:
            return None
        target = guard[1] or guard[2]
        if target not in ports:
            return None
        if target == p:
            return {"edits": []}
    return {"edits": [[int(p), f, old, n]]}


SITE = r"([A-Za-z][A-Za-z0-9_-]*)"
NET = r"(\d+(?:\.\d+){3}/\d+)"


def decision(line):
    m = re.fullmatch(fr"{SITE} (can|cannot) reach {NET}\.?", line, re.I)
    if m:
        return m[1], m[3], m[2].lower() == "can"
    m = re.fullmatch(fr"(allow|permit|deny|block) traffic from {SITE} to {NET}\.?", line, re.I)
    if m:
        return m[2], m[3], m[1].lower() in ("allow", "permit")
    m = re.fullmatch(fr"from {SITE}, {NET} is (reachable|unreachable)\.?", line, re.I)
    if m:
        return m[1], m[2], m[3].lower() == "reachable"
    raise ValueError("unknown grammar")


def policy(task, text):
    if task == "via":
        m = re.fullmatch(fr"(?:traffic )?from {SITE} to {NET} (?:must )?(?:visit|pass through) "
                         fr"{SITE} (then|before|after) {SITE}\.?", text, re.I)
        if not m:
            return None
        ipaddress.IPv4Network(m[2])
        hops = [m[3], m[5]]
        return {"via": hops[::-1] if m[4].lower() == "after" else hops}
    facts = [decision(line) for line in text.splitlines()]
    for _, net, _ in facts:
        ipaddress.IPv4Network(net)
    if task == "permit" and len(facts) == 1:
        return {"permit": facts[0][2]}
    if task == "conflict" and len(facts) == 2:
        a, b = facts
        return {"conflict": a[:2] == b[:2] and a[2] != b[2]}
    return None


def draft(req):
    try:
        if req["task"] == "switch":
            return switch(req["text"], req["ports"])
        return policy(req["task"], req["text"])
    except (KeyError, ValueError, AttributeError, TypeError):
        return None


def run(predict):
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("inputs", type=Path)
    cli.add_argument("answers", type=Path)
    args = cli.parse_args()
    with args.inputs.open("rb") as source, args.answers.open("x", encoding="utf-8") as out:
        for line in source:
            req = json.loads(line)
            key = req.pop("id")
            print(json.dumps({"id": key, "answer": predict(req)}), file=out)


if __name__ == "__main__":
    run(draft)
