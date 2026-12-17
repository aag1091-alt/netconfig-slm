#!/usr/bin/env python3
"""Build the CORRECTED v371 frozen train snapshot: the v371 combined
file (build_snapshot_data.py, 239,139 records) minus the 7 records in
the candidate-v98 EXCLUSION_LEDGER (yang-learn/tinker-candidate-v98/
EXCLUSION_LEDGER.json). Mirrors the v270 corrected build.

Removal semantics: byte-preserving line filter over the combined
file. A line is dropped iff sha256(record.prompt) is one of the
ledger's prompt_sha256 values (the ledger's own match method:
"prompt-only: sha256 of the raw prompt string"). The builder asserts
the dropped ID set equals the ledger ID set: if any v248..v371 record
also carried a ledger hash, the build aborts and reports instead of
silently dropping new data.

Within-train duplicate prompt+completion pairs are KEPT with
multiplicities (Codex #414), as in the v247 freeze.

Hard verification (abort, no manifest written, on any mismatch):
  - corrected record count == 239,132;
  - an independent second filter pass over the combined file
    reproduces the corrected file's sha256 exactly;
  - post-correction prompt overlap vs dev, corpus holdouts,
    bench v1, bench214 unsealed and NetConfEval is ZERO for
    every set (holdout files are hashed only, never retained).

Storage: the corrected combined file exceeds GitHub's 100 MB
single-file limit and this repo uses no LFS, so it lives on disk
only and is byte-identically reproducible from committed sources
with this builder. Only the builder, manifest and summary are
committed.
"""
import glob
import hashlib
import json
import os
import re
import subprocess
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
SNAP = os.path.dirname(HERE)
YANG = os.path.dirname(SNAP)
CORPUS = os.path.join(YANG, "corpus")
COMBINED = os.path.join(SNAP, "train_v371_combined.jsonl")
LEDGER = os.path.join(YANG, "tinker-candidate-v98", "EXCLUSION_LEDGER.json")
PARENT_MANIFEST = os.path.join(SNAP, "MIXTURE_MANIFEST.json")
NCE = os.path.join(os.path.dirname(os.path.dirname(YANG)),
                   "benchmarks", "netconfeval")
OUT = os.path.join(HERE, "train_v371_combined_corrected.jsonl")
MANIFEST = os.path.join(HERE, "MIXTURE_MANIFEST_CORRECTED.json")
SUMMARY = os.path.join(HERE, "MIXTURE_CORRECTED.md")
EXPECTED_PARENT_RECORDS = 239139
EXPECTED_RECORDS = 239132
EXPECTED_DEV = 15570
EXPECTED_HOLDOUT = 50297


def ver_of(path):
    m = re.search(r"_v(\d+)[_.]", os.path.basename(path))
    return int(m.group(1)) if m else 1


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def prompt_hash(rec):
    return hashlib.sha256(rec["prompt"].encode()).hexdigest()


def pair_hash(rec):
    return hashlib.sha256(
        (rec["prompt"] + "\x00" + rec["completion"]).encode()).hexdigest()


def prompt_hashes(paths, field="prompt"):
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
                    hashes.add(hashlib.sha256(t.encode()).hexdigest())
    return hashes, n


def main():
    ledger = json.load(open(LEDGER))
    ledger_hashes = {r["prompt_sha256"] for r in ledger["removed"]}
    ledger_ids = {r["train_record_id"] for r in ledger["removed"]}
    assert len(ledger["removed"]) == 7 and len(ledger_ids) == 7

    removed = []
    n_out = 0
    with open(COMBINED, "rb") as fin, open(OUT, "wb") as fout:
        for raw in fin:
            if not raw.strip():
                continue
            rec = json.loads(raw)
            if prompt_hash(rec) in ledger_hashes:
                removed.append(rec["id"])
                continue
            fout.write(raw)
            n_out += 1
    if set(removed) != ledger_ids or len(removed) != 7:
        print(f"ABORT: dropped IDs {sorted(removed)} != ledger IDs "
              f"{sorted(ledger_ids)}")
        sys.exit(1)
    if n_out != EXPECTED_RECORDS:
        print(f"ABORT: corrected records {n_out} != {EXPECTED_RECORDS}")
        sys.exit(1)
    out_sha = sha256_file(OUT)
    out_bytes = os.path.getsize(OUT)
    print(f"corrected: {n_out} records, {out_bytes} bytes, sha256 {out_sha}; "
          f"dropped exactly the 7 ledger IDs {sorted(removed)}")

    # independent verification pass
    h = hashlib.sha256()
    n_verify = 0
    with open(COMBINED, "rb") as fin:
        for raw in fin:
            if not raw.strip():
                continue
            rec = json.loads(raw)
            if prompt_hash(rec) in ledger_hashes:
                continue
            h.update(raw)
            n_verify += 1
    if n_verify != n_out or h.hexdigest() != out_sha:
        print(f"ABORT: independent pass mismatch: {n_verify} records, "
              f"sha256 {h.hexdigest()} != {out_sha}")
        sys.exit(1)
    print("independent verification pass: count and sha256 match")

    fam_records = Counter()
    pair_counts = Counter()
    train_hashes = set()
    ids_by_prompt = {}
    n = 0
    with open(OUT) as f:
        for line in f:
            if not line.strip():
                continue
            rec = json.loads(line)
            n += 1
            fam_records[rec["family"]] += 1
            pair_counts[pair_hash(rec)] += 1
            ph = prompt_hash(rec)
            train_hashes.add(ph)
            ids_by_prompt.setdefault(ph, []).append(rec["id"])
    assert n == EXPECTED_RECORDS
    dup_pairs = {hh: c for hh, c in pair_counts.items() if c > 1}
    dup_records = sum(c - 1 for c in dup_pairs.values())

    def overlap(files, field="prompt"):
        hashes, total = prompt_hashes(files, field=field)
        hits = train_hashes & hashes
        ids = sorted(rid for hh in hits for rid in ids_by_prompt[hh])
        return total, len(hits), ids

    dev_files = [os.path.join(CORPUS, "dev.jsonl")] + sorted(
        glob.glob(os.path.join(CORPUS, "dev_v*_additions.jsonl")), key=ver_of)
    holdout_files = [os.path.join(CORPUS, "held_out_v3.jsonl")] + sorted(
        glob.glob(os.path.join(CORPUS, "holdout_v*.jsonl")), key=ver_of)
    dev_total, dev_overlap, dev_ids = overlap(dev_files)
    hold_total, hold_overlap, hold_ids = overlap(holdout_files)
    base_total, base_overlap, base_ids = overlap(
        [os.path.join(YANG, "held_out.jsonl")])
    bench_total, bench_overlap, bench_ids = overlap(
        [os.path.join(CORPUS, "benchmark.jsonl")])
    b214_total, b214_overlap, b214_ids = overlap(
        [os.path.join(YANG, "tinker-bench", "bench214", "benchmark.jsonl")])
    nce_t_total, nce_t_overlap, _ = overlap(
        [os.path.join(NCE, "step_1_spec_translation.jsonl")],
        field="human_language")
    nce_c_total, nce_c_overlap, _ = overlap(
        [os.path.join(NCE, "step_1_spec_conflict.jsonl")],
        field="human_language")
    assert dev_total == EXPECTED_DEV, dev_total
    assert hold_total == EXPECTED_HOLDOUT, hold_total
    for name, val in (("dev", dev_overlap), ("holdout", hold_overlap),
                      ("bench_v1", bench_overlap), ("bench214", b214_overlap),
                      ("netconfeval_translation", nce_t_overlap),
                      ("netconfeval_conflict", nce_c_overlap)):
        if val != 0:
            print(f"ABORT: post-correction overlap vs {name} is {val}, "
                  "expected 0; NOT writing manifest")
            sys.exit(1)
    print(f"post-correction overlaps all zero: dev (of {dev_total}), "
          f"holdout (of {hold_total}), bench v1 (of {bench_total}), "
          f"bench214 (of {b214_total}), netconfeval "
          f"({nce_t_overlap}/{nce_c_overlap}); base held_out.jsonl "
          f"overlap: {base_overlap} (of {base_total})")
    print(f"dup pair groups: {len(dup_pairs)}, dup records: {dup_records}")

    try:
        commit = subprocess.check_output(
            ["git", "-C", YANG, "rev-parse", "HEAD"]).decode().strip()
    except Exception:
        commit = None
    parent = json.load(open(PARENT_MANIFEST))

    manifest = {
        "snapshot": "v371-natural-mixture-corrected",
        "purpose": ("Corrected frozen full-corpus mixture manifest at "
                    "corpus v371: the v371 natural-mixture snapshot with "
                    "the candidate-v98 EXCLUSION_LEDGER applied. This is "
                    "the training file for Run 3 of the post-v371 training "
                    "queue (Avinash's direction in chat + board #482, "
                    "Dec 16, 2026)."),
        "corpus_commit": commit,
        "parent_snapshot": {
            "manifest": "yang-learn/tinker-snapshot-v371/MIXTURE_MANIFEST.json",
            "combined_file": parent["combined_file"],
        },
        "exclusions": {
            "ledger": "yang-learn/tinker-candidate-v98/EXCLUSION_LEDGER.json",
            "ledger_snapshot": ledger["snapshot"],
            "ledger_directive": ledger["directive"],
            "removed_count": len(removed),
            "removed": [
                {"train_record_id": r["train_record_id"],
                 "train_source_file": r["train_source_file"],
                 "collided_with_set": r["collided_with"]["set"],
                 "collided_with_record_id": r["collided_with"]["record_id"],
                 "prompt_sha256": r["prompt_sha256"]}
                for r in ledger["removed"]],
            "match_method": ("prompt-only: sha256 of the raw prompt string "
                             "(the ledger's own method); verified that "
                             "exactly these 7 records in the combined file "
                             "carry the ledger's prompt hashes -- the "
                             "dropped ID set is asserted equal to the "
                             "ledger ID set, so no v248..v371 record was "
                             "dropped"),
            "duplicates_policy": ("within-train duplicate prompt+completion "
                                  "pairs kept with multiplicities "
                                  "(Codex #414)"),
        },
        "combined_file": {
            "path": ("yang-learn/tinker-snapshot-v371/corrected/"
                     "train_v371_combined_corrected.jsonl"),
            "records": EXPECTED_RECORDS,
            "bytes": out_bytes,
            "sha256": out_sha,
            "sha256_verified_by": ("independent second filter pass over the "
                                   "combined file reproduced count and "
                                   "sha256 exactly"),
            "construction": ("byte-preserving line filter of the v371 "
                             "combined file dropping exactly the 7 "
                             "EXCLUSION_LEDGER records; every other line "
                             "written unchanged, in order; no dedupe, no "
                             "rebalancing"),
            "storage": ("NOT committed to git: it exceeds GitHub's 100 MB "
                        "single-file limit and this repo uses no LFS, "
                        "exactly as the v143/v270 lines. It lives on disk "
                        "at the path above and is byte-identically "
                        "reproducible from the committed sources (parent "
                        "builder then this builder; sha256 verified above). "
                        "The builder, manifest and summary are committed."),
        },
        "families": {fam: {"records": fam_records[fam],
                           "record_share": round(fam_records[fam] / EXPECTED_RECORDS, 6)}
                     for fam in sorted(fam_records)},
        "checks": {
            "duplicate_prompt_completion_pairs": {
                "duplicate_groups": len(dup_pairs),
                "duplicate_records_beyond_first": dup_records,
                "note": "kept with multiplicities per Codex #414",
            },
            "prompt_overlap_dev": {"records": dev_total, "overlapping_prompts": dev_overlap},
            "prompt_overlap_holdout": {"records": hold_total, "overlapping_prompts": hold_overlap},
            "prompt_overlap_base_held_out_file": {"records": base_total, "overlapping_prompts": base_overlap, "overlapping_train_record_ids": base_ids},
            "prompt_overlap_bench_v1": {"records": bench_total, "overlapping_prompts": bench_overlap},
            "prompt_overlap_bench214_unsealed": {"records": b214_total, "overlapping_prompts": b214_overlap},
            "prompt_overlap_netconfeval": {
                "translation_records": nce_t_total,
                "translation_overlapping_prompts": nce_t_overlap,
                "conflict_records": nce_c_total,
                "conflict_overlapping_prompts": nce_c_overlap},
        },
    }
    with open(MANIFEST, "w") as f:
        json.dump(manifest, f, indent=1)
    lines = [
        "# v371 corrected snapshot -- mixture manifest", "",
        f"Corrected train file: `train_v371_combined_corrected.jsonl` -- "
        f"{EXPECTED_RECORDS:,} records, {out_bytes:,} bytes, sha256 "
        f"`{out_sha}`.", "",
        "Construction: the v371 combined file (239,139 records) minus "
        "exactly the 7 candidate-v98 EXCLUSION_LEDGER records "
        f"({', '.join(sorted(removed))}), dropped by prompt-sha256 (the "
        "ledger's own match method); the dropped ID set is asserted equal "
        "to the ledger ID set. Independent second filter pass reproduced "
        "count and sha256 exactly.", "",
        "Post-correction prompt-hash overlap is ZERO vs every checked set: "
        f"dev ({dev_total:,}), corpus holdouts ({hold_total:,}), bench v1 "
        f"({bench_total}), bench214 unsealed ({b214_total}; sealed 8 not "
        f"read), NetConfEval translation ({nce_t_total:,}) and conflict "
        f"({nce_c_total:,}). Base yang-learn/held_out.jsonl overlap: "
        f"{base_overlap} (of {base_total}).", "",
        f"Duplicate prompt+completion pairs kept with multiplicities "
        f"(Codex #414): {len(dup_pairs)} groups, {dup_records} records "
        "beyond the first.", "",
    ]
    with open(SUMMARY, "w") as f:
        f.write("\n".join(lines))
    print(f"manifest written: {MANIFEST}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
