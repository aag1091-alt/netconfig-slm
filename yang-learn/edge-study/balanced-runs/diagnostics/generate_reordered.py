#!/usr/bin/env python3
"""Generate dev_reordered.jsonl — the order.py ALT-reordered dev diagnostic set.

Source of the reordering: commit 33ce7df on main, yang-learn/edge-study/order.py.
order.py does not exist on this branch, so this script extracts order.py and
its sibling modules (scenes, oracle, check, shortcut) from that commit with
`git show` (read-only) into a temp dir and imports them from there.

Soundness gate: scenes.generate('dev') + scenes.render + oracle.expected
must reproduce data/dev.jsonl exactly (ids, prompts byte-for-byte, targets)
for all 192 cases before any reordered record is emitted. The reordered
variant replaces only case['request'] with order.reordered(case); goal,
state and allow are untouched, so gold = oracle.expected(case) carries over
exactly as order.py's own run() computes it.

Usage: python3 generate_reordered.py   (writes dev_reordered.jsonl beside itself)
Requires: git, python3 with numpy importable (shortcut.py imports it).
"""
import json
import subprocess
import sys
import tempfile
from collections import Counter
from hashlib import sha256
from pathlib import Path

COMMIT = "33ce7df"
MODULES = ("scenes.py", "oracle.py", "check.py", "shortcut.py", "order.py")
HERE = Path(__file__).resolve().parent
ES = HERE.parents[1]          # yang-learn/edge-study
REPO = HERE.parents[3]        # repository root


def main():
    tmp = Path(tempfile.mkdtemp(prefix="order_src_"))
    for name in MODULES:
        blob = subprocess.run(
            ["git", "show", f"{COMMIT}:yang-learn/edge-study/{name}"],
            cwd=REPO, capture_output=True, check=True).stdout
        (tmp / name).write_bytes(blob)
    sys.path.insert(0, str(tmp))
    import order
    import scenes
    from oracle import expected

    def load(p):
        return [json.loads(l) for l in Path(p).read_text().splitlines() if l.strip()]

    dev = load(ES / "data/dev.jsonl")
    cases = list(scenes.generate("dev"))
    assert len(cases) == len(dev) == 192

    id_ok = sum(c["id"] == r["id"] for c, r in zip(cases, dev))
    prompt_ok = sum(scenes.render(c) == r["prompt"] for c, r in zip(cases, dev))
    target_ok = sum(expected(c)[0] == r["target"]["plan"] for c, r in zip(cases, dev))
    print(f"reconstruction gate: ids {id_ok}/192, prompts {prompt_ok}/192, targets {target_ok}/192")
    assert (id_ok, prompt_ok, target_ok) == (192, 192, 192), "reconstruction mismatch - STOP"

    out = []
    for c in cases:
        rc = {**c, "request": order.reordered(c)}
        out.append({"id": c["id"], "prompt": scenes.render(rc),
                    "target": {"plan": expected(c)[0]}})

    assert [r["id"] for r in out] == [r["id"] for r in dev]
    assert [r["target"] for r in out] == [r["target"] for r in dev]
    assert Counter(r["target"]["plan"] for r in out) == Counter(r["target"]["plan"] for r in dev)
    for name, path in (("variant_sample", ES / "balanced/data/variant_sample.jsonl"),
                       ("variant_train", ES / "balanced/data/variant_train.jsonl"),
                       ("v1_train", ES / "data/train.jsonl")):
        prompts = {r["prompt"] for r in load(path)}
        overlap = sum(r["prompt"] in prompts for r in out)
        print(f"verbatim prompt overlap vs {name}: {overlap}")
        assert overlap == 0

    out_path = HERE / "dev_reordered.jsonl"
    out_path.write_text("".join(json.dumps(r) + "\n" for r in out))
    print("wrote", out_path)
    print("sha256:", sha256(out_path.read_bytes()).hexdigest())


if __name__ == "__main__":
    main()
