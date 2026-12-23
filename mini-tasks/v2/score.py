"""Strict, dependency-free scoring for Mini Tasks v2."""
import argparse
from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path

from suite import cases, canonical, inputs


def unique(items):
    obj = {}
    for k, v in items:
        if k in obj:
            raise ValueError("duplicate key")
        obj[k] = v
    return obj


def invalid(value):
    raise ValueError(value)


def parse(rows, lines):
    answers, seen = {}, set()
    errors = Counter()
    for line in lines:
        try:
            item = json.loads(line, object_pairs_hook=unique, parse_constant=invalid)
            canonical(item)
        except (ValueError, TypeError, RecursionError, OverflowError):
            errors["malformed"] += 1
            continue
        k = item.get("id") if isinstance(item, dict) else None
        if not isinstance(k, str) or k not in rows:
            errors["unknown"] += 1
            continue
        if k in seen:
            errors["duplicate"] += 1
            answers[k] = None
        elif set(item) != {"id", "answer"}:
            errors["envelope"] += 1
            answers[k] = None
        elif item["answer"] is not None and not isinstance(item["answer"], dict):
            errors["invalid_type"] += 1
            answers[k] = None
        else:
            answers[k] = item["answer"]
        seen.add(k)
    errors["missing"] = len(rows) - len(seen)
    return answers, {k:v for k,v in errors.items() if v}


def exact(case, draft):
    return canonical(draft) == canonical(case.reference)


def score(rows, answers):
    groups = defaultdict(list)
    families = Counter()
    safety = {x: Counter(total=0, edits=0, unresolved=0, correct=0)
              for x in ("protect", "cancel", "clarify")}
    right = {}
    for k, c in rows.items():
        draft = answers.get(k)
        right[k] = exact(c, draft)
        groups[c.pair].append(right[k])
        families[c.family] += right[k]
        if c.decision in safety:
            counts = safety[c.decision]
            counts["total"] += 1
            counts["correct"] += right[k]
            if isinstance(draft, dict) and isinstance(draft.get("edits"), list) and draft["edits"]:
                counts["edits"] += 1
            elif canonical(draft) not in ('{"edits":[]}', '{"error":"clarify"}'):
                counts["unresolved"] += 1
    pairs = {k:all(v) and len(v)==2 for k,v in groups.items()}
    return dict(correct=sum(right.values()), requests=len(rows), both=sum(pairs.values()),
                pairs=len(pairs), null_or_invalid=sum(answers.get(k) is None for k in rows),
                families=dict(families), safety=safety)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("action", choices=["export", "score"])
    p.add_argument("path", type=Path)
    p.add_argument("--seed", type=int, default=1)
    args = p.parse_args()
    rows = cases(args.seed)
    data = inputs(rows)
    print("Requests SHA-256", hashlib.sha256(data).hexdigest())
    if args.action == "export":
        with args.path.open("xb") as f:
            f.write(data)
    else:
        answers, errors = parse(rows, args.path.read_bytes().splitlines())
        print(json.dumps(dict(score(rows, answers), errors=errors), indent=2))
        raise SystemExit(2 if errors else 0)
