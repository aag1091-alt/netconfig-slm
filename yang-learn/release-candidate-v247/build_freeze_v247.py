#!/usr/bin/env python3
"""Deterministic train-only freeze + leakage audit for finalized corpus v247.

Codex board #408 (release-candidate prep) continued per #410.
PREP ONLY: no training, no publishing, $0. Reserved holdouts stay sealed:
holdout files are read ONLY to hash their `prompt` field for overlap
counting (prior-audit method); no holdout content is copied, printed,
or stored. The bench214 sealed 8 (bench214/held_out.jsonl) are not read.

Combined train = byte-preserving concatenation of corpus/train.jsonl +
corpus/train_v*_additions.jsonl with version <= 247, in version order
(v143 snapshot convention). No dedupe, no exclusion, no rebalancing:
blend = natural mixture. Aborts if totals differ from the finalized
v247 accounting (train 189,393 / dev 11,554 / holdouts 36,173).
"""
import glob
import hashlib
import json
import os
import re
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
YANG = os.path.dirname(HERE)
CORPUS = os.path.join(YANG, "corpus")
NCE = os.path.join(os.path.dirname(os.path.dirname(YANG)),
                   "benchmarks", "netconfeval")
OUT_TRAIN = os.path.join(HERE, "train_v247_combined.jsonl")
MANIFEST = os.path.join(HERE, "FREEZE_MANIFEST_V247.json")
AUDIT = os.path.join(HERE, "LEAKAGE_AUDIT_V247.json")
EXPECTED = {"train": 189393, "dev": 11554, "holdouts": 36173}
MAXV = 247


def ver_of(path):
    m = re.search(r"_v(\d+)[_.]", os.path.basename(path))
    return int(m.group(1)) if m else 1


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def phash(text):
    return hashlib.sha256(text.encode()).hexdigest()


def prompt_hashes(paths, field="prompt"):
    """Hash-only prompt set; content never retained."""
    hashes, n = set(), 0
    for p in paths:
        with open(p) as f:
            for line in f:
                if not line.strip():
                    continue
                rec = json.loads(line)
                n += 1
                t = rec.get(field)
                if isinstance(t, str):
                    hashes.add(phash(t))
    return hashes, n


def main():
    train_files = [os.path.join(CORPUS, "train.jsonl")] + sorted(
        (p for p in glob.glob(os.path.join(CORPUS, "train_v*_additions.jsonl"))
         if ver_of(p) <= MAXV), key=ver_of)
    dev_files = [os.path.join(CORPUS, "dev.jsonl")] + sorted(
        (p for p in glob.glob(os.path.join(CORPUS, "dev_v*_additions.jsonl"))
         if ver_of(p) <= MAXV), key=ver_of)
    holdout_files = [os.path.join(CORPUS, "held_out_v3.jsonl")] + sorted(
        (p for p in glob.glob(os.path.join(CORPUS, "holdout_v*.jsonl"))
         if 4 <= ver_of(p) <= MAXV), key=ver_of)

    # --- freeze: byte-preserving concat + per-file accounting ---
    per_file, families, fam_chars = [], Counter(), Counter()
    train_prompts, pair_hashes, ids = set(), Counter(), Counter()
    total = 0
    with open(OUT_TRAIN, "wb") as out:
        for p in train_files:
            data = open(p, "rb").read()
            out.write(data)
            n = 0
            for line in data.decode().splitlines():
                if not line.strip():
                    continue
                rec = json.loads(line)
                n += 1
                fam = rec.get("family", "unknown")
                families[fam] += 1
                fam_chars[fam] += len(rec.get("prompt", "")) + \
                    len(rec.get("completion", ""))
                train_prompts.add(phash(rec["prompt"]))
                pair_hashes[phash(rec["prompt"] + "\x00" +
                                  rec.get("completion", ""))] += 1
                if rec.get("id") is not None:
                    ids[str(rec["id"])] += 1
            total += n
            per_file.append({"file": os.path.relpath(p, YANG),
                             "records": n, "bytes": len(data),
                             "sha256": hashlib.sha256(data).hexdigest()})
    assert total == EXPECTED["train"], (total, EXPECTED["train"])
    train_sha = sha256_file(OUT_TRAIN)
    train_bytes = os.path.getsize(OUT_TRAIN)
    total_chars = sum(fam_chars.values())

    manifest = {
        "name": "v247-release-candidate-freeze",
        "board": "Codex #408 prep, continued per #410; prep only",
        "created_utc": __import__("datetime").datetime.now(
            __import__("datetime").timezone.utc).isoformat(),
        "method": "byte-preserving concat corpus/train.jsonl + "
                  "train_v*_additions.jsonl (v<=247, version order); "
                  "no dedupe/exclusion/rebalancing",
        "blend_spec": "natural mixture (v143 precedent); no engineered "
                      "rebalance; exclusion ledger not applied",
        "train_file": os.path.relpath(OUT_TRAIN, YANG),
        "train_records": total,
        "train_bytes": train_bytes,
        "train_sha256": train_sha,
        "source_files": per_file,
        "families_records": dict(sorted(families.items())),
        "families_char_share_pct": {
            k: round(100 * fam_chars[k] / total_chars, 2)
            for k in sorted(fam_chars)},
        "token_share_note": "char share reported; tokenizer counts not "
                            "computed (Qwen tokenizer file absent on VM, "
                            "per corpus manifest_v247_addendum.json)",
        "coverage": {"raw": 75189, "normalized": 39775,
                     "goal_raw_50pct": 77026, "pct_of_goal": 97.6},
        "corpus_accounting": EXPECTED,
        "gates": "no training launched, nothing published, $0 spent; "
                 "training/publishing await Avinash's direct word",
    }
    with open(MANIFEST, "w") as f:
        json.dump(manifest, f, indent=1)
        f.write("\n")

    # --- leakage audit: prompt-hash overlap only ---
    sets = {}
    dev_h, dev_n = prompt_hashes(dev_files)
    sets["dev_v247"] = (dev_h, dev_n)
    hold_h, hold_n = prompt_hashes(holdout_files)
    sets["corpus_holdouts_v3_v247"] = (hold_h, hold_n)
    bench1_h, bench1_n = prompt_hashes(
        [os.path.join(CORPUS, "benchmark.jsonl")])
    sets["bench_v1"] = (bench1_h, bench1_n)
    bench214_h, bench214_n = prompt_hashes(
        [os.path.join(YANG, "tinker-bench", "bench214", "benchmark.jsonl")])
    sets["bench214_unsealed_206"] = (bench214_h, bench214_n)
    for name in ("step_1_spec_translation", "step_1_spec_conflict"):
        h, n = prompt_hashes([os.path.join(NCE, name + ".jsonl")],
                             field="human_language")
        sets["netconfeval_" + name] = (h, n)

    assert dev_n == EXPECTED["dev"], (dev_n, EXPECTED["dev"])
    assert hold_n == EXPECTED["holdouts"], (hold_n, EXPECTED["holdouts"])

    audit = {
        "method": "sha256(prompt) set intersection vs frozen train; "
                  "holdout content hashed only, never copied/printed; "
                  "bench214 sealed 8 not read",
        "train_records": total,
        "train_unique_prompt_hashes": len(train_prompts),
        "train_duplicate_prompt_completion_pairs":
            sum(c - 1 for c in pair_hashes.values() if c > 1),
        "train_duplicate_ids": sum(c - 1 for c in ids.values() if c > 1),
        "overlap": {k: {"records": n, "unique_prompt_hashes": len(h),
                        "prompt_overlap_with_train":
                            len(train_prompts & h)}
                    for k, (h, n) in sets.items()},
    }
    with open(AUDIT, "w") as f:
        json.dump(audit, f, indent=1)
        f.write("\n")
    print(json.dumps({"train_records": total, "train_sha256": train_sha,
                      "train_bytes": train_bytes,
                      "families": dict(sorted(families.items())),
                      "audit": audit}, indent=1))


if __name__ == "__main__":
    main()
