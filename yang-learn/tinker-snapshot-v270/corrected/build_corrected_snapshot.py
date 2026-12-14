#!/usr/bin/env python3
"""Build the CORRECTED v270 frozen train snapshot: the v270 combined
file (build_snapshot_data.py, 195,642 records) minus the 7 records in
the candidate-v98 EXCLUSION_LEDGER (yang-learn/tinker-candidate-v98/
EXCLUSION_LEDGER.json), and recompute the natural-mixture manifest
for the corrected file. Mirrors the v143 corrected build exactly.

Why a corrected/ subdir of tinker-snapshot-v270/: the corrected file
is a derivative of the frozen v270 snapshot, not a new snapshot; it
keeps the parent snapshot's builder/manifest/summary untouched and
groups the derivative's builder, manifest, summary and on-disk data
file together here.

Removal semantics: byte-preserving line filter over the combined
file. A line is dropped iff sha256(record.prompt) is one of the
ledger's prompt_sha256 values (the ledger's own match method:
"prompt-only: sha256 of the raw prompt string"). The 7 ledger
records are the known pre-existing v1-era collisions (5 with bench
v1 prompts B-IV-043/044/046; C-SR-043 with dev C-SR-073; C-TE-035
with dev C-TE-059) -- the same collisions the v247 leakage audit
counted as dev 2 / bench v1 3 prompt hashes. The builder asserts
the dropped ID set equals the ledger ID set: if any v248..v270
record also carried a ledger hash, the build aborts and reports
instead of silently dropping new data.

Within-train duplicate prompt+completion pairs are KEPT with
multiplicities (Codex #414 call), as in the v247 freeze.

Hard verification (abort, no manifest written, on any mismatch):
  - corrected record count == 195,635;
  - an independent second filter pass over the combined file
    reproduces the corrected file's sha256 exactly;
  - post-correction prompt overlap vs dev, corpus holdouts,
    bench v1, bench214 unsealed and NetConfEval is ZERO for
    every set (holdout overlap was already 0 pre-correction and
    must stay 0; holdout files are hashed only, never retained).

Mixture: recomputed with the exact tml_v0 supervised-token method
of the parent builder (skill-tranche/build_arms.py
make_token_counter, TrainOnWhat.ALL_ASSISTANT_MESSAGES) and the
v143 builder's classify_typed_edit, imported not reimplemented.
Deltas vs the uncorrected MIXTURE_MANIFEST.json are reported.

Storage: the corrected combined file exceeds GitHub's 100 MB
single-file limit and this repo uses no LFS, so -- exactly as the
v143 line -- it lives on disk only and is byte-identically
reproducible from committed sources with this builder. Only the
builder, manifest and summary are committed.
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
COMBINED = os.path.join(SNAP, "train_v270_combined.jsonl")
LEDGER = os.path.join(YANG, "tinker-candidate-v98", "EXCLUSION_LEDGER.json")
PARENT_MANIFEST = os.path.join(SNAP, "MIXTURE_MANIFEST.json")
NCE = os.path.join(os.path.dirname(os.path.dirname(YANG)),
                   "benchmarks", "netconfeval")
OUT = os.path.join(HERE, "train_v270_combined_corrected.jsonl")
MANIFEST = os.path.join(HERE, "MIXTURE_MANIFEST_CORRECTED.json")
SUMMARY = os.path.join(HERE, "MIXTURE_CORRECTED.md")
EXPECTED_PARENT_RECORDS = 195642
EXPECTED_RECORDS = 195635
EXPECTED_DEV = 12380
EXPECTED_HOLDOUT = 38251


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
    """Hash-only prompt set; content never retained."""
    hashes, n = set(), 0
    for p in paths:
        with open(p) as fp:
            for line in fp:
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
    removed = ledger["removed"]
    assert ledger["removed_count"] == len(removed) == 7
    ledger_hashes = {r["prompt_sha256"] for r in removed}
    ledger_ids = {r["train_record_id"] for r in removed}

    # ---- byte-preserving filter of the combined file
    dropped = []
    n_in = 0
    with open(COMBINED, "rb") as fin, open(OUT, "wb") as fout:
        for raw in fin:
            if not raw.strip():
                continue
            n_in += 1
            rec = json.loads(raw)
            if prompt_hash(rec) in ledger_hashes:
                dropped.append(rec["id"])
                continue
            fout.write(raw)
    if n_in != EXPECTED_PARENT_RECORDS:
        print(f"ABORT: combined input {n_in} != {EXPECTED_PARENT_RECORDS}")
        sys.exit(1)
    if sorted(dropped) != sorted(ledger_ids):
        print(f"ABORT: dropped IDs {sorted(dropped)} != ledger IDs "
              f"{sorted(ledger_ids)}")
        sys.exit(1)
    n_out = n_in - len(dropped)
    out_sha = sha256_file(OUT)
    out_bytes = os.path.getsize(OUT)
    print(f"corrected: {n_out} records, {out_bytes} bytes, sha256 {out_sha}")
    if n_out != EXPECTED_RECORDS:
        print(f"ABORT: corrected count {n_out} != expected "
              f"{EXPECTED_RECORDS}; NOT writing manifest")
        sys.exit(1)

    # ---- independent verification pass: re-filter the combined
    #      file in memory (hash only) and compare sha256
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

    # ---- parse pass: families, typed_edit split, dup + overlap
    sys.path.insert(0, os.path.join(YANG, "tinker-snapshot-v143"))
    import build_snapshot_data as v143_builder
    classify_typed_edit = v143_builder.classify_typed_edit

    fam_records = Counter()
    sub_records = Counter()
    sub_detail = Counter()
    pair_counts = Counter()
    train_prompt_hashes = set()
    ids_by_prompt = {}
    records = []
    with open(OUT) as f:
        for line in f:
            if not line.strip():
                continue
            rec = json.loads(line)
            records.append(rec)
            fam_records[rec["family"]] += 1
            pair_counts[pair_hash(rec)] += 1
            ph = prompt_hash(rec)
            train_prompt_hashes.add(ph)
            ids_by_prompt.setdefault(ph, []).append(rec["id"])
            if rec["family"] == "typed_edit":
                sub, detail = classify_typed_edit(rec)
                sub_records[sub] += 1
                if detail:
                    sub_detail[f"{sub}:{detail}"] += 1
    assert len(records) == EXPECTED_RECORDS
    dup_pairs = {hh: c for hh, c in pair_counts.items() if c > 1}
    dup_records = sum(c - 1 for c in dup_pairs.values())
    pair_family = {}
    for rec in records:
        pair_family.setdefault(pair_hash(rec), rec["family"])
    dup_by_family = Counter(pair_family[hh] for hh in dup_pairs)

    def overlap(files, field="prompt"):
        hashes, total = prompt_hashes(files, field=field)
        hits = train_prompt_hashes & hashes
        ids = sorted(rid for hh in hits for rid in ids_by_prompt[hh])
        return total, len(hits), ids

    dev_files = [os.path.join(CORPUS, "dev.jsonl")] + sorted(
        glob.glob(os.path.join(CORPUS, "dev_v*_additions.jsonl")),
        key=ver_of)
    holdout_files = [os.path.join(CORPUS, "held_out_v3.jsonl")] + sorted(
        glob.glob(os.path.join(CORPUS, "holdout_v*.jsonl")), key=ver_of)
    base_held_out = os.path.join(YANG, "held_out.jsonl")
    dev_total, dev_overlap, dev_ids = overlap(dev_files)
    hold_total, hold_overlap, hold_ids = overlap(holdout_files)
    base_total, base_overlap, base_ids = overlap([base_held_out])
    bench_total, bench_overlap, bench_ids = overlap(
        [os.path.join(CORPUS, "benchmark.jsonl")])
    b214_total, b214_overlap, b214_ids = overlap(
        [os.path.join(YANG, "tinker-bench", "bench214",
                      "benchmark.jsonl")])
    nce_t_total, nce_t_overlap, _ = overlap(
        [os.path.join(NCE, "step_1_spec_translation.jsonl")],
        field="human_language")
    nce_c_total, nce_c_overlap, _ = overlap(
        [os.path.join(NCE, "step_1_spec_conflict.jsonl")],
        field="human_language")
    assert dev_total == EXPECTED_DEV, dev_total
    assert hold_total == EXPECTED_HOLDOUT, hold_total
    for name, val in (("dev", dev_overlap), ("holdout", hold_overlap),
                      ("bench_v1", bench_overlap),
                      ("bench214", b214_overlap),
                      ("netconfeval_translation", nce_t_overlap),
                      ("netconfeval_conflict", nce_c_overlap)):
        if val != 0:
            print(f"ABORT: post-correction overlap vs {name} is "
                  f"{val}, expected 0; NOT writing manifest")
            sys.exit(1)
    print(f"dup pair groups: {len(dup_pairs)}, dup records: {dup_records}")
    print(f"post-correction overlaps all zero: dev (of {dev_total}), "
          f"holdout (of {hold_total}), bench v1 (of {bench_total}), "
          f"bench214 (of {b214_total}), netconfeval "
          f"({nce_t_overlap}/{nce_c_overlap}); base held_out.jsonl "
          f"overlap: {base_overlap} (of {base_total})")

    # ---- supervised-token pass (tml_v0 renderer, build_arms method)
    sys.path.insert(0, os.path.join(YANG, "skill-tranche"))
    from build_arms import make_token_counter
    count = make_token_counter()
    fam_sup, fam_tot = Counter(), Counter()
    sub_sup, sub_tot = Counter(), Counter()
    for i, rec in enumerate(records):
        msgs = [{"role": "user", "content": rec["prompt"]},
                {"role": "assistant", "content": rec["completion"]}]
        sup, tot = count(msgs)
        fam = rec["family"]
        fam_sup[fam] += sup
        fam_tot[fam] += tot
        if fam == "typed_edit":
            sub, _ = classify_typed_edit(rec)
            sub_sup[sub] += sup
            sub_tot[sub] += tot
        if (i + 1) % 40000 == 0:
            print(f"tokenized {i + 1}/{len(records)}", flush=True)
    total_sup = sum(fam_sup.values())
    total_tot = sum(fam_tot.values())

    parent = json.load(open(PARENT_MANIFEST))

    def fam_row(fam):
        return {
            "records": fam_records[fam],
            "record_share": round(fam_records[fam] / EXPECTED_RECORDS, 6),
            "supervised_tokens": fam_sup[fam],
            "supervised_token_share": round(fam_sup[fam] / total_sup, 6),
            "total_tokens": fam_tot[fam],
            "avg_supervised_tokens_per_record": round(
                fam_sup[fam] / fam_records[fam], 2),
        }

    families = {fam: fam_row(fam) for fam in sorted(fam_records)}
    fam_deltas = {}
    for fam in sorted(set(families) | set(parent["families"])):
        new = families.get(fam, {"records": 0, "supervised_tokens": 0})
        old = parent["families"].get(fam, {"records": 0,
                                           "supervised_tokens": 0})
        fam_deltas[fam] = {
            "records_delta": new["records"] - old["records"],
            "supervised_tokens_delta": (new["supervised_tokens"]
                                        - old["supervised_tokens"]),
            "supervised_token_share_delta_pp": round(
                (new.get("supervised_token_share", 0)
                 - old.get("supervised_token_share", 0)) * 100, 4),
        }
    te_total_records = fam_records["typed_edit"]
    te = {
        "records": te_total_records,
        "supervised_tokens": fam_sup["typed_edit"],
        "subforms": {
            sub: {
                "records": sub_records[sub],
                "record_share_of_typed_edit": round(
                    sub_records[sub] / te_total_records, 6),
                "supervised_tokens": sub_sup[sub],
                "supervised_token_share_of_typed_edit": round(
                    sub_sup[sub] / fam_sup["typed_edit"], 6),
            } for sub in sorted(sub_records)
        },
        "detail_counts": {k: sub_detail[k] for k in sorted(sub_detail)},
        "classification": parent["typed_edit_split"]["classification"],
    }
    te_parent = parent["typed_edit_split"]
    te_deltas = {
        "records_delta": te_total_records - te_parent["records"],
        "supervised_tokens_delta": (fam_sup["typed_edit"]
                                    - te_parent["supervised_tokens"]),
        "subform_records_delta": {
            sub: (sub_records.get(sub, 0)
                  - te_parent["subforms"].get(sub, {}).get("records", 0))
            for sub in sorted(set(sub_records)
                              | set(te_parent["subforms"]))},
    }

    try:
        commit = subprocess.check_output(
            ["git", "-C", YANG, "rev-parse", "HEAD"]).decode().strip()
    except Exception:
        commit = None

    manifest = {
        "snapshot": "v270-natural-mixture-corrected",
        "purpose": ("Corrected frozen full-corpus mixture manifest at "
                    "corpus v270: the v270 natural-mixture snapshot "
                    "with the candidate-v98 EXCLUSION_LEDGER applied. "
                    "This is the training file for the v270 "
                    "full-corpus Tinker run (Avinash's direct word "
                    "in chat, Dec 13, 2026)."),
        "corpus_commit": commit,
        "parent_snapshot": {
            "manifest": "yang-learn/tinker-snapshot-v270/MIXTURE_MANIFEST.json",
            "combined_file": parent["combined_file"],
        },
        "exclusions": {
            "ledger": ("yang-learn/tinker-candidate-v98/"
                       "EXCLUSION_LEDGER.json"),
            "ledger_snapshot": ledger["snapshot"],
            "ledger_directive": ledger["directive"],
            "removed_count": len(removed),
            "removed": [
                {
                    "train_record_id": r["train_record_id"],
                    "train_source_file": r["train_source_file"],
                    "collided_with_set": r["collided_with"]["set"],
                    "collided_with_record_id": r["collided_with"]["record_id"],
                    "prompt_sha256": r["prompt_sha256"],
                } for r in removed
            ],
            "match_method": ("prompt-only: sha256 of the raw prompt "
                             "string (the ledger's own method); "
                             "verified that exactly these 7 records "
                             "in the combined file carry the ledger's "
                             "5 distinct prompt hashes -- the dropped "
                             "ID set is asserted equal to the ledger "
                             "ID set, so no v248..v270 record was "
                             "dropped"),
            "duplicates_policy": ("within-train duplicate "
                                  "prompt+completion pairs kept with "
                                  "multiplicities (Codex #414)"),
        },
        "combined_file": {
            "path": ("yang-learn/tinker-snapshot-v270/corrected/"
                     "train_v270_combined_corrected.jsonl"),
            "records": EXPECTED_RECORDS,
            "bytes": out_bytes,
            "sha256": out_sha,
            "sha256_verified_by": ("independent second filter pass "
                                   "over the combined file reproduced "
                                   "count and sha256 exactly"),
            "construction": ("byte-preserving line filter of the "
                             "v270 combined file dropping exactly "
                             "the 7 EXCLUSION_LEDGER records; every "
                             "other line written unchanged, in order; "
                             "no dedupe, no rebalancing"),
            "storage": ("NOT committed to git: it exceeds GitHub's "
                        "100 MB single-file limit and this repo "
                        "uses no LFS, exactly as the v143 line. It "
                        "lives on disk at the path above and is "
                        "byte-identically reproducible from the "
                        "committed sources (parent builder then this "
                        "builder; sha256 verified above). The "
                        "builder, manifest and summary are committed."),
        },
        "token_method": parent["token_method"] | {
            "total_supervised_tokens": total_sup,
            "total_tokens": total_tot,
        },
        "families": families,
        "family_deltas_vs_uncorrected": fam_deltas,
        "typed_edit_split": te,
        "typed_edit_deltas_vs_uncorrected": te_deltas,
        "natural_mixture_statement": (
            "Applying the ledger removes 7 of 195,642 records "
            "(0.004%). The natural-mixture conclusion of the parent "
            "manifest is unchanged: the v270 run trains on this "
            "mixture as it stands, with the ledger exclusions "
            "applied."),
        "checks": {
            "duplicate_prompt_completion_pairs": {
                "duplicate_groups": len(dup_pairs),
                "duplicate_records_beyond_first": dup_records,
                "duplicate_groups_by_family": dict(dup_by_family),
                "note": ("recounted on the corrected file; kept "
                         "with multiplicities per Codex #414"),
            },
            "prompt_overlap_dev": {
                "dev_records": dev_total,
                "overlapping_prompts": dev_overlap,
                "overlapping_train_record_ids": dev_ids,
                "note": ("was 2 in the uncorrected snapshot "
                         "(C-SR-043, C-TE-035); both were ledger "
                         "exclusions and are now removed")},
            "prompt_overlap_holdout": {
                "holdout_records": hold_total,
                "overlapping_prompts": hold_overlap,
                "overlapping_train_record_ids": hold_ids,
                "accounting": ("corpus/held_out_v3.jsonl + "
                               "corpus/holdout_v4..v270.jsonl; "
                               "hash-only")},
            "prompt_overlap_base_held_out_file": {
                "records": base_total,
                "overlapping_prompts": base_overlap,
                "overlapping_train_record_ids": base_ids,
                "note": ("yang-learn/held_out.jsonl (8 records, "
                         "v1-era), outside the corpus holdout "
                         "accounting; checked separately")},
            "prompt_overlap_bench_v1": {
                "records": bench_total,
                "overlapping_prompts": bench_overlap,
                "overlapping_train_record_ids": bench_ids,
                "accounting": "corpus/benchmark.jsonl",
                "note": ("the 5 benchmark-colliding train records "
                         "(vs B-IV-043/044/046) were ledger "
                         "exclusions and are now removed")},
            "prompt_overlap_bench214_unsealed": {
                "records": b214_total,
                "overlapping_prompts": b214_overlap,
                "overlapping_train_record_ids": b214_ids,
                "accounting": ("tinker-bench/bench214/benchmark.jsonl "
                               "only; the sealed 8 were not read")},
            "prompt_overlap_netconfeval": {
                "translation_records": nce_t_total,
                "translation_overlapping_prompts": nce_t_overlap,
                "conflict_records": nce_c_total,
                "conflict_overlapping_prompts": nce_c_overlap,
                "accounting": ("benchmarks/netconfeval step-1 sets, "
                               "human_language field")},
        },
    }
    with open(MANIFEST, "w") as f:
        json.dump(manifest, f, indent=1, sort_keys=False)
    print(f"manifest written: {MANIFEST}")

    # ---- human summary
    L = []
    L.append("# v270 frozen corpus -- CORRECTED natural mixture manifest")
    L.append("")
    L.append(f"Corrected combined train file: "
             f"`train_v270_combined_corrected.jsonl` -- "
             f"{EXPECTED_RECORDS:,} records, {out_bytes:,} bytes, "
             f"sha256 `{out_sha}` (verified by an independent second "
             f"filter pass).")
    L.append("")
    L.append("Construction: the frozen v270 combined file "
             "(`../train_v270_combined.jsonl`, 195,642 records) with "
             "the candidate-v98 EXCLUSION_LEDGER applied -- a "
             "byte-preserving line filter dropping exactly the 7 "
             "ledger records (prompt-sha256 match, the ledger's own "
             "method; the dropped ID set is asserted equal to the "
             "ledger ID set, so no v248..v270 record was dropped). "
             "No dedupe (within-train duplicate pairs kept with "
             "multiplicities, Codex #414), no rebalancing. Built by "
             "`build_corrected_snapshot.py`; full detail in "
             "`MIXTURE_MANIFEST_CORRECTED.json`.")
    L.append("")
    L.append("Storage: the corrected combined file itself is not in "
             "git -- it exceeds GitHub's 100 MB single-file limit "
             "and this repo uses no LFS, exactly as the v143 line. "
             "It lives on disk at `yang-learn/tinker-snapshot-v270/"
             "corrected/train_v270_combined_corrected.jsonl` and is "
             "byte-identically reproducible from the committed "
             "sources (parent builder, then this builder).")
    L.append("")
    L.append("## The 7 exclusions (candidate-v98 EXCLUSION_LEDGER)")
    L.append("")
    L.append("| train record | source | collided with |")
    L.append("|---|---|---|")
    for r in removed:
        L.append(f"| {r['train_record_id']} | "
                 f"{r['train_source_file']} | "
                 f"{r['collided_with']['set']} "
                 f"{r['collided_with']['record_id']} |")
    L.append("")
    L.append("Supervised tokens counted with the tml_v0 renderer "
             "exactly as in the parent manifest "
             "(TrainOnWhat.ALL_ASSISTANT_MESSAGES). Totals: "
             f"{total_sup:,} supervised tokens of {total_tot:,} total "
             f"tokens (uncorrected: "
             f"{parent['token_method']['total_supervised_tokens']:,} "
             f"of {parent['token_method']['total_tokens']:,}).")
    L.append("")
    L.append("## The corrected natural mixture (deltas vs uncorrected)")
    L.append("")
    L.append("| family | records | Δ records | record share | supervised tokens | Δ sup tokens | token share |")
    L.append("|---|---:|---:|---:|---:|---:|---:|")
    for fam in sorted(fam_records, key=lambda f: -fam_sup[f]):
        r = families[fam]
        d = fam_deltas[fam]
        L.append(f"| {fam} | {r['records']:,} | "
                 f"{d['records_delta']:+,} | {r['record_share']:.2%} | "
                 f"{r['supervised_tokens']:,} | "
                 f"{d['supervised_tokens_delta']:+,} | "
                 f"{r['supervised_token_share']:.2%} |")
    L.append("")
    L.append("## typed_edit split (corrected)")
    L.append("")
    L.append("| subform | records | Δ records | share of typed_edit | supervised tokens | token share of typed_edit |")
    L.append("|---|---:|---:|---:|---:|")
    for sub in sorted(sub_records, key=lambda s: -sub_sup[s]):
        s = te["subforms"][sub]
        L.append(f"| {sub} | {s['records']:,} | "
                 f"{te_deltas['subform_records_delta'].get(sub, 0):+,} | "
                 f"{s['record_share_of_typed_edit']:.2%} | "
                 f"{s['supervised_tokens']:,} | "
                 f"{s['supervised_token_share_of_typed_edit']:.2%} |")
    L.append("")
    L.append("Detail counts (key form within plain_legacy; error codes "
             "within negative_string_error; reasons within other):")
    L.append("")
    for k in sorted(sub_detail):
        old = te_parent["detail_counts"].get(k, 0)
        delta = sub_detail[k] - old
        suffix = f" (Δ {delta:+,} vs uncorrected)" if delta else ""
        L.append(f"- `{k}`: {sub_detail[k]:,}{suffix}")
    L.append("")
    L.append("## Sanity checks (corrected file)")
    L.append("")
    L.append(f"- Duplicate prompt+completion pairs inside the "
             f"corrected train set: {len(dup_pairs)} groups, "
             f"{dup_records} records beyond the first occurrence "
             f"(kept with multiplicities, Codex #414).")
    L.append(f"- Prompt-hash overlap vs dev split ({dev_total:,} "
             f"records): {dev_overlap} (uncorrected: 2 -- C-SR-043, "
             f"C-TE-035, both ledger exclusions).")
    L.append(f"- Prompt-hash overlap vs corpus holdouts "
             f"({hold_total:,} records): {hold_overlap}.")
    L.append(f"- Prompt-hash overlap vs the v1-era "
             f"`yang-learn/held_out.jsonl` ({base_total} records): "
             f"{base_overlap}.")
    L.append(f"- Prompt-hash overlap vs bench v1 "
             f"`corpus/benchmark.jsonl` ({bench_total} records): "
             f"{bench_overlap} (the 5 benchmark-colliding records "
             f"were ledger exclusions).")
    L.append(f"- Prompt-hash overlap vs bench214 unsealed "
             f"({b214_total} records; sealed 8 not read): "
             f"{b214_overlap}.")
    L.append(f"- Prompt-hash overlap vs NetConfEval step-1 "
             f"(translation {nce_t_total:,}, conflict "
             f"{nce_c_total:,}): {nce_t_overlap} / {nce_c_overlap}.")
    L.append("")
    L.append("## Conclusion")
    L.append("")
    L.append("Removing 7 of 195,642 records (0.004%) leaves the "
             "natural mixture unchanged in every practical respect, "
             "and with the exclusions applied the corrected snapshot "
             "has zero prompt overlap with dev, holdouts, bench v1, "
             "bench214 and NetConfEval. This corrected file is the "
             "v270 training snapshot.")
    L.append("")
    with open(SUMMARY, "w") as f:
        f.write("\n".join(L))
    print(f"summary written: {SUMMARY}")


if __name__ == "__main__":
    main()
