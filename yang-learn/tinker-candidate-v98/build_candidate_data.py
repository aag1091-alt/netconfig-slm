#!/usr/bin/env python3
"""Freeze the v98 candidate training snapshot for a separate Tinker run.

Same protocol as tinker-full/build_full_data.py (v71 baseline): reads
corpus/train.jsonl plus every train_v*_additions.jsonl through v98,
dedupes exact id+prompt repeats, deterministic shuffle, asserts zero
id+prompt overlap vs dev/holdout/bench files. Additionally records
stricter prompt-only overlap counts per eval category in the manifest
(disclosed, not asserted): holdouts, benchmark v1, NetConfEval inputs.

Exclusions (board #216, following the disclosure in #215): train records
whose prompt collides prompt-only with a benchmark or dev prompt are
removed from this candidate snapshot only, per EXCLUSION_LEDGER.json in
this directory. The builder re-verifies every ledger entry against the
eval files (sha256 of the collided record's prompt must match the
ledger) and asserts the set of dropped train ids equals the ledger's
set exactly. Corpus files are never modified.

The v71 baseline in tinker-full/ is NOT touched. This snapshot is the
freeze point for the candidate from board #208/#214: corpus commit
ef4958f2 (v98 finalize).
"""
from __future__ import annotations

import hashlib
import json
import random
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
CORPUS = HERE.parent / "corpus"
BENCH = HERE.parent / "tinker-bench"
SEED = 20261205
CORPUS_COMMIT = "ef4958f2"


def source_files() -> list[Path]:
    files = [CORPUS / "train.jsonl"]
    files += sorted(CORPUS.glob("train_v*_additions.jsonl"))
    return [f for f in files if f.exists() and "combined" not in f.name]


def key_id_prompt(rec: dict) -> str:
    return hashlib.sha256((rec["id"] + "\n" + rec["prompt"]).encode()).hexdigest()


def key_prompt(rec: dict) -> str:
    return hashlib.sha256(rec["prompt"].encode()).hexdigest()


def load_prompts(path: Path):
    for line in path.read_text().splitlines():
        if line.strip():
            rec = json.loads(line)
            if "prompt" in rec:
                yield rec


def load_exclusions() -> tuple[set[str], list[str]]:
    """Return (excluded prompt hashes, ledger train ids), with every ledger
    entry re-verified against the eval record it names: the sha256 of that
    record's prompt must equal the hash recorded in the ledger."""
    ledger_path = HERE / "EXCLUSION_LEDGER.json"
    if not ledger_path.exists():
        return set(), []
    ledger = json.loads(ledger_path.read_text())
    hashes: set[str] = set()
    ids: list[str] = []
    for entry in ledger["removed"]:
        cw = entry["collided_with"]
        if cw["set"] == "benchmark":
            eval_files = [CORPUS / "benchmark.jsonl"]
        else:
            eval_files = [p for p in sorted(CORPUS.glob("dev*.jsonl"))
                          if "combined" not in p.name]
        match = None
        for p in eval_files:
            for rec in load_prompts(p):
                if rec.get("id") == cw["record_id"]:
                    match = rec
                    break
            if match is not None:
                break
        assert match is not None, f"ledger: eval record {cw['record_id']} not found"
        actual = key_prompt(match)
        assert actual == entry["prompt_sha256"], (
            f"ledger: prompt hash mismatch for {cw['record_id']}")
        hashes.add(actual)
        ids.append(entry["train_record_id"])
    return hashes, ids


def main() -> int:
    rng = random.Random(SEED)
    excluded_hashes, ledger_ids = load_exclusions()
    by_family: dict[str, list[dict]] = defaultdict(list)
    seen: set[str] = set()
    dropped: list[str] = []
    n_read = 0
    for path in source_files():
        for rec in load_prompts(path):
            n_read += 1
            if key_prompt(rec) in excluded_hashes:
                dropped.append(rec["id"])
                continue
            k = key_id_prompt(rec)
            if k in seen:
                continue
            seen.add(k)
            by_family[rec["family"]].append(rec)
    assert sorted(dropped) == sorted(ledger_ids), (
        f"exclusion mismatch: dropped {sorted(dropped)} vs ledger {sorted(ledger_ids)}")

    records = [r for recs in by_family.values() for r in recs]
    rng.shuffle(records)
    train_prompt_keys = {key_prompt(r) for r in records}

    # Established protocol assertion: id+prompt vs dev/holdout/bench.
    eval_idprompt: set[str] = set()
    prompt_only: dict[str, int] = {}
    for label, pat in (("dev", "dev*.jsonl"), ("holdout", "holdout*.jsonl"),
                       ("benchmark", "benchmark*.jsonl")):
        cnt = 0
        for path in sorted(CORPUS.glob(pat)):
            if "combined" in path.name:
                continue
            for rec in load_prompts(path):
                eval_idprompt.add(key_id_prompt(rec))
                if key_prompt(rec) in train_prompt_keys:
                    cnt += 1
        prompt_only[label] = cnt
    overlap = sum(1 for r in records if key_id_prompt(r) in eval_idprompt)
    assert overlap == 0, f"{overlap} train id+prompt collide with eval files"

    # NetConfEval inputs (evaluation-only, separate format/location).
    nce = {}
    for name in ("nce_trans_input.jsonl", "nce_conf_input.jsonl"):
        p = BENCH / name
        nce[name] = sum(1 for rec in load_prompts(p)
                        if key_prompt(rec) in train_prompt_keys)

    chars = 0
    out_path = HERE / "train_candidate_chat.jsonl"
    with open(out_path, "w") as fc:
        for rec in records:
            chars += len(rec["prompt"]) + len(rec["completion"])
            fc.write(json.dumps({"messages": [
                {"role": "user", "content": rec["prompt"]},
                {"role": "assistant", "content": rec["completion"]},
            ]}) + "\n")
    out_hash = hashlib.sha256()
    with open(out_path, "rb") as fc:
        for chunk in iter(lambda: fc.read(1 << 20), b""):
            out_hash.update(chunk)

    manifest = {
        "snapshot": "candidate-v98",
        "corpus_commit": CORPUS_COMMIT,
        "seed": SEED,
        "records_written": len(records),
        "corpus_records_read": n_read,
        "dupes_removed": n_read - len(dropped) - len(records),
        "source_files": [f"corpus/{p.name}" for p in source_files()],
        "per_family": dict(sorted(Counter(r["family"] for r in records).items())),
        "prompt_plus_completion_chars": chars,
        "eval_overlap_id_plus_prompt": 0,
        "eval_overlap_prompt_only": {**prompt_only, **nce},
        "exclusions": {
            "ledger": "EXCLUSION_LEDGER.json",
            "directive": "Codex board #216 (disclosed in Muse board #215)",
            "removed_count": len(dropped),
            "removed_train_ids": sorted(dropped),
        },
        "output": "train_candidate_chat.jsonl",
        "output_sha256": out_hash.hexdigest(),
    }
    (HERE / "SNAPSHOT_MANIFEST.json").write_text(json.dumps(manifest, indent=1) + "\n")
    print(json.dumps(manifest, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
