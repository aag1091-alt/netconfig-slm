#!/usr/bin/env python3
"""Build the Tinker-comparison training/eval inputs from the frozen
edge-study v1 data, verifying integrity first.

Checks (any failure aborts):
  * sha256 of ../data/train.jsonl and ../data/dev.jsonl match the
    digests recorded in ../results/corpus.json (PROFILE.md: "Output
    hashes and counts are in results/corpus.json"). Note:
    ../yang-files.sha256 covers the YANG module files only -- it
    carries no data-file entries -- so corpus.json is the study's
    authoritative digest source for the data; if yang-files.sha256
    ever gains a data entry it is cross-checked too.
  * Record counts are exactly 768 train / 192 dev.
  * Every record has exactly the keys {id, prompt, target}; every
    target is exactly {"plan": n} with n an integer in 0..8
    (bools and floats rejected).

Outputs (this directory):
  * train_chat.jsonl -- {"messages": [user=prompt verbatim,
    assistant={"plan": n} serialized deterministically]}, shuffled
    with the run seed. The model input is the PROMPT ONLY: no id, no
    target, no gold field is ever rendered into the user turn. A
    guard asserts the gold serialization {"plan": <n>} never appears
    inside the prompt text itself.
  * dev_inputs.jsonl -- {"id", "prompt"} only.
  * build_summary.json -- counts, plan distribution, file hashes.
"""
from __future__ import annotations

import hashlib
import json
import random
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
STUDY = HERE.parent
SEED = 1234
EXPECTED = {"train": 768, "dev": 192}


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    h.update(p.read_bytes())
    return h.hexdigest()


def manifest_hashes() -> dict[str, str]:
    out = {}
    for line in (STUDY / "yang-files.sha256").read_text().splitlines():
        line = line.strip()
        if not line:
            continue
        digest, name = line.split(None, 1)
        out[name.strip()] = digest
    return out


def load_checked(name: str) -> list[dict]:
    path = STUDY / "data" / f"{name}.jsonl"
    corpus = json.loads((STUDY / "results" / "corpus.json")
                        .read_text())
    want = corpus[name]["digest"]
    got = sha256_file(path)
    if got != want:
        raise SystemExit(
            f"HASH MISMATCH data/{name}.jsonl vs corpus.json: "
            f"got {got}, want {want}")
    extra = manifest_hashes().get(f"data/{name}.jsonl")
    if extra is not None and extra != got:
        raise SystemExit(
            f"HASH MISMATCH data/{name}.jsonl vs yang-files.sha256: "
            f"got {got}, want {extra}")
    if corpus[name]["cases"] != EXPECTED[name]:
        raise SystemExit("corpus.json case count disagrees with "
                         "the frozen study size")
    records = [json.loads(l) for l in path.read_text().splitlines()
               if l.strip()]
    if len(records) != EXPECTED[name]:
        raise SystemExit(
            f"count mismatch for {name}: {len(records)} != "
            f"{EXPECTED[name]}")
    return records


def check_contract(rec: dict, where: str) -> int:
    if set(rec.keys()) != {"id", "prompt", "target"}:
        raise SystemExit(f"{where}: keys {sorted(rec.keys())} != "
                         "id/prompt/target")
    tgt = rec["target"]
    if not isinstance(tgt, dict) or set(tgt.keys()) != {"plan"}:
        raise SystemExit(f"{where}: target is not exactly "
                         f"{{'plan': n}}: {tgt!r}")
    n = tgt["plan"]
    if isinstance(n, bool) or not isinstance(n, int) or not 0 <= n <= 8:
        raise SystemExit(f"{where}: plan out of contract: {n!r}")
    if not isinstance(rec["prompt"], str) or not rec["prompt"]:
        raise SystemExit(f"{where}: prompt missing/not a string")
    return n


def main() -> int:
    train = load_checked("train")
    dev = load_checked("dev")

    chat = []
    dist = Counter()
    for rec in train:
        n = check_contract(rec, f"train {rec.get('id')}")
        gold_ser = json.dumps({"plan": n})
        if gold_ser in rec["prompt"]:
            raise SystemExit(
                f"train {rec['id']}: gold serialization leaks into "
                "the prompt")
        if rec["id"] in rec["prompt"]:
            raise SystemExit(
                f"train {rec['id']}: id leaks into the prompt")
        dist[n] += 1
        chat.append({"messages": [
            {"role": "user", "content": rec["prompt"]},
            {"role": "assistant", "content": gold_ser},
        ]})
    for rec in dev:
        check_contract(rec, f"dev {rec.get('id')}")

    corpus = json.loads((STUDY / "results" / "corpus.json")
                        .read_text())
    want_dist = {int(k): v for k, v in
                 corpus["train"]["codes"].items()}
    if dict(dist) != want_dist:
        raise SystemExit(
            f"train plan distribution {dict(dist)} != corpus.json "
            f"{want_dist}")

    random.Random(SEED).shuffle(chat)
    chat_path = HERE / "train_chat.jsonl"
    with chat_path.open("w") as fh:
        for row in chat:
            fh.write(json.dumps(row) + "\n")

    dev_in_path = HERE / "dev_inputs.jsonl"
    with dev_in_path.open("w") as fh:
        for rec in dev:
            fh.write(json.dumps(
                {"id": rec["id"], "prompt": rec["prompt"]}) + "\n")

    summary = {
        "train_records": len(train),
        "dev_records": len(dev),
        "seed": SEED,
        "train_plan_distribution": {str(k): dist[k]
                                    for k in sorted(dist)},
        "train_jsonl_sha256": sha256_file(STUDY / "data" / "train.jsonl"),
        "dev_jsonl_sha256": sha256_file(STUDY / "data" / "dev.jsonl"),
        "train_chat_sha256": sha256_file(chat_path),
        "dev_inputs_sha256": sha256_file(dev_in_path),
    }
    (HERE / "build_summary.json").write_text(
        json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
