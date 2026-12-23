"""Optional adapter for the NetConfig Mini offline release. No case IDs or gold."""
from pathlib import Path
import sys

from skills import run


def predict(engine, req):
    from switch import port, BASE, PATH, suffix
    task = req["task"]
    if task == "switch":
        entries = [port("1/0/" + i, s["data"], s["voice"], None)
                   for i, s in req["ports"].items()]
        state = {"Cisco-IOS-XE-native:native": {"interface": {"GigabitEthernet": entries}}}
        draft = engine.draft(dict(task="switch", text=req["text"], state=state))["draft"]
        if not draft or set(draft) != {"edits"}:
            return None
        roles = {PATH + suffix["access"]: "data", PATH + suffix["voice"]: "voice"}
        changes = []
        for e in draft["edits"]:
            if e["op"] != "set" or e["target"]["list"] != BASE or e["path"] not in roles:
                return None
            name = e["target"]["key"]["name"]
            if not name.startswith("1/0/"):
                return None
            changes.append([int(name[4:]), roles[e["path"]], e["old"], e["new"]])
        return {"edits": changes}

    draft = engine.draft(dict(task="policy", text=req["text"]))["draft"]
    if not draft:
        return None
    if task == "conflict":
        return {"conflict": draft["conflict"]}
    spec = draft["spec"]
    if task == "permit" and not (spec["waypoint"] or spec["loadbalancing"]):
        return {"permit": bool(spec["reachability"])}
    if task == "via" and len(spec["waypoint"]) == 1:
        return {"via": next(iter(spec["waypoint"].values()))}
    return None


if __name__ == "__main__":
    if len(sys.argv) != 5:
        raise SystemExit("python mini.py TRUSTED_RUNNER_DIR BUILD INPUTS ANSWERS")
    folder = Path(sys.argv.pop(1)).resolve(strict=True)
    sys.path.insert(0, str(folder))
    from engine import Engine
    model = Engine(sys.argv.pop(1))
    run(lambda req: predict(model, req))
