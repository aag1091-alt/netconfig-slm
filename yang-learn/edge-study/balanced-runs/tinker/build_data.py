#!/usr/bin/env python3
"""Build the Tinker balanced-variant training/eval inputs from the
balanced data in ../balanced/data/, verifying integrity first.

This mirrors tinker-comparison/build_data.py exactly, with the data
source changed to the balanced variant (Track B, commit 4cc2a84a).
Checks (any failure aborts):
  * sha256 of ../balanced/data/variant_train.jsonl and
    ../balanced/data/variant_sample.jsonl match the digests recorded
    in ../balanced/REPORT.md (and in the run's tasking).
  * Record counts are exactly 768 train / 192 sample.
  * Every record has exactly the keys {id, prompt, target}; every
    target is exactly {"plan": n} with n an integer in 0..8
    (bools and floats rejected).
  * The train/sample plan distributions equal the v1 study's
    distributions (the variant preserves them by construction).

Outputs (this directory):
  * train_chat.jsonl -- {"messages": [user=prompt verbatim,
    assistant={"plan": n} serialized deterministically]}, shuffled
    with the run seed. The model input is the PROMPT ONLY: no id, no
    target, no gold field is ever rendered into the user turn. A
    guard asserts the gold serialization {"plan": <n>} never appears
    inside the prompt text itself.
  * sample_inputs.jsonl -- {"id", "prompt"} only.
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
STUDY = HERE.parents[1]
DATA = STUDY / "balanced" / "data"
SEED = 1234
EXPECTED = {"variant_train": 768, "variant_sample": 192}
DIGESTS = {
    "variant_train":
        "c26c0373dbc40f02b64b7033b5a5f009d4a000634fb10f10f6d4e8d1bfa00edb",
    "variant_sample":
        "49ce725c3fb8037e428f103e861e9909720749ab952fa9f5ad6c835116a4a425",
}
EXPECTED_DIST = {
    "variant_train": {0: 64, 1: 64, 2: 96, 3: 96, 4: 64, 5: 64,
                      6: 96, 7: 96, 8: 128},
    "variant_sample": {0: 16, 1: 16, 2: 24, 3: 24, 4: 16, 5: 16,
                       6: 24, 7: 24, 8: 32},
}


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    h.update(p.read_bytes())
    return h.hexdigest()


def load_checked(name: str) -> list[dict]:
    path = DATA / f"{name}.jsonl"
    got = sha256_file(path)
    if got != DIGESTS[name]:
        raise SystemExit(
            f"HASH MISMATCH balanced/data/{name}.jsonl: "
            f"got {got}, want {DIGESTS[name]}")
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
    train = load_checked("variant_train")
    sample = load_checked("variant_sample")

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
    sdist = Counter()
    for rec in sample:
        sdist[check_contract(rec, f"sample {rec.get('id')}")] += 1

    if dict(dist) != EXPECTED_DIST["variant_train"]:
        raise SystemExit(
            f"train plan distribution {dict(dist)} != expected "
            f"{EXPECTED_DIST['variant_train']}")
    if dict(sdist) != EXPECTED_DIST["variant_sample"]:
        raise SystemExit(
            f"sample plan distribution {dict(sdist)} != expected "
            f"{EXPECTED_DIST['variant_sample']}")

    random.Random(SEED).shuffle(chat)
    chat_path = HERE / "train_chat.jsonl"
    with chat_path.open("w") as fh:
        for row in chat:
            fh.write(json.dumps(row) + "\n")

    sample_in_path = HERE / "sample_inputs.jsonl"
    with sample_in_path.open("w") as fh:
        for rec in sample:
            fh.write(json.dumps(
                {"id": rec["id"], "prompt": rec["prompt"]}) + "\n")

    summary = {
        "train_records": len(train),
        "sample_records": len(sample),
        "seed": SEED,
        "train_plan_distribution": {str(k): dist[k]
                                    for k in sorted(dist)},
        "sample_plan_distribution": {str(k): sdist[k]
                                     for k in sorted(sdist)},
        "variant_train_sha256": sha256_file(
            DATA / "variant_train.jsonl"),
        "variant_sample_sha256": sha256_file(
            DATA / "variant_sample.jsonl"),
        "train_chat_sha256": sha256_file(chat_path),
        "sample_inputs_sha256": sha256_file(sample_in_path),
    }
    (HERE / "build_summary.json").write_text(
        json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
