#!/usr/bin/env python3
"""Shared independent-check helpers for corpus v122 verifiers.

Deliberately re-implemented here (not imported from the generator
or from gen_corpus_v4): prompt-overlap accounting, yangson
re-validation of the on-disk instance files via
validate_instances.py, and a transparent-path applier for the
SR/TE apply-check.
"""
from __future__ import annotations

import json
import subprocess
import sys
from copy import deepcopy
from pathlib import Path

HERE = Path(__file__).resolve().parent
CORPUS = HERE / "corpus"
BUNDLE = HERE.parent.parent / "bundles" / "xe-2621"
LIBRARY = HERE / "scoped-library.json"


def load_jsonl(path: Path) -> list[dict]:
    if not path.exists():
        return []
    return [json.loads(l) for l in path.read_text().splitlines()
            if l.strip()]


def prior_prompts(exclude_names: set[str]) -> set[str]:
    prompts = set()
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if p.name not in exclude_names]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v122":
            files += sorted(d.glob("*.jsonl"))
    files += [HERE / "held_out.jsonl", HERE / "records.jsonl"]
    for fn in files:
        for r in load_jsonl(fn):
            prompts.add(r["prompt"])
    return prompts


def yangson_verdicts(instance_files: list[Path]) -> dict[str, dict]:
    """Run the standalone yangson validator once over all files."""
    out: dict[str, dict] = {}
    chunk = 200
    for i in range(0, len(instance_files), chunk):
        part = instance_files[i:i + chunk]
        proc = subprocess.run(
            [sys.executable, str(HERE / "validate_instances.py"),
             "--bundle", str(BUNDLE), "--library", str(LIBRARY)]
            + [str(p) for p in part],
            capture_output=True, text=True, check=True)
        for line in proc.stdout.splitlines():
            if line.strip():
                v = json.loads(line)
                out[v["file"]] = v
    return out


def _child_key(node: dict, seg: str) -> str:
    if seg in node:
        return seg
    for k in node:
        if k.endswith(":" + seg):
            return k
    return seg


def _select_entry(lst: list, key: dict) -> dict:
    for entry in lst:
        if all(entry.get(k) == v for k, v in key.items()):
            return entry
    raise KeyError(f"no entry for {key}")


def apply_edits(state: dict, edits: list[dict]) -> dict:
    """Independent transparent-path applier (v122 edit shapes).

    Re-implemented with keys-based list selection (the v26/v52
    verifier precedent): walking the transparent path, whenever
    the current node is a list the entry is selected by the
    edit's keys dict for that list path."""
    state = deepcopy(state)
    root_key = next(iter(state))
    root = state[root_key]
    for e in edits:
        segs = [s for s in e["path"].split("/") if s][1:]
        keys = e.get("keys", {})
        op = e["op"]
        if op in ("add_entry", "remove_entry"):
            node = root
            acc = "/native"
            for seg in segs[:-1]:
                if isinstance(node, list):
                    node = _select_entry(node, keys[acc])
                node = node[_child_key(node, seg)]
                acc += "/" + seg
            if isinstance(node, list):
                node = _select_entry(node, keys[acc])
            lk = _child_key(node, segs[-1])
            lst = node.setdefault(lk, [])
            if op == "add_entry":
                lst.append(deepcopy(e["new"]))
            else:
                key = e["target"]["key"]
                lst[:] = [x for x in lst
                          if not all(x.get(k) == v
                                     for k, v in key.items())]
        else:
            node = root
            acc = "/native"
            for seg in segs[:-1]:
                if isinstance(node, list):
                    node = _select_entry(node, keys[acc])
                k = _child_key(node, seg)
                if k not in node:
                    node[k] = {}
                node = node[k]
                acc += "/" + seg
            if isinstance(node, list):
                node = _select_entry(node, keys[acc])
            leaf = segs[-1]
            if op == "set":
                node[leaf] = deepcopy(e["new"])
            elif op == "unset":
                node.pop(leaf, None)
            else:
                raise ValueError(op)
    return state


def check_records(records: list[dict], own_prompts_label: str,
                  extra_prompt_sets: dict[str, set[str]]) -> int:
    """Returns error count; prints one line per error."""
    errors = 0
    seen: set[str] = set()
    for r in records:
        if r["prompt"] in seen:
            print(f"ERROR {r['id']}: duplicate prompt inside "
                  f"{own_prompts_label}")
            errors += 1
        seen.add(r["prompt"])
        for label, prompts in extra_prompt_sets.items():
            if r["prompt"] in prompts:
                print(f"ERROR {r['id']}: prompt overlaps {label}")
                errors += 1
    # collect instance files and re-validate with yangson
    jobs: dict[str, tuple[dict, str]] = {}
    files: list[Path] = []
    for r in records:
        if r["family"] == "instance_validity":
            p = CORPUS / r["fact"]["instance_file"]
            jobs[p.name] = (r, "instance")
            files.append(p)
        elif r["family"] in ("state_reconstruction", "typed_edit"):
            for role in ("before", "after"):
                p = CORPUS / r["fact"][f"{role}_file"]
                jobs[p.name] = (r, role)
                files.append(p)
    verdicts = yangson_verdicts(files)
    done_srte: set[str] = set()
    for name, (r, role) in jobs.items():
        v = verdicts.get(name, {})
        if r["family"] == "instance_validity":
            intended = r["fact"]["intended_verdict"]
            if v.get("verdict") != intended:
                print(f"ERROR {r['id']}: yangson verdict "
                      f"{v.get('verdict')} != intended {intended}")
                errors += 1
            elif intended == "invalid":
                detail = v.get("detail") or ""
                if r["fact"]["expected_node"] not in detail:
                    print(f"ERROR {r['id']}: expected node "
                          f"{r['fact']['expected_node']} not in "
                          f"yangson detail {detail[:120]}")
                    errors += 1
        else:
            if v.get("verdict") != "valid":
                print(f"ERROR {r['id']}: {role} state yangson "
                      f"verdict {v.get('verdict')} "
                      f"({(v.get('detail') or '')[:120]})")
                errors += 1
            if r["id"] not in done_srte:
                done_srte.add(r["id"])
                before = json.loads(
                    (CORPUS / r["fact"]["before_file"]).read_text())
                after = json.loads(
                    (CORPUS / r["fact"]["after_file"]).read_text())
                try:
                    applied = apply_edits(before, r["fact"]["edits"])
                    if applied != after:
                        print(f"ERROR {r['id']}: apply-check "
                              f"mismatch (independent applier)")
                        errors += 1
                except Exception as exc:
                    print(f"ERROR {r['id']}: apply-check raised "
                          f"{exc}")
                    errors += 1
    return errors
