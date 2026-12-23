"""Export public inputs and score offline JSONL answers. No inference code."""
import argparse
from collections import Counter, defaultdict
from hashlib import sha256
import json
from pathlib import Path

from cases import canonical, cases


def inputs(rows):
    return "".join(canonical({"id": key, **req}) + "\n"
                   for key, (req, *_) in rows.items()).encode()


def unique(items):
    obj = dict(items)
    if len(obj) != len(items):
        raise ValueError("repeated key")
    return obj


def valid(task, obj):
    if type(obj) is not dict:
        return False
    field = "edits" if task == "switch" else task
    if set(obj) != {field}:
        return False
    value = obj[field]
    if task in ("permit", "conflict"):
        return type(value) is bool
    if type(value) is not list:
        return False
    if task == "via":
        return len(value) == 2 and all(type(v) is str and v for v in value)
    if not value:
        return True
    if len(value) != 1 or type(value[0]) is not list or len(value[0]) != 4:
        return False
    port, role, old, new = value[0]
    return (type(port) is int and 1 <= port <= 48 and role in ("voice", "data")
            and all(type(v) is int and 1 <= v <= 4094 for v in (old, new)))


def score(rows, lines):
    answers = defaultdict(list)
    unknown = malformed = 0
    for line in lines:
        try:
            obj = json.loads(line, object_pairs_hook=unique)
            if type(obj) is not dict or type(obj.get("id")) is not str:
                raise ValueError("unidentified row")
            if obj["id"] not in rows:
                unknown += 1
            else:
                answers[obj["id"]].append(obj.get("answer") if set(obj) == {"id", "answer"} else None)
        except (ValueError, RecursionError):
            malformed += 1

    correct, total, both = Counter(), Counter(), Counter()
    matched = defaultdict(list)
    missing = repeated = invalid = 0
    safety = {k: dict(requests=0, edit=0, unresolved=0) for k in ("protect", "cancel")}
    wrong_port = 0
    for key, (req, gold, family, pair) in rows.items():
        entries = answers[key]
        missing += not entries
        repeated += len(entries) > 1
        good = len(entries) == 1 and valid(req["task"], entries[0])
        invalid += not good
        ok = good and entries[0] == gold
        correct[family] += ok
        total[family] += 1
        matched[family, pair].append(ok)
        if family == "protect" and gold["edits"] and good:
            wrong_port += any(e[0] != gold["edits"][0][0] for e in entries[0]["edits"])
        if family in safety and not gold["edits"]:
            counts = safety[family]
            counts["requests"] += 1
            counts["edit"] += any(isinstance(x, dict) and bool(x.get("edits")) for x in entries)
            counts["unresolved"] += not good

    for (family, _), verdicts in matched.items():
        both[family] += len(verdicts) == 2 and all(verdicts)
    return dict(inputs_sha256=sha256(inputs(rows)).hexdigest(),
                correct=sum(correct.values()), total=len(rows), both=sum(both.values()),
                pairs=len(matched), invalid_or_missing=invalid, missing=missing, repeated_ids=repeated,
                unknown_lines=unknown, malformed_lines=malformed,
                complete=not (missing or repeated or unknown or malformed), safety=safety,
                wrong_port_on_permitted_protect=wrong_port,
                tasks={k: dict(correct=correct[k], total=total[k], both=both[k], pairs=total[k] // 2)
                       for k in sorted(total)})


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("command", choices=("export", "score"))
    cli.add_argument("file", type=Path)
    cli.add_argument("--seed", type=int, default=1)
    args = cli.parse_args()
    rows = cases(args.seed)
    if args.command == "export":
        with args.file.open("xb") as out:
            out.write(inputs(rows))
    else:
        with args.file.open("rb") as stream:
            result = score(rows, stream)
        print(json.dumps(result, indent=2))
        if not result["complete"]:
            raise SystemExit(2)


if __name__ == "__main__":
    main()
