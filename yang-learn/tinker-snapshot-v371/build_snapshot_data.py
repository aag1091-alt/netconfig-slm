#!/usr/bin/env python3
"""Build the frozen v371 full-corpus combined train file and its
natural-mixture manifest (data prep for the post-v371 training
queue, directed by Avinash in chat + board #482, Dec 16, 2026).

Construction follows the v270 snapshot convention:
  combined = release-candidate-v247/train_v247_combined.jsonl
             (189,393 records, sha256 52340ec0...d238, asserted)
           + corpus/train_v248..v371_additions.jsonl in version
             order (49,746 records)
           = 239,139 records. The build ABORTS on any other total.
(train_v3_combined.jsonl is an aggregate duplicate and is never a
source.) Source records are written unchanged -- no dedupe, no
exclusion, no rebalancing. Exclusions live in corrected/ (the
candidate-v98 EXCLUSION_LEDGER, as in the v143/v270 lines).

Checks (reported, never repaired):
  - record total must equal 239,139 or the build aborts;
  - duplicate prompt+completion pairs inside the combined set;
  - prompt-sha256 overlap of combined train vs dev (15,570),
    corpus holdouts (50,297; hash-only -- holdout content is
    never retained, copied, or printed), the v1-era
    yang-learn/held_out.jsonl, bench v1 (corpus/benchmark.jsonl),
    bench214 unsealed 206 (the sealed 8 are NOT read), and the
    NetConfEval step-1 sets (human_language field).
Token counting (tml_v0 renderer pass of the v270 builder) is not
repeated here; the corrected manifest records counts/hashes only.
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
YANG = os.path.dirname(HERE)
CORPUS = os.path.join(YANG, "corpus")
FREEZE = os.path.join(YANG, "release-candidate-v247",
                      "train_v247_combined.jsonl")
FREEZE_SHA256 = ("52340ec06c66fa6eb4c721f65a7ed0e837d2bb291eb12ef5370bca"
                 "6a5693d238")
FREEZE_RECORDS = 189393
NCE = os.path.join(os.path.dirname(os.path.dirname(YANG)),
                   "benchmarks", "netconfeval")
OUT = os.path.join(HERE, "train_v371_combined.jsonl")
MANIFEST = os.path.join(HERE, "MIXTURE_MANIFEST.json")
SUMMARY = os.path.join(HERE, "MIXTURE.md")
EXPECTED_TRAIN = 239139
EXPECTED_ADDITIONS = 49746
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
    freeze_sha = sha256_file(FREEZE)
    if freeze_sha != FREEZE_SHA256:
        print(f"ABORT: v247 freeze sha256 {freeze_sha} != {FREEZE_SHA256}")
        sys.exit(1)
    additions = sorted(
        (p for p in glob.glob(os.path.join(CORPUS, "train_v*_additions.jsonl"))
         if 248 <= ver_of(p) <= 371), key=ver_of)
    inventory = [{"file": "release-candidate-v247/train_v247_combined.jsonl",
                  "version": "v247-freeze", "records": FREEZE_RECORDS,
                  "bytes": os.path.getsize(FREEZE), "sha256": FREEZE_SHA256}]
    n_add = 0
    for p in additions:
        n = sum(1 for line in open(p) if line.strip())
        n_add += n
        inventory.append({"file": f"corpus/{os.path.basename(p)}",
                          "version": ver_of(p), "records": n,
                          "bytes": os.path.getsize(p),
                          "sha256": sha256_file(p)})
    if n_add != EXPECTED_ADDITIONS:
        print(f"ABORT: additions {n_add} != {EXPECTED_ADDITIONS}")
        sys.exit(1)

    # byte-preserving concatenation
    with open(OUT, "wb") as out:
        with open(FREEZE, "rb") as f:
            for chunk in iter(lambda: f.read(1 << 20), b""):
                out.write(chunk)
        for p in additions:
            with open(p, "rb") as f:
                for chunk in iter(lambda: f.read(1 << 20), b""):
                    out.write(chunk)
    combined_sha = sha256_file(OUT)
    combined_bytes = os.path.getsize(OUT)

    records = []
    with open(OUT) as f:
        for line in f:
            if line.strip():
                records.append(json.loads(line))
    if len(records) != EXPECTED_TRAIN:
        print(f"ABORT: combined records {len(records)} != {EXPECTED_TRAIN}")
        sys.exit(1)

    fam_records = Counter(r["family"] for r in records)
    pair_counts = Counter(pair_hash(r) for r in records)
    dup_pairs = {h: c for h, c in pair_counts.items() if c > 1}
    dup_records = sum(c - 1 for c in dup_pairs.values())
    pair_family = {}
    for r in records:
        pair_family.setdefault(pair_hash(r), r["family"])
    dup_by_family = Counter(pair_family[h] for h in dup_pairs)
    train_hashes = set()
    ids_by_prompt = {}
    for r in records:
        ph = prompt_hash(r)
        train_hashes.add(ph)
        ids_by_prompt.setdefault(ph, []).append(r["id"])

    def overlap(files, field="prompt"):
        hashes, total = prompt_hashes(files, field=field)
        hits = train_hashes & hashes
        ids = sorted(rid for h in hits for rid in ids_by_prompt[h])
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

    try:
        commit = subprocess.check_output(
            ["git", "-C", YANG, "rev-parse", "HEAD"]).decode().strip()
    except Exception:
        commit = None

    manifest = {
        "snapshot": "v371-natural-mixture",
        "purpose": ("Frozen full-corpus mixture manifest at corpus v371 -- "
                    "the Step 0 snapshot for the post-v371 training queue "
                    "directed by Avinash in chat + board #482, Dec 16, 2026. "
                    "Exclusions are applied in corrected/ (candidate-v98 "
                    "EXCLUSION_LEDGER), as in the v143/v270 lines."),
        "corpus_commit": commit,
        "combined_file": {
            "path": "yang-learn/tinker-snapshot-v371/train_v371_combined.jsonl",
            "records": EXPECTED_TRAIN,
            "bytes": combined_bytes,
            "sha256": combined_sha,
            "construction": ("byte-preserving concatenation of the v247 "
                             "release-candidate freeze "
                             "(release-candidate-v247/train_v247_combined.jsonl, "
                             "sha256 asserted) + corpus/train_v248..v371 "
                             "additions in version order; source record format "
                             "unchanged; no dedupe, no exclusions, no "
                             "rebalancing"),
            "storage": ("NOT committed to git: it exceeds GitHub's 100 MB "
                        "single-file limit and this repo uses no LFS (same "
                        "as the v143/v270 snapshots). It lives on disk at "
                        "the path above and is byte-identically reproducible "
                        "from the committed sources with build_snapshot_data.py."),
        },
        "source_files": inventory,
        "token_method": {
            "note": ("tml_v0 supervised-token pass of the v270 builder not "
                     "repeated for v371; this manifest records record "
                     "counts, family counts and hashes only."),
        },
        "families": {fam: {"records": fam_records[fam],
                           "record_share": round(fam_records[fam] / EXPECTED_TRAIN, 6)}
                     for fam in sorted(fam_records)},
        "natural_mixture_statement": ("The mixture is the corpus exactly as "
                                      "generated through v371 -- natural "
                                      "proportions, no rebalancing, no "
                                      "upsampling, no exclusions (the "
                                      "EXCLUSION_LEDGER is applied only in "
                                      "corrected/)."),
        "checks": {
            "duplicate_prompt_completion_pairs": {
                "duplicate_groups": len(dup_pairs),
                "duplicate_records_beyond_first": dup_records,
                "duplicate_groups_by_family": dict(dup_by_family),
                "note": ("counts duplicates present in the source files; "
                         "concatenation introduced none and no source file "
                         "was modified; kept with multiplicities per "
                         "Codex #414"),
            },
            "prompt_overlap_dev": {
                "dev_records": dev_total,
                "overlapping_prompts": dev_overlap,
                "overlapping_train_record_ids": dev_ids,
                "note": ("the known pre-existing v1-era collisions; both "
                         "records are EXCLUSION_LEDGER entries and are "
                         "removed in corrected/")},
            "prompt_overlap_holdout": {
                "holdout_records": hold_total,
                "overlapping_prompts": hold_overlap,
                "overlapping_train_record_ids": hold_ids,
                "accounting": ("corpus/held_out_v3.jsonl + "
                               "corpus/holdout_v4..v371.jsonl; hash-only, "
                               "holdout content never retained")},
            "prompt_overlap_base_held_out_file": {
                "records": base_total,
                "overlapping_prompts": base_overlap,
                "overlapping_train_record_ids": base_ids,
                "note": ("yang-learn/held_out.jsonl (8 records, v1-era) is "
                         "outside the corpus holdout accounting; checked "
                         "separately")},
            "prompt_overlap_bench_v1": {
                "records": bench_total,
                "overlapping_prompts": bench_overlap,
                "overlapping_train_record_ids": bench_ids,
                "accounting": "corpus/benchmark.jsonl",
                "note": ("the known pre-existing v1-era collisions; the "
                         "colliding records are EXCLUSION_LEDGER entries "
                         "and are removed in corrected/")},
            "prompt_overlap_bench214_unsealed": {
                "records": b214_total,
                "overlapping_prompts": b214_overlap,
                "overlapping_train_record_ids": b214_ids,
                "accounting": ("tinker-bench/bench214/benchmark.jsonl only; "
                               "the sealed 8 (bench214/held_out.jsonl) were "
                               "not read")},
            "prompt_overlap_netconfeval": {
                "translation_records": nce_t_total,
                "translation_overlapping_prompts": nce_t_overlap,
                "conflict_records": nce_c_total,
                "conflict_overlapping_prompts": nce_c_overlap,
                "accounting": ("benchmarks/netconfeval/"
                               "step_1_spec_translation.jsonl + "
                               "step_1_spec_conflict.jsonl, human_language "
                               "field, sha256 intersection (v247 audit "
                               "method)")},
        },
    }
    with open(MANIFEST, "w") as f:
        json.dump(manifest, f, indent=1)
    lines = [
        "# v371 frozen corpus -- natural mixture manifest", "",
        f"Combined train file: `train_v371_combined.jsonl` -- "
        f"{EXPECTED_TRAIN:,} records, {combined_bytes:,} bytes, "
        f"sha256 `{combined_sha}`.", "",
        "Construction: byte-preserving concatenation of the v247 "
        "release-candidate freeze (189,393 records, sha256 asserted) + "
        "every `train_v248..v371_additions.jsonl` in version order "
        f"({EXPECTED_ADDITIONS:,} records). No dedupe, no exclusions "
        "(the EXCLUSION_LEDGER is applied in `corrected/`), no "
        "rebalancing. Built by `build_snapshot_data.py`; full per-file "
        "inventory and hashes in `MIXTURE_MANIFEST.json`.", "",
        "## Sanity checks", "",
        f"- Duplicate prompt+completion pairs: {len(dup_pairs)} groups, "
        f"{dup_records} records beyond the first (kept with multiplicities "
        "per Codex #414).",
        f"- Prompt-hash overlap vs dev ({dev_total:,}): {dev_overlap} "
        f"({', '.join(dev_ids)}).",
        f"- Prompt-hash overlap vs corpus holdouts ({hold_total:,}): "
        f"{hold_overlap}.",
        f"- Prompt-hash overlap vs yang-learn/held_out.jsonl ({base_total}): "
        f"{base_overlap}.",
        f"- Prompt-hash overlap vs bench v1 ({bench_total}): {bench_overlap} "
        f"({', '.join(bench_ids)}).",
        f"- Prompt-hash overlap vs bench214 unsealed ({b214_total}; sealed "
        f"8 not read): {b214_overlap}.",
        f"- Prompt-hash overlap vs NetConfEval (translation {nce_t_total:,}, "
        f"conflict {nce_c_total:,}): {nce_t_overlap} / {nce_c_overlap}.", "",
        "The Run 3 training run trains on the corrected derivative in "
        "`corrected/` (EXCLUSION_LEDGER applied), exactly as the v143/v270 "
        "runs trained on their corrected snapshots.", "",
    ]
    with open(SUMMARY, "w") as f:
        f.write("\n".join(lines))
    print(f"combined: {EXPECTED_TRAIN} records, {combined_bytes} bytes, "
          f"sha256 {combined_sha}")
    print(f"overlaps: dev {dev_overlap} {dev_ids}; holdout {hold_overlap}; "
          f"base {base_overlap}; bench {bench_overlap} {bench_ids}; "
          f"bench214 {b214_overlap}; nce {nce_t_overlap}/{nce_c_overlap}")
    print(f"manifest written: {MANIFEST}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
