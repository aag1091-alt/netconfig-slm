#!/usr/bin/env python3
"""Build the frozen v270 full-corpus combined train file and its
natural-mixture manifest (data prep for the v270 training run,
authorized by Avinash in chat Dec 13, 2026).

Construction follows the v143 snapshot convention, extended past
the v247 release-candidate freeze (Codex #408/#410 prep):

  combined = release-candidate-v247/train_v247_combined.jsonl
             (189,393 records, sha256 52340ec0...d238, asserted)
           + corpus/train_v248..v270_additions.jsonl in version
             order (6,249 records)
           = 195,642 records. The build ABORTS on any other total.

The v247 freeze file is itself the byte-preserving concatenation
of corpus/train.jsonl + train_v*_additions.jsonl (v<=247), so this
is the same combined file the v143 convention would produce for
v270. Source records are written unchanged -- no dedupe, no
exclusion, no rebalancing. Exclusions live in corrected/ (the
candidate-v98 EXCLUSION_LEDGER, as in the v143 corrected build).

Supervised tokens: the exact tml_v0 renderer method of
skill-tranche/build_arms.py (make_token_counter --
TrainOnWhat.ALL_ASSISTANT_MESSAGES, weights > 0), imported, not
reimplemented. typed_edit classification imported from the v143
snapshot builder, not reimplemented.

Checks (reported, never repaired):
  - record total must equal 195,642 or the build aborts;
  - duplicate prompt+completion pairs inside the combined set;
  - prompt-sha256 overlap of combined train vs dev (12,380),
    corpus holdouts (38,251; hash-only -- holdout content is
    never retained, copied, or printed), the v1-era
    yang-learn/held_out.jsonl, bench v1 (corpus/benchmark.jsonl),
    bench214 unsealed 206 (the sealed 8 are NOT read), and the
    NetConfEval step-1 sets (human_language field).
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
OUT = os.path.join(HERE, "train_v270_combined.jsonl")
MANIFEST = os.path.join(HERE, "MIXTURE_MANIFEST.json")
SUMMARY = os.path.join(HERE, "MIXTURE.md")
EXPECTED_TRAIN = 195642
EXPECTED_ADDITIONS = 6249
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
    """Hash-only prompt set for an eval/holdout file set; record
    content is never retained (prior-audit method)."""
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
    # ---- source inventory: freeze + v248..v270 additions
    freeze_sha = sha256_file(FREEZE)
    if freeze_sha != FREEZE_SHA256:
        print(f"ABORT: v247 freeze sha256 {freeze_sha} != "
              f"{FREEZE_SHA256}")
        sys.exit(1)
    additions = sorted(
        (p for p in glob.glob(os.path.join(
            CORPUS, "train_v*_additions.jsonl"))
         if 248 <= ver_of(p) <= 270), key=ver_of)
    versions = [ver_of(p) for p in additions]
    if versions != list(range(248, 271)):
        print(f"ABORT: additions versions {versions} != 248..270")
        sys.exit(1)
    train_files = [FREEZE] + additions

    dev_files = [os.path.join(CORPUS, "dev.jsonl")] + sorted(
        glob.glob(os.path.join(CORPUS, "dev_v*_additions.jsonl")),
        key=ver_of)
    holdout_files = [os.path.join(CORPUS, "held_out_v3.jsonl")] + sorted(
        glob.glob(os.path.join(CORPUS, "holdout_v*.jsonl")), key=ver_of)
    base_held_out = os.path.join(YANG, "held_out.jsonl")

    # ---- concatenate byte-preserving + per-file inventory
    inventory = []
    n = 0
    with open(OUT, "wb") as out:
        for path in train_files:
            data = open(path, "rb").read()
            # v256/v262/v268 additions are empty files (the +0-train
            # dev-quota tranches); an empty file trivially satisfies
            # the line-boundary invariant.
            assert not data or data.endswith(b"\n"), \
                f"{path} lacks trailing newline"
            cnt = data.count(b"\n")
            inventory.append({
                "file": os.path.relpath(path, YANG),
                "version": ("v247-freeze" if path == FREEZE
                            else ver_of(path)),
                "records": cnt,
                "bytes": len(data),
                "sha256": hashlib.sha256(data).hexdigest(),
            })
            out.write(data)
            n += cnt
    if inventory[0]["records"] != FREEZE_RECORDS:
        print(f"ABORT: freeze records {inventory[0]['records']} != "
              f"{FREEZE_RECORDS}")
        sys.exit(1)
    add_n = sum(e["records"] for e in inventory[1:])
    if add_n != EXPECTED_ADDITIONS:
        print(f"ABORT: additions total {add_n} != {EXPECTED_ADDITIONS}")
        sys.exit(1)
    if n != EXPECTED_TRAIN:
        print(f"ABORT: combined total {n} != expected {EXPECTED_TRAIN}")
        sys.exit(1)
    combined_sha = sha256_file(OUT)
    combined_bytes = os.path.getsize(OUT)
    print(f"combined: {n} records, sha256 {combined_sha}")

    # ---- parse pass: families, typed_edit split, dup hashes,
    #      train prompt-hash set (streaming; records not retained
    #      beyond counters, full list kept only for token pass)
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
    assert len(records) == EXPECTED_TRAIN
    dup_pairs = {h: c for h, c in pair_counts.items() if c > 1}
    dup_records = sum(c - 1 for c in dup_pairs.values())
    pair_family = {}
    for rec in records:
        pair_family.setdefault(pair_hash(rec), rec["family"])
    dup_by_family = Counter(pair_family[h] for h in dup_pairs)

    def overlap(files, field="prompt"):
        hashes, total = prompt_hashes(files, field=field)
        hits = train_prompt_hashes & hashes
        ids = sorted(rid for h in hits for rid in ids_by_prompt[h])
        return total, len(hits), ids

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
    print(f"dup pair groups: {len(dup_pairs)}, dup records: {dup_records}")
    print(f"dev overlap: {dev_overlap} (dev {dev_total}); "
          f"holdout overlap: {hold_overlap} (holdout {hold_total}); "
          f"base held_out.jsonl overlap: {base_overlap} (of {base_total}); "
          f"bench v1 overlap: {bench_overlap} (of {bench_total}); "
          f"bench214 overlap: {b214_overlap} (of {b214_total}); "
          f"netconfeval translation overlap: {nce_t_overlap} "
          f"(of {nce_t_total}); conflict overlap: {nce_c_overlap} "
          f"(of {nce_c_total})")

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

    def fam_row(fam):
        return {
            "records": fam_records[fam],
            "record_share": round(fam_records[fam] / EXPECTED_TRAIN, 6),
            "supervised_tokens": fam_sup[fam],
            "supervised_token_share": round(fam_sup[fam] / total_sup, 6),
            "total_tokens": fam_tot[fam],
            "avg_supervised_tokens_per_record": round(
                fam_sup[fam] / fam_records[fam], 2),
        }

    families = {fam: fam_row(fam) for fam in sorted(fam_records)}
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
        "classification": (
            "v143 snapshot builder rules (imported from "
            "tinker-snapshot-v143/build_snapshot_data.py): keys map "
            "on any edit or edit target -> keys_form; edits with no "
            "keys map -> plain_legacy (key_form detail from 'key' "
            "in target: with_key/keyless/mixed); string 'error' "
            "envelope -> negative_string_error (detail = error "
            "code); anything else -> other (detail = reason)"),
    }

    try:
        commit = subprocess.check_output(
            ["git", "-C", YANG, "rev-parse", "HEAD"]).decode().strip()
    except Exception:
        commit = None

    manifest = {
        "snapshot": "v270-natural-mixture",
        "purpose": ("Frozen full-corpus mixture manifest at corpus "
                    "v270 -- the training snapshot for the v270 "
                    "full-corpus Tinker run authorized by Avinash "
                    "in chat Dec 13, 2026. Exclusions are applied "
                    "in corrected/ (candidate-v98 EXCLUSION_LEDGER), "
                    "as in the v143 line."),
        "corpus_commit": commit,
        "combined_file": {
            "path": "yang-learn/tinker-snapshot-v270/train_v270_combined.jsonl",
            "records": EXPECTED_TRAIN,
            "bytes": combined_bytes,
            "sha256": combined_sha,
            "construction": ("byte-preserving concatenation of the "
                             "v247 release-candidate freeze "
                             "(release-candidate-v247/"
                             "train_v247_combined.jsonl, sha256 "
                             "asserted) + corpus/train_v248..v270 "
                             "additions in version order; source "
                             "record format unchanged; no dedupe, "
                             "no exclusions, no rebalancing"),
            "storage": ("NOT committed to git: it exceeds GitHub's "
                        "100 MB single-file limit and this repo "
                        "uses no LFS (same as the v143 snapshot). "
                        "It lives on disk at the path above and is "
                        "byte-identically reproducible from the "
                        "committed sources with build_snapshot_data.py."),
        },
        "source_files": inventory,
        "token_method": {
            "renderer": "tml_v0",
            "counter": "skill-tranche/build_arms.py make_token_counter "
                       "(tinker_cookbook get_renderer, "
                       "TrainOnWhat.ALL_ASSISTANT_MESSAGES, "
                       "supervised = weights > 0)",
            "model_id": "thinkingmachines/Inkling-2-Mini:peft:65536:free",
            "total_supervised_tokens": total_sup,
            "total_tokens": total_tot,
        },
        "families": families,
        "typed_edit_split": te,
        "natural_mixture_statement": (
            "The mixture below is the corpus exactly as generated "
            "through v270 -- natural proportions, no rebalancing, "
            "no upsampling, no exclusions (the EXCLUSION_LEDGER is "
            "applied only in corrected/)."),
        "checks": {
            "duplicate_prompt_completion_pairs": {
                "duplicate_groups": len(dup_pairs),
                "duplicate_records_beyond_first": dup_records,
                "duplicate_groups_by_family": dict(dup_by_family),
                "note": ("counts duplicates present in the source "
                         "files; concatenation introduced none and "
                         "no source file was modified; kept with "
                         "multiplicities per Codex #414"),
            },
            "prompt_overlap_dev": {
                "dev_records": dev_total,
                "overlapping_prompts": dev_overlap,
                "overlapping_train_record_ids": dev_ids,
                "note": ("the known pre-existing v1-era collisions; "
                         "both records are EXCLUSION_LEDGER entries "
                         "and are removed in corrected/")},
            "prompt_overlap_holdout": {
                "holdout_records": hold_total,
                "overlapping_prompts": hold_overlap,
                "overlapping_train_record_ids": hold_ids,
                "accounting": ("corpus/held_out_v3.jsonl + "
                               "corpus/holdout_v4..v270.jsonl; "
                               "hash-only, holdout content never "
                               "retained")},
            "prompt_overlap_base_held_out_file": {
                "records": base_total,
                "overlapping_prompts": base_overlap,
                "overlapping_train_record_ids": base_ids,
                "note": ("yang-learn/held_out.jsonl (8 records, "
                         "v1-era) is outside the corpus holdout "
                         "accounting; checked separately")},
            "prompt_overlap_bench_v1": {
                "records": bench_total,
                "overlapping_prompts": bench_overlap,
                "overlapping_train_record_ids": bench_ids,
                "accounting": "corpus/benchmark.jsonl",
                "note": ("the known pre-existing v1-era collisions; "
                         "the colliding records are EXCLUSION_LEDGER "
                         "entries and are removed in corrected/")},
            "prompt_overlap_bench214_unsealed": {
                "records": b214_total,
                "overlapping_prompts": b214_overlap,
                "overlapping_train_record_ids": b214_ids,
                "accounting": ("tinker-bench/bench214/benchmark.jsonl "
                               "only; the sealed 8 "
                               "(bench214/held_out.jsonl) were not "
                               "read")},
            "prompt_overlap_netconfeval": {
                "translation_records": nce_t_total,
                "translation_overlapping_prompts": nce_t_overlap,
                "conflict_records": nce_c_total,
                "conflict_overlapping_prompts": nce_c_overlap,
                "accounting": ("benchmarks/netconfeval/"
                               "step_1_spec_translation.jsonl + "
                               "step_1_spec_conflict.jsonl, "
                               "human_language field, sha256 "
                               "intersection (v247 audit method)")},
        },
    }
    with open(MANIFEST, "w") as f:
        json.dump(manifest, f, indent=1, sort_keys=False)
    print(f"manifest written: {MANIFEST}")

    # ---- human summary
    lines = []
    lines.append("# v270 frozen corpus -- natural mixture manifest")
    lines.append("")
    lines.append(f"Combined train file: `train_v270_combined.jsonl` -- "
                 f"{EXPECTED_TRAIN:,} records, {combined_bytes:,} bytes, "
                 f"sha256 `{combined_sha}`.")
    lines.append("")
    lines.append("Construction: byte-preserving concatenation of the "
                 "v247 release-candidate freeze "
                 "(`../release-candidate-v247/train_v247_combined.jsonl`, "
                 "189,393 records, sha256 asserted) + every "
                 "`train_v248..v270_additions.jsonl` in version order "
                 "(6,249 records). No dedupe, no exclusions (the "
                 "EXCLUSION_LEDGER is applied in `corrected/`), no "
                 "rebalancing. Built by `build_snapshot_data.py`; "
                 "full per-file inventory and hashes in "
                 "`MIXTURE_MANIFEST.json`.")
    lines.append("")
    lines.append("Storage: the combined file itself is not in git -- "
                 "it exceeds GitHub's 100 MB single-file limit and "
                 "this repo uses no LFS (same as the v143 snapshot). "
                 "It lives on disk at `yang-learn/tinker-snapshot-v270/"
                 "train_v270_combined.jsonl` and is byte-identically "
                 "reproducible from the committed sources with the "
                 "committed builder.")
    lines.append("")
    lines.append("Supervised tokens counted with the tml_v0 renderer "
                 "exactly as in `skill-tranche/build_arms.py` "
                 "(TrainOnWhat.ALL_ASSISTANT_MESSAGES). Totals: "
                 f"{total_sup:,} supervised tokens of {total_tot:,} "
                 "total tokens.")
    lines.append("")
    lines.append("## The natural mixture (as it stands -- nothing adjusted)")
    lines.append("")
    lines.append("| family | records | record share | supervised tokens | token share | avg sup/record |")
    lines.append("|---|---:|---:|---:|---:|---:|")
    for fam in sorted(fam_records, key=lambda f: -fam_sup[f]):
        r = families[fam]
        lines.append(f"| {fam} | {r['records']:,} | "
                     f"{r['record_share']:.2%} | "
                     f"{r['supervised_tokens']:,} | "
                     f"{r['supervised_token_share']:.2%} | "
                     f"{r['avg_supervised_tokens_per_record']:.1f} |")
    lines.append("")
    lines.append("## typed_edit split (replay-arm lesson: form matters)")
    lines.append("")
    lines.append("| subform | records | share of typed_edit | supervised tokens | token share of typed_edit |")
    lines.append("|---|---:|---:|---:|---:|")
    for sub in sorted(sub_records, key=lambda s: -sub_sup[s]):
        s = te["subforms"][sub]
        lines.append(f"| {sub} | {s['records']:,} | "
                     f"{s['record_share_of_typed_edit']:.2%} | "
                     f"{s['supervised_tokens']:,} | "
                     f"{s['supervised_token_share_of_typed_edit']:.2%} |")
    lines.append("")
    lines.append("Detail counts (key form within plain_legacy; error "
                 "codes within negative_string_error; reasons within "
                 "other):")
    lines.append("")
    for k in sorted(sub_detail):
        lines.append(f"- `{k}`: {sub_detail[k]:,}")
    lines.append("")
    lines.append("## Sanity checks")
    lines.append("")
    lines.append(f"- Duplicate prompt+completion pairs inside the "
                 f"combined train set: {len(dup_pairs)} groups, "
                 f"{dup_records} records beyond the first occurrence "
                 f"(present in the source files; concatenation "
                 f"introduced none; no source file modified; kept "
                 f"with multiplicities per Codex #414).")
    lines.append(f"- Prompt-hash overlap vs dev split "
                 f"({dev_total:,} records): {dev_overlap} "
                 f"({', '.join(dev_ids)} -- v1-era collisions, both "
                 f"EXCLUSION_LEDGER records, removed in corrected/).")
    lines.append(f"- Prompt-hash overlap vs corpus holdouts "
                 f"({hold_total:,} records): {hold_overlap}.")
    lines.append(f"- Prompt-hash overlap vs the v1-era "
                 f"`yang-learn/held_out.jsonl` ({base_total} records, "
                 f"outside the holdout accounting): {base_overlap}.")
    lines.append(f"- Prompt-hash overlap vs bench v1 "
                 f"`corpus/benchmark.jsonl` ({bench_total} records): "
                 f"{bench_overlap} (v1-era collisions; the colliding "
                 f"records are EXCLUSION_LEDGER entries, removed in "
                 f"corrected/).")
    lines.append(f"- Prompt-hash overlap vs bench214 unsealed "
                 f"({b214_total} records; sealed 8 not read): "
                 f"{b214_overlap}.")
    lines.append(f"- Prompt-hash overlap vs NetConfEval step-1 "
                 f"(translation {nce_t_total:,}, conflict "
                 f"{nce_c_total:,}): {nce_t_overlap} / {nce_c_overlap}.")
    lines.append("")
    lines.append("The training run trains on the corrected derivative "
                 "in `corrected/` (EXCLUSION_LEDGER applied), exactly "
                 "as the v143 run trained on its corrected snapshot.")
    lines.append("")
    with open(SUMMARY, "w") as f:
        f.write("\n".join(lines))
    print(f"summary written: {SUMMARY}")


if __name__ == "__main__":
    main()
