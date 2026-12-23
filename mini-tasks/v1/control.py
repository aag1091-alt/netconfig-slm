"""Use the Mini parser and guards with fixed choices, without loading weights."""
import json
from pathlib import Path
import sys

from mini import predict
from skills import run


class Fixed:
    def __init__(self, policy):
        self.policy = policy

    def pick(self, ids, task):
        return self.policy if task == "policy" else "edit"

    def draft(self, obj):
        from revision_c import routing, switching, unpack
        if obj["task"] == "policy":
            return {"draft": routing(obj["text"], self.pick, "hybrid")}
        text = "Return a typed edit.\n\nEdit: " + obj["text"].strip()
        cmd = unpack(text + "\n\nState:\n" + json.dumps(obj["state"]))
        return {"draft": switching(cmd, self.pick, "hybrid")}


if __name__ == "__main__":
    if len(sys.argv) != 5 or sys.argv[2] not in ("permit", "deny"):
        raise SystemExit("python control.py TRUSTED_RUNNER_DIR permit|deny INPUTS ANSWERS")
    sys.path.insert(0, str(Path(sys.argv.pop(1)).resolve(strict=True)))
    control = Fixed(sys.argv.pop(1))
    run(lambda req: predict(control, req))
