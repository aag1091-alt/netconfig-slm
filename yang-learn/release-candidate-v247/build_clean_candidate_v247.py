#!/usr/bin/env python3
"""Clean v247 training candidate from the raw v247 freeze (Codex #414).

PREP ONLY: no training, no publishing, $0. Avinash authorized this
materialization directly in Muse chat on 2026-12-13. The raw freeze
(train_v247_combined.jsonl) is preserved byte-for-byte: it is only
read, and its sha256 is asserted before and after the build.

Method (v143 corrected-snapshot convention):
- Start from the raw freeze (189,393 records, sha256 52340ec0...d238).
- Apply the candidate-v98 EXCLUSION_LEDGER (Codex board #216, the same
  ledger applied to the corrected v143 snapshot): drop every train
  record whose prompt sha256 is one of the ledger's 5 distinct prompt
  hashes (7 records at v143 scope).
- Independently recompute the v247-scope prompt-hash collisions of
  the frozen train vs dev (v247 set) and bench v1, per
  LEAKAGE_AUDIT_V247.json / build_freeze_v247.py set definitions.
  The audit found dev 2 / bench v1 3 distinct colliding prompt
  hashes; any colliding hash not already in the ledger is also
  excluded and reported separately. Aborts if the recomputed
  collision counts differ from the audit.
- Within-train duplicate prompt+completion pairs are KEPT with their
  multiplicities (no dedupe), per #414.
- Output is a byte-preserving line filter: every non-excluded line is
  written unchanged, in order.
- Post-checks: prompt-hash overlap of the clean candidate vs dev,
  bench v1, bench214 unsealed, corpus holdouts and NetConfEval must
  all be 0. Reserved holdouts stay sealed: holdout files are read
  ONLY to hash their `prompt` field; no holdout content is copied,
  printed, or stored. The bench214 sealed 8 are not read.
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
FREEZE = os.path.join(HERE, "train_v247_combined.jsonl")
LEDGER = os.path.join(YANG, "tinker-candidate-v98", "EXCLUSION_LEDGER.json")
OUT = os.path.join(HERE, "train_v247_clean_candidate.jsonl")
MANIFEST = os.path.join(HERE, "CLEAN_CANDIDATE_MANIFEST_V247.json")
FREEZE_SHA = "52340ec06c66fa6eb4c721f65a7ed0e837d2bb291eb12ef5370bca6a5693d238"
FREEZE_RECORDS = 189393
MAXV = 247
EXPECTED_AUDIT = {"dev": 2, "bench_v1": 3, "bench214": 0,
                  "holdouts": 0, "nce_translation": 0, "nce_conflict": 0}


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
    assert sha256_file(FREEZE) == FREEZE_SHA, "freeze sha256 mismatch (pre)"

    # ---- ledger (candidate-v98 EXCLUSION_LEDGER, Codex #216) ----
    ledger = json.load(open(LEDGER))
    ledger_by_hash = {}
    for e in ledger["removed"]:
        ledger_by_hash.setdefault(e["prompt_sha256"], []).append(e)
    ledger_hashes = set(ledger_by_hash)
    assert len(ledger_hashes) == 5, len(ledger_hashes)

    # ---- comparison sets (identical definitions to build_freeze_v247) ----
    dev_files = [os.path.join(CORPUS, "dev.jsonl")] + sorted(
        (p for p in glob.glob(os.path.join(CORPUS, "dev_v*_additions.jsonl"))
         if ver_of(p) <= MAXV), key=ver_of)
    holdout_files = [os.path.join(CORPUS, "held_out_v3.jsonl")] + sorted(
        (p for p in glob.glob(os.path.join(CORPUS, "holdout_v*.jsonl"))
         if 4 <= ver_of(p) <= MAXV), key=ver_of)
    dev_h, dev_n = prompt_hashes(dev_files)
    hold_h, hold_n = prompt_hashes(holdout_files)
    bench1_h, bench1_n = prompt_hashes(
        [os.path.join(CORPUS, "benchmark.jsonl")])
    bench214_h, bench214_n = prompt_hashes(
        [os.path.join(YANG, "tinker-bench", "bench214", "benchmark.jsonl")])
    nce_t_h, nce_t_n = prompt_hashes(
        [os.path.join(NCE, "step_1_spec_translation.jsonl")],
        field="human_language")
    nce_c_h, nce_c_n = prompt_hashes(
        [os.path.join(NCE, "step_1_spec_conflict.jsonl")],
        field="human_language")
    assert dev_n == 11554 and hold_n == 36173, (dev_n, hold_n)

    # ---- pass A: frozen-train prompt set + input stats ----
    train_prompts = set()
    in_families, in_pairs = Counter(), Counter()
    n_in = 0
    with open(FREEZE) as f:
        for line in f:
            if not line.strip():
                continue
            rec = json.loads(line)
            n_in += 1
            train_prompts.add(phash(rec["prompt"]))
            in_families[rec.get("family", "unknown")] += 1
            in_pairs[phash(rec["prompt"] + "\x00" +
                           rec.get("completion", ""))] += 1
    assert n_in == FREEZE_RECORDS, n_in
    in_dup_pairs = sum(c - 1 for c in in_pairs.values() if c > 1)

    # ---- recomputed collisions vs the audit ----
    coll = {"dev": train_prompts & dev_h,
            "bench_v1": train_prompts & bench1_h,
            "bench214": train_prompts & bench214_h,
            "holdouts": train_prompts & hold_h,
            "nce_translation": train_prompts & nce_t_h,
            "nce_conflict": train_prompts & nce_c_h}
    got = {k: len(v) for k, v in coll.items()}
    assert got == EXPECTED_AUDIT, (got, EXPECTED_AUDIT)

    # ---- exclusion map: prompt hash -> reason ----
    reasons = {}
    for h, entries in ledger_by_hash.items():
        e = entries[0]
        reasons[h] = {
            "source": "v98 EXCLUSION_LEDGER (Codex #216), applied to the "
                      "corrected v143 snapshot; applied here per #414",
            "collided_with_set": e["collided_with"]["set"],
            "collided_with_record_id": e["collided_with"]["record_id"],
            "ledger_train_record_ids": [x["train_record_id"]
                                        for x in entries],
        }
    extra = []
    for h in sorted(coll["dev"] | coll["bench_v1"]):
        if h not in reasons:
            which = "dev" if h in coll["dev"] else "bench_v1"
            reasons[h] = {
                "source": "recomputed v247 collision (NOT in v98 ledger)",
                "collided_with_set": which,
                "collided_with_record_id": None,
                "ledger_train_record_ids": [],
            }
            extra.append(h)
    exclusion_hashes = set(reasons)

    # ---- pass B: byte-preserving line filter ----
    exclusions = []
    out_families, out_fam_chars = Counter(), Counter()
    out_prompts, out_pairs = set(), Counter()
    n_out = 0
    with open(FREEZE, "rb") as fin, open(OUT, "wb") as fout:
        for raw in fin:
            if not raw.strip():
                continue
            rec = json.loads(raw)
            h = phash(rec["prompt"])
            if h in exclusion_hashes:
                exclusions.append({
                    "train_record_id": rec.get("id"),
                    "family": rec.get("family", "unknown"),
                    "prompt_sha256": h,
                    "reason_source": reasons[h]["source"],
                    "collided_with_set": reasons[h]["collided_with_set"],
                    "collided_with_record_id":
                        reasons[h]["collided_with_record_id"],
                })
                continue
            fout.write(raw)
            n_out += 1
            fam = rec.get("family", "unknown")
            out_families[fam] += 1
            out_fam_chars[fam] += len(rec.get("prompt", "")) + \
                len(rec.get("completion", ""))
            out_prompts.add(h)
            out_pairs[phash(rec["prompt"] + "\x00" +
                            rec.get("completion", ""))] += 1
    out_dup_pairs = sum(c - 1 for c in out_pairs.values() if c > 1)
    out_sha = sha256_file(OUT)
    out_bytes = os.path.getsize(OUT)
    total_chars = sum(out_fam_chars.values())

    # ---- post-checks: overlap of clean candidate vs every set = 0 ----
    post = {"dev_v247": len(out_prompts & dev_h),
            "bench_v1": len(out_prompts & bench1_h),
            "bench214_unsealed_206": len(out_prompts & bench214_h),
            "corpus_holdouts_v3_v247": len(out_prompts & hold_h),
            "netconfeval_translation": len(out_prompts & nce_t_h),
            "netconfeval_conflict": len(out_prompts & nce_c_h)}
    assert all(v == 0 for v in post.values()), post
    assert sha256_file(FREEZE) == FREEZE_SHA, "freeze sha256 changed (post)"

    by_reason = Counter(
        ("ledger:" + e["collided_with_set"]) if
        e["reason_source"].startswith("v98") else "recomputed-not-in-ledger"
        for e in exclusions)

    manifest = {
        "name": "v247-clean-candidate",
        "board": "Codex #414 spec; authorized by Avinash directly in "
                 "Muse chat 2026-12-13; prep only — no training, "
                 "no publishing, $0",
        "input_freeze": {
            "file": "train_v247_combined.jsonl",
            "records": n_in,
            "sha256": FREEZE_SHA,
            "preserved_byte_for_byte": True,
            "unique_prompt_hashes": len(train_prompts),
            "duplicate_prompt_completion_pairs": in_dup_pairs,
        },
        "ledger": {
            "file": "yang-learn/tinker-candidate-v98/EXCLUSION_LEDGER.json",
            "directive": ledger.get("directive"),
            "distinct_prompt_hashes": len(ledger_hashes),
            "ledger_records_at_v98_v143_scope": ledger["removed_count"],
        },
        "recomputed_collisions_vs_audit": {
            "counts": got, "matches_LEAKAGE_AUDIT_V247": True,
            "colliding_hashes_beyond_ledger": extra,
        },
        "exclusions": {
            "total_records_removed": len(exclusions),
            "by_reason": dict(sorted(by_reason.items())),
            "records": exclusions,
        },
        "duplicates_kept": {
            "policy": "within-train duplicate prompt+completion pairs "
                      "kept WITH multiplicities (no dedupe), per #414",
            "pairs_in_input": in_dup_pairs,
            "pairs_in_output": out_dup_pairs,
        },
        "output": {
            "file": "train_v247_clean_candidate.jsonl",
            "records": n_out,
            "bytes": out_bytes,
            "sha256": out_sha,
            "unique_prompt_hashes": len(out_prompts),
            "construction": "byte-preserving line filter of the raw "
                            "freeze dropping exactly the excluded "
                            "records; every other line unchanged, "
                            "in order; natural mixture, no rebalancing",
            "storage": "NOT committed to git: at ~270 MB it exceeds "
                       "GitHub's 100 MB single-file limit and this "
                       "repo uses no LFS (same as the raw freeze and "
                       "the v143 combined files). It lives on disk "
                       "here and is byte-identically reproducible "
                       "from the raw freeze with "
                       "build_clean_candidate_v247.py. The builder, "
                       "this manifest and CLEAN_CANDIDATE_V247.md "
                       "are committed.",
        },
        "families_output": {
            fam: {"records": out_families[fam],
                  "record_share": round(out_families[fam] / n_out, 6),
                  "char_share_pct": round(100 * out_fam_chars[fam] /
                                          total_chars, 2)}
            for fam in sorted(out_families)},
        "overlap_checks_output": {
            "method": "sha256(prompt) set intersection vs clean "
                      "candidate; holdout content hashed only, never "
                      "copied/printed; bench214 sealed 8 not read",
            "sets": {"dev_v247": dev_n, "bench_v1": bench1_n,
                     "bench214_unsealed_206": bench214_n,
                     "corpus_holdouts_v3_v247": hold_n,
                     "netconfeval_translation": nce_t_n,
                     "netconfeval_conflict": nce_c_n},
            "prompt_overlap": post,
        },
        "gates": "prep only; training launch and any publishing "
                 "remain gated on Avinash's direct word + Codex "
                 "default-vs-experimental call",
    }
    with open(MANIFEST, "w") as f:
        json.dump(manifest, f, indent=1)
        f.write("\n")
    print(json.dumps({
        "input_records": n_in, "removed": len(exclusions),
        "by_reason": dict(by_reason), "extra_hashes_beyond_ledger": extra,
        "output_records": n_out, "output_sha256": out_sha,
        "output_bytes": out_bytes, "dup_pairs_in": in_dup_pairs,
        "dup_pairs_out": out_dup_pairs, "post_overlap": post,
        "excluded_ids": [e["train_record_id"] for e in exclusions],
    }, indent=1))


if __name__ == "__main__":
    main()
