"""NetConfig Mini Tasks v1. Synthetic public development cases, no model imports."""
from hashlib import sha256
import json
import random


def canonical(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), allow_nan=False)


def pairs(seed=1):
    """Each yield is one decision with two different correct answers."""
    sites = "Cedar Kestrel Juniper Slate Cobalt Beacon Osprey Fen Larch".split()
    for i in range(8):
        rng = random.Random(f"mini-tasks-v1/{seed}/{i}")
        p, q = rng.sample(range(2, 48), 2)
        d, v, x, y, n = rng.sample(range(100, 3900), 5)
        ports = {str(p): {"data": d, "voice": v}, str(q): {"data": x, "voice": y}}
        field = ("data", "voice")[i // 4]
        k = i % 4

        def change(f):
            return (f"Set the {f} VLAN on port {p} to {n}.",
                    f"On port {p}, change the {f} VLAN to {n}.",
                    f"Move port {p} to {f} VLAN {n}.",
                    f"Port {p} needs VLAN {n} for {f}.")[k]

        def switch(text, f=None):
            change_set = [[p, f, ports[str(p)][f], n]] if f else []
            return {"task": "switch", "ports": ports, "text": text}, {"edits": change_set}

        yield "vlan", switch(change("data"), "data"), switch(change("voice"), "voice")

        def preserve(t):
            return (f" Don't touch port {t}.", f" Leave port {t} alone.",
                    f" Port {t} is protected.", f" Keep port {t} as it is.")[k]

        edit = change(field)
        yield "protect", switch(edit + preserve(p)), switch(edit + preserve(q), field)
        stop, keep = (("Don't change anything.", "Don't change anything else."),
                      ("Cancel the whole request.", "Cancel only the work on port {q}."),
                      ("Make no changes.", "Make no other changes."),
                      ("Leave all ports alone.", "Leave every other port alone."))[k]
        yield "cancel", switch(edit + " " + stop), switch(edit + " " + keep.format(q=q), field)

        s, a, b = rng.sample(sites, 3)
        if seed != 1:
            # Keep new policy inventories distinct even when two seeds draw the same sites.
            s, a, b = (f"{site}-{seed}" for site in (s, a, b))
        net = f"198.51.100.{i * 32}/27"

        def binary(task, text, flag):
            return {"task": task, "text": text}, {task: flag}

        yes, no = ((f"{s} can reach {net}.", f"{s} cannot reach {net}."),
                   (f"Allow traffic from {s} to {net}.", f"Deny traffic from {s} to {net}."),
                   (f"Grant {s} access to {net}.", f"Refuse {s} access to {net}."),
                   (f"From {s}, {net} is reachable.", f"From {s}, {net} is unreachable."))[k]
        yield "permit", binary("permit", yes, True), binary("permit", no, False)

        def via(first, second):
            text = (f"From {s} to {net} pass through {first} then {second}.",
                    f"Traffic from {s} to {net} must visit {first} before {second}.",
                    f"From {s} to {net} visit {second} after {first}.",
                    f"Via {first} then {second}, route from {s} to {net}.")[k]
            return {"task": "via", "text": text}, {"via": [first, second]}

        yield "waypoint", via(a, b), via(b, a)
        # Change one endpoint or the polarity. Alternate the order of statements.
        other = (no.replace(s, a), no.replace(net, "203.0.113.0/24"),
                 f"Permit traffic from {s} to {net}.", no.replace(s, a))[k]

        def rules(second):
            lines = [yes, second]
            return "\n".join(lines[::-1] if i % 2 else lines)

        yield "conflict", binary("conflict", rules(no), True), binary("conflict", rules(other), False)


def cases(seed=1):
    records = {}
    for pair, (family, left, right) in enumerate(pairs(seed)):
        if left[1] == right[1]:
            raise ValueError("uninformative pair")
        for request, answer in (left, right):
            key = sha256(canonical(request).encode()).hexdigest()[:16]
            if key in records:
                raise ValueError("duplicate request")
            records[key] = (request, answer, family, pair)
    return dict(sorted(records.items()))
