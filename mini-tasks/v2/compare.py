"""Offline attribution. Hold the binding, checks and compiler constant."""
import argparse
import csv
import hashlib
import itertools
import json
from pathlib import Path
import sys

from suite import canonical, cases, inputs
from score import score, exact
from run import prepare, pipeline, observed, constant, lexical, rules, infer, replay, keyed


def choices(obj):
    """Possible drafts varying only label choices. Repeated inputs must agree."""
    from language import LABELS
    calls = []
    parts = [obj] if obj["task"] == "switch" else [
        dict(obj, text=line) for line in obj["text"].splitlines()]
    for part in parts:  # an earlier abstention may otherwise mask a later call
        pipeline(part, observed(constant("deny", "edit"), calls))
    keys = sorted(set(keyed(ids, task) for task, ids, _ in calls))
    if len(keys) > 2:
        raise ValueError("unexpected number of decisions")
    labels = LABELS[:7] if obj["task"] == "policy" else LABELS[7:]
    variants = set()
    for values in itertools.product(labels, repeat=len(keys)):
        table = dict(zip(keys, values))
        variants.add(canonical(pipeline(obj, lambda ids, task: table[keyed(ids, task)])))
    return variants


def delta(rows, a, b):
    wins = losses = changed = 0
    for k,c in rows.items():
        x, y = exact(c, a[k]), exact(c, b[k])
        wins += x and not y
        losses += y and not x
        changed += canonical(a[k]) != canonical(b[k])
    return dict(wins=wins, losses=losses, changed=changed)


def controls(objects):
    from language import LABELS
    base = {k:pipeline(o, rules, "rule") for k,o in objects.items()}
    lex = {k:pipeline(o, lexical) for k,o in objects.items()}
    answers = {"rules":base, "lexical":lex}
    for p, s in itertools.product(LABELS[:7], LABELS[7:]):
        answers[f"{p}/{s}"] = {k:pipeline(o, constant(p,s)) for k,o in objects.items()}
    return answers


def write_csv(path, data):
    with path.open("x", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(data[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(data)


def summary(name, rows, ans, variants, controls, best):
    r = score(rows, ans)
    record = dict(system=name, exact=r["correct"], pairs=r["both"],
                  nulls=r["null_or_invalid"], **dict(sorted(r["families"].items())))
    for key, v in r["safety"].items():
        record[key+"_edits"] = v["edits"]
        record[key+"_unresolved"] = v["unresolved"]
    record["missed_edits"] = sum(c.decision=="edit" and not exact(c,ans[k]) for k,c in rows.items())
    record["sensitive_correct"] = sum(len(variants[k])>1 and exact(c,ans[k]) for k,c in rows.items())
    for label, ref in [("rules","rules"), ("fixed","deny/edit"), ("lex","lexical"), ("best",best)]:
        for key, count in delta(rows,ans,controls[ref]).items():
            record[label+"_"+key] = count
    return record


def evaluate(rows, builds, load, dest, audit=None):
    dest.mkdir(exist_ok=False)
    objects = {k:prepare(c.request) for k,c in rows.items()}
    variants = {k:choices(o) for k,o in objects.items()}
    fixed = controls(objects)
    const = {n:score(rows,a)["correct"] for n,a in fixed.items() if "/" in n}
    best = max(const, key=const.get)
    print("Best descriptive constants", [n for n,v in const.items() if v==const[best]], const[best])
    def summarize(name, answers):
        return summary(name, rows, answers, variants, fixed, best)
    scores = [summarize(n, a) for n, a in fixed.items()]
    family_rows, traces = [], []
    for name in builds:
        engine = load(name)
        name = engine.cfg["key"]
        answers, calls = {}, {}
        for k, obj in objects.items():
            answers[k], calls[k] = infer(engine, obj)
            if (canonical(answers[k]) not in variants[k] or
                    canonical(answers[k]) != canonical(replay(obj, calls[k]))):
                raise ValueError("control path differs from deployed inference")
        rec = summarize(name, answers)
        scores.append(rec)
        print(name, rec["exact"], rec["pairs"], rec["lex_wins"], rec["lex_losses"], flush=True)
        if audit:
            audit(name, rows, answers, calls, fixed, variants)
        for family in sorted({c.family for c in rows.values()}):
            sub = {k:c for k,c in rows.items() if c.family == family}
            called = [k for k in sub if calls[k]]
            sensitive = [k for k in sub if len(variants[k]) > 1]
            reachable = [k for k,c in sub.items() if canonical(c.reference) in variants[k]]
            item = dict(system=name, family=family, requests=len(sub), called=len(called),
                        sensitive=len(sensitive), reachable=len(reachable),
                        exact=sum(exact(c,answers[k]) for k,c in sub.items()),
                        pairs=score(sub,answers)["both"])
            for label, base in [("fixed","deny/edit"), ("rules","rules"), ("lex","lexical")]:
                item.update({label+"_"+t:n for t,n in delta(sub, answers, fixed[base]).items()})
            family_rows.append(item)
        # Compare learned choices across builds without releasing individual responses.
        traces.append((name,answers,calls))
    pairs = []
    for (a,x,t),(b,y,u) in itertools.combinations(traces,2):
        pairs.append(dict(first=a,second=b,**delta(rows,x,y),
                          different_traces=sum(t[k]!=u[k] for k in t)))
    write_csv(dest/"systems.csv",scores)
    if family_rows:
        write_csv(dest/"families.csv",family_rows)
    if pairs:
        write_csv(dest/"agreement.csv",pairs)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("runner",type=Path)
    p.add_argument("out",type=Path)
    p.add_argument("builds",nargs="*")
    args = p.parse_args()
    sys.path.insert(0,str(args.runner.resolve(strict=True)))
    rows = cases()
    print("Requests SHA-256",hashlib.sha256(inputs(rows)).hexdigest())
    if args.builds:
        from engine import Engine
    evaluate(rows, args.builds, lambda k: Engine(k), args.out)
