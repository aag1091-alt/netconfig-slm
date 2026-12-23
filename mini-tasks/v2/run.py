"""Run one Mini build or a control on unlabeled requests. No scorer imports."""
import argparse
import json
from pathlib import Path
import sys


def prepare(req):
    from switch import port
    if req["task"] == "policy":
        return dict(task="policy", text=req["text"])
    if req["task"] != "switch":
        raise ValueError("unknown task")
    entries = [port("1/0/" + k, row["data"], row["voice"], None)
               for k, row in req["ports"].items()]
    state = {"Cisco-IOS-XE-native:native": {"interface": {"GigabitEthernet": entries}}}
    return dict(task="switch", text=req["text"], state=state)


def pipeline(obj, pick, mode="hybrid"):
    from revision_c import routing, switching, unpack
    if obj["task"] == "policy":
        return routing(obj["text"], pick, mode)
    text = "Return a typed edit.\n\nEdit: " + obj["text"].strip()
    cmd = unpack(text + "\n\nState:\n" + json.dumps(obj["state"]))
    return switching(cmd, pick, mode)


def rules(ids, task):
    raise AssertionError("rules-only control attempted prediction")


def constant(policy, switch):
    return lambda ids, task: policy if task == "policy" else switch


def lexical(ids, task):
    """Handwritten fallback using only the very same symbols as the adapter."""
    from language import VOC
    seq = [VOC[i] for i in ids]
    if task == "policy":
        if "num" in seq:
            return "balance"
        if seq.count("site") > 1:
            positions = [i for i, t in enumerate(seq) if t == "site"]
            for n, i in enumerate(positions):
                if seq[i-1] in ("from", "source", "by"):
                    return "src" + str(n)
            last = "via" in seq and seq.index("via") < positions[0]
            return "src" + str(len(positions)-1 if last else 0)
        return "deny" if set(seq) & {"deny", "not", "no", "without"} else "permit"
    if "maybe" in seq or "which" in seq:
        return "clarify"
    if "other" in seq and seq.count("target") == 1:
        return "edit"
    if "stop" in seq or "nothing" in seq and "else" not in seq:
        return "cancel"
    if seq.count("target") > 1 and set(seq) & {"protect", "keep", "leave", "never", "not"}:
        return "preserve"
    return "edit"


def keyed(ids, task):
    return task, tuple(ids)


def observed(pick, calls):
    def trace(ids, task):
        choice = pick(ids, task)
        calls.append([task, list(ids), choice])
        return choice
    return trace


def infer(engine, obj):
    original = engine.pick
    calls = []
    try:
        engine.pick = observed(original, calls)
        answer = engine.draft(obj)["draft"]
    finally:
        engine.pick = original
    return answer, calls


def replay(obj, calls, mode="hybrid"):
    lookup = {(t, tuple(ids)): label for t, ids, label in calls}
    return pipeline(obj, lambda ids, task: lookup[keyed(ids, task)], mode)


def emit(src, dst, engine=None, control=None):
    with Path(src).open("rb") as requests, Path(dst).open("xb") as out:
        for line in requests:
            req = json.loads(line)
            uid = req.pop("id")
            obj = prepare(req)
            if engine is not None:
                answer, _ = infer(engine, obj)
            elif control == "rules":
                answer = pipeline(obj, rules, "rule")
            elif control == "lexical":
                answer = pipeline(obj, lexical)
            else:
                answer = pipeline(obj, constant(control, "edit"))
            out.write((json.dumps(dict(id=uid, answer=answer), sort_keys=True)+"\n").encode())


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("runner", type=Path)
    p.add_argument("system", help="Mini build, rules, lexical, deny or permit")
    p.add_argument("inputs")
    p.add_argument("answers")
    args = p.parse_args()
    sys.path.insert(0, str(args.runner.resolve(strict=True)))
    if args.system in ("rules", "lexical", "deny", "permit"):
        emit(args.inputs, args.answers, control=args.system)
    else:
        from engine import Engine
        emit(args.inputs, args.answers, engine=Engine(args.system))
