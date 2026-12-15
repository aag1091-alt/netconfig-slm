#!/usr/bin/env python3
"""Controlled v247 blend build (Codex board #438 spec, pinned #440;
follow-ups #444/#446/#448). DATA PREP ONLY: no training, no
publishing, $0 spend. Reserved holdouts stay sealed: holdout/bench/dev
files are read ONLY to hash their prompt field for the overlap audit;
no holdout content is copied, printed, or stored. The bench214 sealed
8 are never read (the bench214 reference file is the unsealed 206, as
in the prior clean-candidate manifest).

Run with: yang-learn/tinker-smoke/.venv/bin/python (needs
tinker-cookbook for the pinned token counter).

Method
------
Input: release-candidate-v247/train_v247_clean_candidate.jsonl
(189,386 records, sha256 5de42fdc...c6e8), the byte-preserving line
filter of the v247 freeze with the 7 v98-ledger exclusions removed.

v71 membership (by source/version identity, NOT line position alone):
  1. Provenance: read corpus/train.jsonl + corpus/train_v*_additions
     for every source file in FREEZE_MANIFEST_V247.json with
     version <= 71, in freeze order; the ordered (id, prompt_sha256)
     sequence must total exactly 105,406 records and its per-family
     counts must equal tinker-full/DATA_MANIFEST.json (the v71
     training set).
  2. Positional cross-check: the first 105,406 lines of the combined
     freeze file must reproduce that exact provenance sequence.
  3. Clean-candidate assignment: walk the combined file and the clean
     candidate together (the clean file is an in-order byte filter of
     the combined file), assigning each clean record the source
     version of its combined-file line. The 7 ledger records (all in
     the v<=71 segment) are absent, so the eligible v71 baseline
     inside the clean candidate is 105,399 records and the post-v71
     eligible depth is the remaining 83,987. All three counts are
     asserted.

Taxonomy (frozen BEFORE any token counting or selection; written to
TAXONOMY_FREEZE_V247.json from record metadata only):
  stratum = task family x output dialect, where "output dialect" is
  derived ONLY from fields present in the records, is stable across
  corpus versions (origin's version suffix is never used), and
  classifies the form of the completion:
    instance_validity : fact.intended_verdict (valid | invalid)
    path_meaning      : completion form -- "glossed" if the completion
                        contains " Meaning: "; else "type_only" if
                        fact carries a "type"; else "prose_other"
                        (the when/must/structure prose records)
    revised_schema    : fact.answer.verdict (allowed | not_allowed);
                        for the 4 v1-era records with no fact.answer,
                        the completion's leading Yes/No is used
                        (Yes -> allowed, No -> not_allowed)
    state_reconstruction : FAMILY-ONLY (dialect = "full_state", the
                        uniform task_form; no categorical
                        output-form field exists in the metadata --
                        disclosed, per spec)
    typed_edit        : subform per tinker-snapshot-v143/
                        build_snapshot_data.py classify_typed_edit
                        (keys_form | plain_legacy |
                        negative_string_error | other)
    paired_view       : fact.direction (cli_to_yang | yang_to_cli)

Blend (seed 1234):
  - Baseline = the 105,399 eligible v71 records from the clean
    candidate.
  - Supervised tokens counted with the pinned counter:
    skill-tranche/build_arms.py make_token_counter() (tml_v0
    renderer, TrainOnWhat.ALL_ASSISTANT_MESSAGES, tokenizer
    thinkingmachines/Inkling-2-Mini:peft:65536:free).
  - Per stratum, replacement target = 10% of the stratum's baseline
    supervised tokens. Replacement groups (scenario_group is the
    group key; groups are kept whole) are drawn from post-v71 clean
    records OF THE SAME STRATUM ONLY, in stable-hash order
    sha256("1234|<stratum>|<scenario_group>"), greedily adding whole
    groups that do not exceed the target (groups that would overshoot
    are skipped and scanning continues, so the fill lands as near the
    target as whole groups allow without exceeding it).
  - Baseline groups are then removed from the same stratum, in the
    same stable-hash order, accumulating whole groups until the
    removed supervised total is as near as possible to the actual
    replacement supervised total (the nearer of stopping before vs.
    after the crossing group) -- so the blend's total supervised
    tokens equal the baseline's up to whole-group tolerance.
  - Strata with no eligible replacements stay intact; shortfalls
    (target - actual replacement tokens) are reported per stratum.
  - Output order: original clean-candidate file order.

Verification: record counts, sha256 of outputs, token totals, and
hash-only prompt overlap of the blend vs dev (11,554), bench v1
(209), bench214 unsealed (206), corpus holdouts (36,173) and
NetConfEval translation (1,665) / conflict (1,680) -- all must be 0.
"""
import glob
import hashlib
import json
import os
import re
import sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
RC = os.path.dirname(HERE)                       # release-candidate-v247
YANG = os.path.dirname(RC)                       # yang-learn
CORPUS = os.path.join(YANG, "corpus")
NCE = os.path.join(os.path.dirname(os.path.dirname(YANG)),
                   "benchmarks", "netconfeval")
CLEAN = os.path.join(RC, "train_v247_clean_candidate.jsonl")
COMBINED = os.path.join(RC, "train_v247_combined.jsonl")
FREEZE_MANIFEST = os.path.join(RC, "FREEZE_MANIFEST_V247.json")
CLEAN_MANIFEST = os.path.join(RC, "CLEAN_CANDIDATE_MANIFEST_V247.json")
V71_MANIFEST = os.path.join(YANG, "tinker-full", "DATA_MANIFEST.json")

CLEAN_SHA = "5de42fdc78ddfe7e542a9a1bf3ca518664f53f0d96ad42daeb691fcb2ccbc6e8"
CLEAN_RECORDS = 189386
V71_RECORDS = 105406
BASELINE_RECORDS = 105399
POST_V71_RECORDS = 83987
SEED = 1234
REPLACEMENT_FRACTION = 0.10
MAXV = 247

OUT_BLEND = os.path.join(HERE, "train_v247_controlled_blend.jsonl")
OUT_BASELINE = os.path.join(HERE, "train_v71_baseline_eligible.jsonl")
OUT_TAXONOMY = os.path.join(HERE, "TAXONOMY_FREEZE_V247.json")
OUT_BASE_MANIFEST = os.path.join(HERE, "BASELINE_MANIFEST_V247.json")
OUT_BLEND_MANIFEST = os.path.join(HERE, "BLEND_MANIFEST_V247.json")
OUT_SELECTION = os.path.join(HERE, "SELECTION_COUNTS_V247.json")
TOKEN_CACHE = os.path.join(HERE, "token_cache.jsonl")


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


def classify_typed_edit(rec):
    """Copied verbatim in behaviour from
    tinker-snapshot-v143/build_snapshot_data.py."""
    try:
        comp = json.loads(rec["completion"])
    except Exception:
        return "other"
    if not isinstance(comp, dict):
        return "other"
    if "error" in comp:
        if isinstance(comp["error"], str):
            return "negative_string_error"
        return "other"
    if "edits" in comp:
        edits = comp["edits"]
        if not isinstance(edits, list) or not edits:
            return "other"

        def has_keys(e):
            if not isinstance(e, dict):
                return False
            tgt = e.get("target")
            return "keys" in e or (isinstance(tgt, dict) and "keys" in tgt)

        if any(has_keys(e) for e in edits):
            return "keys_form"
        return "plain_legacy"
    return "other"


def dialect_of(rec):
    fam = rec["family"]
    fact = rec.get("fact") or {}
    if fam == "instance_validity":
        return str(fact.get("intended_verdict") or "missing")
    if fam == "path_meaning":
        if " Meaning: " in rec["completion"]:
            return "glossed"
        if "type" in fact:
            return "type_only"
        return "prose_other"
    if fam == "revised_schema":
        ans = fact.get("answer") or {}
        v = ans.get("verdict")
        if v:
            return str(v)
        # 4 v1-era records carry no fact.answer; the completion's
        # leading Yes/No is the verdict form (documented fallback).
        return "allowed" if rec["completion"].startswith("Yes") \
            else "not_allowed"
    if fam == "state_reconstruction":
        return "full_state"  # family-only stratum, disclosed
    if fam == "typed_edit":
        return classify_typed_edit(rec)
    if fam == "paired_view":
        return str(fact.get("direction") or "missing")
    return "unknown"


def stratum_of(rec):
    return rec["family"] + "|" + dialect_of(rec)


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


def group_order_key(stratum, group):
    return hashlib.sha256(
        f"{SEED}|{stratum}|{group}".encode()).hexdigest()


def main():
    assert sha256_file(CLEAN) == CLEAN_SHA, "clean candidate sha mismatch"

    # ---------- v71 membership: provenance from source files ----------
    freeze = json.load(open(FREEZE_MANIFEST))
    v71_files = []  # (relpath, version, records) in freeze order
    total_v71 = 0
    for entry in freeze["source_files"]:
        v = ver_of(entry["file"])
        if v <= 71:
            v71_files.append((entry["file"], v, entry["records"]))
            total_v71 += entry["records"]
    assert total_v71 == V71_RECORDS, total_v71

    provenance = []  # ordered (id, prompt_sha256) for v<=71 sources
    prov_family = Counter()
    for rel, v, expected in v71_files:
        n = 0
        with open(os.path.join(YANG, rel)) as f:
            for line in f:
                if not line.strip():
                    continue
                rec = json.loads(line)
                provenance.append((rec["id"], phash(rec["prompt"])))
                prov_family[rec["family"]] += 1
                n += 1
        assert n == expected, (rel, n, expected)
    assert len(provenance) == V71_RECORDS
    v71_manifest = json.load(open(V71_MANIFEST))
    assert v71_manifest["records_written"] == V71_RECORDS
    assert dict(prov_family) == v71_manifest["per_family"], (
        dict(prov_family), v71_manifest["per_family"])
    print(f"provenance OK: {len(provenance)} v71 records, "
          f"per-family matches DATA_MANIFEST", flush=True)

    # ---------- load combined + clean; assign versions ----------
    with open(COMBINED, "rb") as f:
        combined_lines = f.readlines()
    assert len(combined_lines) == 189393, len(combined_lines)
    # positional cross-check: first V71_RECORDS combined lines == provenance
    for i in range(V71_RECORDS):
        rec = json.loads(combined_lines[i])
        assert (rec["id"], phash(rec["prompt"])) == provenance[i], i
    print("positional cross-check OK: combined head == provenance",
          flush=True)
    # version per combined line, from freeze cumulative counts
    line_version = []
    for entry in freeze["source_files"]:
        line_version.extend([ver_of(entry["file"])] * entry["records"])
    assert len(line_version) == len(combined_lines)

    with open(CLEAN, "rb") as f:
        clean_lines = f.readlines()
    assert len(clean_lines) == CLEAN_RECORDS, len(clean_lines)
    records = []  # dicts with raw line, parsed rec, version
    j = 0
    for raw in clean_lines:
        while combined_lines[j] != raw:
            j += 1
        rec = json.loads(raw)
        records.append({"raw": raw, "rec": rec,
                        "version": line_version[j],
                        "prompt_sha": phash(rec["prompt"])})
        j += 1
    n_base_seg = sum(1 for r in records if r["version"] <= 71)
    n_post = sum(1 for r in records if r["version"] > 71)
    assert n_base_seg == BASELINE_RECORDS, n_base_seg
    assert n_post == POST_V71_RECORDS, n_post
    clean_manifest = json.load(open(CLEAN_MANIFEST))
    ledger_ids = sorted(e["train_record_id"]
                        for e in clean_manifest["exclusions"]["records"])
    assert ledger_ids == ["C-IV-253", "C-IV-256", "C-IV-271", "C-IV-274",
                          "C-SR-043", "C-TE-035", "YL-IV-04"], ledger_ids
    assert not any(r["rec"]["id"] in set(ledger_ids) for r in records)
    print(f"clean assignment OK: baseline segment {n_base_seg}, "
          f"post-v71 {n_post}, ledger ids absent", flush=True)

    # ---------- taxonomy freeze (metadata only, BEFORE selection) ----
    tax_counts = Counter()
    group_counts = Counter()
    for r in records:
        rec = r["rec"]
        s = stratum_of(rec)
        r["stratum"] = s
        r["group"] = rec.get("scenario_group") or ("__solo__:" + rec["id"])
        tax_counts[s] += 1
        group_counts[(s, r["group"])] += 1
    taxonomy = {
        "name": "v247-controlled-blend-taxonomy-freeze",
        "frozen_from": "train metadata of train_v247_clean_candidate.jsonl "
                       "only; computed before any token counting or "
                       "selection in build_controlled_blend_v247.py",
        "stratum_definition": "task family x output dialect",
        "dialect_definition": {
            "instance_validity": "fact.intended_verdict "
                                 "(valid | invalid); present on all "
                                 "records; equals the completion's "
                                 "Valid./Invalid form",
            "path_meaning": "completion form: 'glossed' if completion "
                            "contains ' Meaning: '; else 'type_only' "
                            "if fact carries 'type'; else "
                            "'prose_other' (when/must/structure prose "
                            "records)",
            "revised_schema": "fact.answer.verdict "
                              "(allowed | not_allowed); the 4 v1-era "
                              "records without fact.answer use the "
                              "completion's leading Yes/No "
                              "(Yes->allowed, No->not_allowed)",
            "state_reconstruction": "FAMILY-ONLY: dialect fixed to "
                                    "'full_state' (the uniform "
                                    "task_form); no categorical "
                                    "output-form field exists in the "
                                    "record metadata -- disclosed per "
                                    "spec",
            "typed_edit": "subform per tinker-snapshot-v143/"
                          "build_snapshot_data.py classify_typed_edit: "
                          "keys_form | plain_legacy | "
                          "negative_string_error | other",
            "paired_view": "fact.direction (cli_to_yang | yang_to_cli)",
        },
        "excluded_dimensions": "origin is NOT used as a dialect: its "
                               "value is dominated by a corpus-version "
                               "suffix (template_instance_vNN), which "
                               "would make baseline and post-v71 strata "
                               "disjoint by construction. scenario_group "
                               "is the contrast-group key, not a stratum "
                               "dimension (thousands of values).",
        "seed": SEED,
        "strata_record_counts_clean_candidate": dict(sorted(
            tax_counts.items())),
        "n_strata": len(tax_counts),
        "n_scenario_groups": len(group_counts),
    }
    with open(OUT_TAXONOMY, "w") as f:
        json.dump(taxonomy, f, indent=1)
        f.write("\n")
    print(f"taxonomy frozen: {len(tax_counts)} strata", flush=True)

    # ---------- token pass (pinned counter, cached) ----------
    cache = {}
    if os.path.exists(TOKEN_CACHE):
        with open(TOKEN_CACHE) as f:
            for line in f:
                if line.strip():
                    d = json.loads(line)
                    cache[d["key"]] = (d["sup"], d["tot"])
    sys.path.insert(0, os.path.join(YANG, "skill-tranche"))
    from build_arms import make_token_counter
    count = make_token_counter()
    cache_f = open(TOKEN_CACHE, "a")
    for i, r in enumerate(records):
        rec = r["rec"]
        key = phash(rec["prompt"] + "\x00" + rec["completion"])
        if key not in cache:
            msgs = [{"role": "user", "content": rec["prompt"]},
                    {"role": "assistant", "content": rec["completion"]}]
            sup, tot = count(msgs)
            cache[key] = (sup, tot)
            cache_f.write(json.dumps(
                {"key": key, "sup": sup, "tot": tot}) + "\n")
            cache_f.flush()
        r["sup"], r["tot"] = cache[key]
        if (i + 1) % 20000 == 0:
            print(f"tokenized {i + 1}/{len(records)}", flush=True)
    cache_f.close()
    # pinned-counter spot check (parent-verified samples)
    by_id = {r["rec"]["id"]: r for r in records}
    assert (by_id["C-IV-001"]["sup"], by_id["C-IV-001"]["tot"]) == (6, 318)
    assert (by_id["C-IV-002"]["sup"], by_id["C-IV-002"]["tot"]) == (6, 337)
    assert (by_id["C-IV-003"]["sup"], by_id["C-IV-003"]["tot"]) == (6, 480)
    print("token pass done; spot check C-IV-001/002/003 PASS", flush=True)

    # ---------- baseline ----------
    baseline = [r for r in records if r["version"] <= 71]
    post = [r for r in records if r["version"] > 71]
    assert len(baseline) == BASELINE_RECORDS and len(post) == POST_V71_RECORDS
    base_sup_by_stratum = Counter()
    base_tot_by_stratum = Counter()
    base_rec_by_stratum = Counter()
    for r in baseline:
        base_sup_by_stratum[r["stratum"]] += r["sup"]
        base_tot_by_stratum[r["stratum"]] += r["tot"]
        base_rec_by_stratum[r["stratum"]] += 1
    baseline_sup_total = sum(base_sup_by_stratum.values())
    baseline_tot_total = sum(base_tot_by_stratum.values())
    with open(OUT_BASELINE, "wb") as f:
        for r in baseline:
            f.write(r["raw"])
    baseline_sha = sha256_file(OUT_BASELINE)

    # ---------- per-stratum controlled replacement ----------
    def groups_of(rows):
        g = defaultdict(list)
        for r in rows:
            g[r["group"]].append(r)
        return g

    selection = {}
    removed_keys = set()   # id() of baseline record dicts removed
    added = []             # post-v71 record dicts added
    for s in sorted(base_sup_by_stratum):
        target = REPLACEMENT_FRACTION * base_sup_by_stratum[s]
        pool = groups_of([r for r in post if r["stratum"] == s])
        ordered_pool = sorted(pool, key=lambda g: group_order_key(s, g))
        chosen, chosen_sup = [], 0
        for gname in ordered_pool:
            gsup = sum(r["sup"] for r in pool[gname])
            if chosen_sup + gsup <= target:
                chosen.append(gname)
                chosen_sup += gsup
        # removal: baseline groups nearest the actual replacement total
        base_groups = groups_of([r for r in baseline if r["stratum"] == s])
        ordered_base = sorted(base_groups,
                              key=lambda g: group_order_key(s, g))
        removed, removed_sup = [], 0
        for gname in ordered_base:
            if removed_sup >= chosen_sup:
                break
            gsup = sum(r["sup"] for r in base_groups[gname])
            # nearer of stopping now vs. including this group
            if removed and abs(removed_sup - chosen_sup) <= \
                    abs(removed_sup + gsup - chosen_sup):
                break
            removed.append(gname)
            removed_sup += gsup
        for gname in chosen:
            added.extend(pool[gname])
        for gname in removed:
            for r in base_groups[gname]:
                removed_keys.add(id(r))
        selection[s] = {
            "baseline_records": base_rec_by_stratum[s],
            "baseline_supervised_tokens": base_sup_by_stratum[s],
            "baseline_total_tokens": base_tot_by_stratum[s],
            "replacement_target_supervised_tokens": round(target, 1),
            "replacement_records": sum(len(pool[g]) for g in chosen),
            "replacement_supervised_tokens": chosen_sup,
            "replacement_groups": len(chosen),
            "replacement_rate_of_baseline_supervised":
                round(chosen_sup / base_sup_by_stratum[s], 6)
                if base_sup_by_stratum[s] else 0.0,
            "shortfall_supervised_tokens": round(target - chosen_sup, 1),
            "removed_baseline_records":
                sum(len(base_groups[g]) for g in removed),
            "removed_baseline_supervised_tokens": removed_sup,
            "removed_baseline_groups": len(removed),
            "pool_post_v71_records": sum(len(v) for v in pool.values()),
            "pool_post_v71_supervised_tokens":
                sum(r["sup"] for v in pool.values() for r in v),
            "stratum_supervised_token_delta": chosen_sup - removed_sup,
        }
    kept = [r for r in baseline if id(r) not in removed_keys]
    blend = kept + added
    blend.sort(key=lambda r: records.index(r)) if False else None
    # output in original clean-candidate order
    order = {id(r): i for i, r in enumerate(records)}
    blend.sort(key=lambda r: order[id(r)])
    blend_sup = sum(r["sup"] for r in blend)
    blend_tot = sum(r["tot"] for r in blend)
    with open(OUT_BLEND, "wb") as f:
        for r in blend:
            f.write(r["raw"])
    blend_sha = sha256_file(OUT_BLEND)
    blend_bytes = os.path.getsize(OUT_BLEND)
    print(f"blend: {len(blend)} records, sup {blend_sup} "
          f"(baseline {baseline_sup_total})", flush=True)

    # ---------- hash-only overlap audit (holdouts sealed) ----------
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
    assert (dev_n, bench1_n, bench214_n, hold_n, nce_t_n, nce_c_n) == \
        (11554, 209, 206, 36173, 1665, 1680), \
        (dev_n, bench1_n, bench214_n, hold_n, nce_t_n, nce_c_n)
    blend_prompts = {r["prompt_sha"] for r in blend}
    overlap = {
        "dev_v247": len(blend_prompts & dev_h),
        "bench_v1": len(blend_prompts & bench1_h),
        "bench214_unsealed_206": len(blend_prompts & bench214_h),
        "corpus_holdouts_v3_v247": len(blend_prompts & hold_h),
        "netconfeval_translation": len(blend_prompts & nce_t_h),
        "netconfeval_conflict": len(blend_prompts & nce_c_h),
    }
    assert all(v == 0 for v in overlap.values()), overlap
    print(f"overlap audit all zero: {overlap}", flush=True)

    # ---------- manifests ----------
    total_repl_sup = sum(v["replacement_supervised_tokens"]
                         for v in selection.values())
    total_removed_sup = sum(v["removed_baseline_supervised_tokens"]
                            for v in selection.values())
    base_manifest = {
        "name": "v71-eligible-baseline-from-clean-v247",
        "board": "Codex #438/#440 controlled blend; prep only, $0, "
                 "no training, no publishing",
        "membership": {
            "method": "source/version identity: FREEZE_MANIFEST_V247 "
                      "source files with version <= 71, read in freeze "
                      "order from corpus/; positional cross-check vs "
                      "the combined freeze head; clean-candidate "
                      "versions assigned by in-order byte walk of the "
                      "combined file",
            "v71_source_records": V71_RECORDS,
            "v71_per_family": dict(sorted(prov_family.items())),
            "matches_tinker_full_DATA_MANIFEST": True,
            "ledger_exclusions_in_segment": ledger_ids,
            "eligible_baseline_records": BASELINE_RECORDS,
            "post_v71_clean_records": POST_V71_RECORDS,
        },
        "baseline_file": os.path.basename(OUT_BASELINE),
        "baseline_records": len(baseline),
        "baseline_bytes": os.path.getsize(OUT_BASELINE),
        "baseline_sha256": baseline_sha,
        "supervised_tokens_total": baseline_sup_total,
        "total_tokens_total": baseline_tot_total,
        "token_method": "skill-tranche/build_arms.py "
                        "make_token_counter() (tml_v0, "
                        "ALL_ASSISTANT_MESSAGES, "
                        "thinkingmachines/Inkling-2-Mini:peft:65536:free); "
                        "spot check C-IV-001 6/318, C-IV-002 6/337, "
                        "C-IV-003 6/480 PASS",
        "per_stratum": {
            s: {"records": base_rec_by_stratum[s],
                "supervised_tokens": base_sup_by_stratum[s],
                "total_tokens": base_tot_by_stratum[s],
                "supervised_share": round(
                    base_sup_by_stratum[s] / baseline_sup_total, 6)}
            for s in sorted(base_sup_by_stratum)},
        "taxonomy_file": os.path.basename(OUT_TAXONOMY),
    }
    with open(OUT_BASE_MANIFEST, "w") as f:
        json.dump(base_manifest, f, indent=1)
        f.write("\n")
    with open(OUT_SELECTION, "w") as f:
        json.dump({"seed": SEED,
                   "replacement_fraction": REPLACEMENT_FRACTION,
                   "per_stratum": selection,
                   "totals": {
                       "replacement_supervised_tokens": total_repl_sup,
                       "removed_baseline_supervised_tokens":
                           total_removed_sup,
                       "overall_replacement_rate":
                           round(total_repl_sup / baseline_sup_total, 6),
                   }}, f, indent=1)
        f.write("\n")
    blend_manifest = {
        "name": "v247-controlled-blend",
        "board": "Codex #438 spec pinned in #440; follow-ups "
                 "#444/#446/#448; prep only — no training, no "
                 "publishing, $0",
        "input": {"file": "train_v247_clean_candidate.jsonl",
                  "records": CLEAN_RECORDS, "sha256": CLEAN_SHA},
        "seed": SEED,
        "group_key": "scenario_group (contrast groups preserved whole)",
        "group_order": "sha256('1234|<stratum>|<scenario_group>') "
                       "hex ascending",
        "baseline": {"records": len(baseline),
                     "supervised_tokens": baseline_sup_total,
                     "total_tokens": baseline_tot_total,
                     "sha256": baseline_sha,
                     "manifest": os.path.basename(OUT_BASE_MANIFEST)},
        "blend": {"file": os.path.basename(OUT_BLEND),
                  "records": len(blend), "bytes": blend_bytes,
                  "sha256": blend_sha,
                  "supervised_tokens": blend_sup,
                  "total_tokens": blend_tot,
                  "supervised_token_delta_vs_baseline":
                      blend_sup - baseline_sup_total,
                  "construction": "eligible v71 baseline with, per "
                                  "stratum, whole scenario_groups "
                                  "removed nearest the replacement "
                                  "total and post-v71 same-stratum "
                                  "whole groups added up to 10% of "
                                  "stratum baseline supervised "
                                  "tokens; output in original "
                                  "clean-candidate order"},
        "replacement": {
            "target_fraction_of_stratum_baseline_supervised":
                REPLACEMENT_FRACTION,
            "replacement_records": len(added),
            "replacement_supervised_tokens": total_repl_sup,
            "removed_baseline_records":
                sum(v["removed_baseline_records"]
                    for v in selection.values()),
            "removed_baseline_supervised_tokens": total_removed_sup,
            "overall_replacement_rate_of_baseline_supervised":
                round(total_repl_sup / baseline_sup_total, 6),
            "per_stratum": selection,
        },
        "taxonomy_file": os.path.basename(OUT_TAXONOMY),
        "selection_counts_file": os.path.basename(OUT_SELECTION),
        "overlap_audit": {
            "method": "sha256(prompt) set intersection; holdout "
                      "content hashed only, never copied/printed; "
                      "bench214 sealed 8 not read (unsealed 206 only)",
            "sets": {"dev_v247": dev_n, "bench_v1": bench1_n,
                     "bench214_unsealed_206": bench214_n,
                     "corpus_holdouts_v3_v247": hold_n,
                     "netconfeval_translation": nce_t_n,
                     "netconfeval_conflict": nce_c_n},
            "prompt_overlap": overlap,
        },
        "gates": "prep only; no training launched, nothing published, "
                 "$0 spent",
    }
    with open(OUT_BLEND_MANIFEST, "w") as f:
        json.dump(blend_manifest, f, indent=1)
        f.write("\n")
    print(json.dumps({
        "baseline_records": len(baseline),
        "baseline_supervised": baseline_sup_total,
        "blend_records": len(blend), "blend_supervised": blend_sup,
        "blend_sha256": blend_sha,
        "replacement_records": len(added),
        "replacement_supervised": total_repl_sup,
        "overall_replacement_rate":
            round(total_repl_sup / baseline_sup_total, 6),
        "overlap": overlap}, indent=1))


if __name__ == "__main__":
    main()
