"""Post-hoc upper bound for a deterministic predictor using only the existing IDs."""
import json
from pathlib import Path
import sys
from collections import Counter, defaultdict

from compare import choices
from run import prepare, pipeline, constant, observed, keyed
from suite import cases, canonical
from score import exact


def bound(rows):
    from language import LABELS
    impossible, locked = Counter(), Counter()
    sensitive = 0
    required = defaultdict(list)
    for c in rows.values():
        obj = prepare(c.request)
        drafts = choices(obj)
        sensitive += len(drafts) > 1
        if canonical(c.reference) not in drafts:
            impossible[c.family] += 1
            continue
        if len(drafts) == 1:
            locked[c.family] += 1
            continue
        # Consider a constraint only when the request contains exactly
        # one decision. Trace each line to avoid short-circuit artifacts.
        calls = []
        trace = observed(constant("deny","edit"), calls)
        for line in obj["text"].splitlines():
            pipeline(dict(obj, text=line), trace)
        if len(calls) != 1:
            continue
        task, ids, _ = calls[0]
        labels = LABELS[:7] if task=="policy" else LABELS[7:]
        valid = {label for label in labels if exact(c,pipeline(obj,constant(label,label)))}
        if not valid:
            raise ValueError("unexpected label constraint")
        required[keyed(ids,task)].append(valid)
    collisions = errors = 0
    for group in required.values():
        # One output per distinct symbol sequence, regardless of the request.
        unavoidable = len(group) - max(sum(l in valid for valid in group) for l in LABELS)
        collisions += unavoidable > 0
        errors += unavoidable
    return dict(requests=len(rows), invariant_correct=sum(locked.values()),
                unreachable=dict(impossible), sensitive=sensitive,
                conflicting_sequences=collisions, extra_required_misses=errors,
                upper_bound=len(rows)-sum(impossible.values())-errors)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("python limits.py TRUSTED_RUNNER_DIR")
    sys.path.insert(0,str(Path(sys.argv[1]).resolve(strict=True)))
    print(json.dumps(bound(cases()),indent=2))
