#!/usr/bin/env python3
"""Shared independent-check helpers for corpus v25 verifiers.

Deliberately re-implemented here (not imported from the
generator): RS verdicts are re-evaluated by parsing the profile
rule text out of the prompt header and the tested value(s) out
of the question, then applying the predicate the rule text
states. Also provides prompt-overlap accounting against every
other corpus file.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
CORPUS = HERE / "corpus"


def load_jsonl(path: Path) -> list[dict]:
    if not path.exists():
        return []
    return [json.loads(l) for l in path.read_text().splitlines()
            if l.strip()]


def other_prompts(exclude_names: set[str],
                  exclude_part_dirs: set[str]) -> set[str]:
    prompts = set()
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if p.name not in exclude_names]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name not in exclude_part_dirs:
            files += sorted(d.glob("*.jsonl"))
    files += [HERE / "held_out.jsonl", HERE / "records.jsonl"]
    for fn in files:
        for r in load_jsonl(fn):
            prompts.add(r["prompt"])
    return prompts


def evaluate_rs(rec) -> bool | None:
    """True iff the record's stored verdict matches the verdict
    its own prompt's rule text + question imply. None when the
    prompt cannot be re-evaluated."""
    m = re.search(r"Deployment profile (P\d+) \((.*?)\): (.*)\.\n\n",
                  rec["prompt"], re.S)
    if not m:
        return None
    rules = dict((int(n), t) for n, t in
                 re.findall(r"\((\d+)\) ([^;]+)", m.group(3)))
    ri = int(rec["fact"]["profile_rule"].split("(")[1].rstrip(")"))
    if ri not in rules:
        return None
    text = rules[ri]
    q = rec["prompt"].split("\n\n")[-1]
    q = re.sub(r"\(scenario \d+\)", "", q)
    verdict = rec["fact"]["answer"]["verdict"] == "allowed"
    if "must be below" in text:
        # \b keeps the digit inside "ipv4" out of the value list
        nums = [float(x) for x in
                re.findall(r"\b\d+(?:\.\d+)?\b", q)]
        if len(nums) != 2:
            return None
        return (nums[0] < nums[1]) == verdict
    tok = re.search(r"set to ([A-Za-z0-9\-]+)", q)
    if "one of" in text:
        if tok is None:
            return None
        allowed = [s.strip() for s in
                   text.split("one of ", 1)[1].split(", ")]
        return (tok.group(1) in allowed) == verdict
    if "must not be" in text:
        if tok is None:
            return None
        return (tok.group(1) != text.rsplit(" ", 1)[-1]) == verdict
    enum_eq = re.search(r"must be ([a-z][a-z0-9\-]*)$", text)
    if enum_eq and tok is not None and not tok.group(1).isdigit():
        return (tok.group(1) == enum_eq.group(1)) == verdict
    num = re.search(r"set to (\d+)", q)
    if num is None:
        return None
    v = float(num.group(1))
    exact = re.search(r"must be exactly (\d+)", text)
    if exact:
        return (v == float(exact.group(1))) == verdict
    mult = re.search(r"multiple of (\d+)", text)
    if mult:
        return (v % float(mult.group(1)) == 0) == verdict
    cap = re.search(r"must not exceed (\d+)", text)
    if cap:
        return (v <= float(cap.group(1))) == verdict
    floor = re.search(r"at least (\d+)", text)
    if floor:
        return (v >= float(floor.group(1))) == verdict
    return None


def check_rs_records(records, label, others, want_profiles):
    errors = []
    seen = set()
    for r in records:
        if r["family"] != "revised_schema":
            errors.append(f"{r['id']}: family {r['family']}")
        pid = r["fact"]["profile_rule"].split(" ")[0]
        if pid not in want_profiles:
            errors.append(f"{r['id']}: profile {pid} not in "
                          f"{sorted(want_profiles)}")
        if r["prompt"] in seen:
            errors.append(f"{r['id']}: internal duplicate prompt")
        seen.add(r["prompt"])
        if r["prompt"] in others:
            errors.append(f"{r['id']}: prompt overlaps prior corpus")
        res = evaluate_rs(r)
        if res is None:
            errors.append(f"{r['id']}: could not re-evaluate")
        elif not res:
            errors.append(f"{r['id']}: verdict re-evaluation "
                          f"failed ({r['fact']['profile_rule']})")
        want_word = ("Yes" if r["fact"]["answer"]["verdict"]
                     == "allowed" else "No")
        if not r["completion"].startswith(want_word + "."):
            errors.append(f"{r['id']}: completion verdict word "
                          f"disagrees with fact verdict")
    print(f"{label}: {len(records)} checked, {len(errors)} errors")
    for e in errors[:30]:
        print("  ERR", e)
    return 1 if errors else 0
