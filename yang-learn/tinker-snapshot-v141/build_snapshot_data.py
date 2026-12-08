#!/usr/bin/env python3
"""Build the frozen v141 full-corpus combined train file and its
natural-mixture manifest (data prep only — no training, no sampling).

Follows the candidate-v98 snapshot convention (build_candidate_data.py):
the combined file, this builder, and the manifest live together in
yang-learn/tinker-snapshot-v141/.

Combined file: byte-preserving concatenation of corpus/train.jsonl
plus every corpus/train_v*_additions.jsonl in VERSION order
(v2..v141; v92 has no additions file). Source records are written
unchanged — no dedupe, no exclusion, no rebalancing. The v98
EXCLUSION_LEDGER is NOT applied: this is the natural corpus mixture,
which is the point of the preflight (see REPLAY_ARM_RESULTS.md in
skill-tranche/: an engineered mix destroyed breadth; the next
full-corpus run trains on the natural mix or not at all).

Supervised tokens: the exact tml_v0 renderer method of
skill-tranche/build_arms.py (make_token_counter —
TrainOnWhat.ALL_ASSISTANT_MESSAGES, weights > 0), imported, not
reimplemented.

Checks (reported, never repaired):
  - record total must equal 141,422 or the build aborts;
  - duplicate prompt+completion pairs inside the combined train set;
  - prompt-sha256 overlap of combined train vs the dev split
    (dev.jsonl + dev_v*_additions.jsonl) and vs the corpus holdout
    accounting (held_out_v3.jsonl + holdout_v4..v141.jsonl =
    21,743 records; the 8-record yang-learn/held_out.jsonl base file
    is checked as an extra set and reported separately).

typed_edit subform split (generalizes skill-tranche/
build_replay_manifest.py to the whole corpus): completion parsed as
JSON; "error" string envelope -> negative_string_error; "edits" list
where any edit or edit target carries a "keys" map -> keys_form;
"edits" without any keys map -> plain_legacy (with key-form
breakdown with_key/keyless/mixed from "key" in target); anything
else -> other (reason recorded).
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
OUT = os.path.join(HERE, "train_v141_combined.jsonl")
MANIFEST = os.path.join(HERE, "MIXTURE_MANIFEST.json")
SUMMARY = os.path.join(HERE, "MIXTURE.md")
EXPECTED_TRAIN = 141422
EXPECTED_DEV = 7423
EXPECTED_HOLDOUT = 21743


def ver_of(path):
    m = re.search(r"_v(\d+)[_.]", os.path.basename(path))
    return int(m.group(1)) if m else 1


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def load_records(path):
    with open(path) as f:
        return [json.loads(line) for line in f if line.strip()]


def prompt_hash(rec):
    return hashlib.sha256(rec["prompt"].encode()).hexdigest()


def pair_hash(rec):
    return hashlib.sha256(
        (rec["prompt"] + "\x00" + rec["completion"]).encode()).hexdigest()


def classify_typed_edit(rec):
    """Return (subform, detail) per the replay-manifest rules."""
    try:
        comp = json.loads(rec["completion"])
    except Exception:
        return "other", "unparseable_completion"
    if not isinstance(comp, dict):
        return "other", "completion_not_object"
    if "error" in comp:
        if isinstance(comp["error"], str):
            return "negative_string_error", comp["error"]
        return "other", "non_string_error_envelope"
    if "edits" in comp:
        edits = comp["edits"]
        if not isinstance(edits, list) or not edits:
            return "other", "edits_not_nonempty_list"

        def has_keys(e):
            if not isinstance(e, dict):
                return False
            tgt = e.get("target")
            return "keys" in e or (isinstance(tgt, dict) and "keys" in tgt)

        if any(has_keys(e) for e in edits):
            return "keys_form", None
        flags = [isinstance(e, dict) and isinstance(e.get("target"), dict)
                 and "key" in e["target"] for e in edits]
        key_form = ("with_key" if all(flags) else
                    "keyless" if not any(flags) else "mixed")
        return "plain_legacy", key_form
    return "other", "neither_edits_nor_error"


def main():
    # ---- source inventory, version order
    train_files = [os.path.join(CORPUS, "train.jsonl")]
    additions = sorted(glob.glob(os.path.join(CORPUS, "train_v*_additions.jsonl")),
                       key=ver_of)
    train_files += additions
    versions = [ver_of(f) for f in additions]
    missing_versions = [v for v in range(2, 142)
                        if v not in set(versions)]

    dev_files = [os.path.join(CORPUS, "dev.jsonl")] + sorted(
        glob.glob(os.path.join(CORPUS, "dev_v*_additions.jsonl")), key=ver_of)
    holdout_files = [os.path.join(CORPUS, "held_out_v3.jsonl")] + sorted(
        glob.glob(os.path.join(CORPUS, "holdout_v*.jsonl")), key=ver_of)
    base_held_out = os.path.join(YANG, "held_out.jsonl")

    # ---- concatenate byte-preserving + per-file inventory
    inventory = []
    n = 0
    with open(OUT, "wb") as out:
        for path in train_files:
            data = open(path, "rb").read()
            assert data.endswith(b"\n"), f"{path} lacks trailing newline"
            cnt = data.count(b"\n")
            inventory.append({
                "file": os.path.relpath(path, YANG),
                "version": ver_of(path),
                "records": cnt,
                "bytes": len(data),
                "sha256": hashlib.sha256(data).hexdigest(),
            })
            out.write(data)
            n += cnt
    if n != EXPECTED_TRAIN:
        print(f"ABORT: combined total {n} != expected {EXPECTED_TRAIN}")
        sys.exit(1)
    combined_sha = sha256_file(OUT)
    combined_bytes = os.path.getsize(OUT)
    print(f"combined: {n} records, sha256 {combined_sha}")

    # ---- parse pass: families, typed_edit split, dup + overlap hashes
    fam_records = Counter()
    sub_records = Counter()          # typed_edit subforms
    sub_detail = Counter()           # detail within subform
    pair_counts = Counter()
    train_prompt_hashes = set()
    records = load_records(OUT)
    assert len(records) == EXPECTED_TRAIN
    for rec in records:
        fam_records[rec["family"]] += 1
        pair_counts[pair_hash(rec)] += 1
        train_prompt_hashes.add(prompt_hash(rec))
        if rec["family"] == "typed_edit":
            sub, detail = classify_typed_edit(rec)
            sub_records[sub] += 1
            if detail:
                sub_detail[f"{sub}:{detail}"] += 1
    dup_pairs = {h: c for h, c in pair_counts.items() if c > 1}
    dup_records = sum(c - 1 for c in dup_pairs.values())
    pair_family = {}
    for rec in records:
        pair_family.setdefault(pair_hash(rec), rec["family"])
    dup_by_family = Counter(pair_family[h] for h in dup_pairs)
    ids_by_prompt = {}
    for rec in records:
        ids_by_prompt.setdefault(prompt_hash(rec), []).append(rec["id"])

    def overlap_count(files):
        hashes = set()
        total = 0
        for f in files:
            for rec in load_records(f):
                hashes.add(prompt_hash(rec))
                total += 1
        hits = train_prompt_hashes & hashes
        ids = sorted(rid for h in hits for rid in ids_by_prompt[h])
        return total, len(hits), ids

    dev_total, dev_overlap, dev_ids = overlap_count(dev_files)
    hold_total, hold_overlap, hold_ids = overlap_count(holdout_files)
    base_total, base_overlap, base_ids = overlap_count([base_held_out])
    assert dev_total == EXPECTED_DEV, dev_total
    assert hold_total == EXPECTED_HOLDOUT, hold_total
    print(f"dup pair groups: {len(dup_pairs)}, dup records: {dup_records}")
    print(f"dev overlap: {dev_overlap} (dev {dev_total}); "
          f"holdout overlap: {hold_overlap} (holdout {hold_total}); "
          f"base held_out.jsonl overlap: {base_overlap} (of {base_total})")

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
        if (i + 1) % 20000 == 0:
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
            "skill-tranche/build_replay_manifest.py rules generalized "
            "to all typed_edit records: keys map on any edit or edit "
            "target -> keys_form; edits with no keys map -> "
            "plain_legacy (key_form detail from 'key' in target: "
            "with_key/keyless/mixed); string 'error' envelope -> "
            "negative_string_error (detail = error code); anything "
            "else -> other (detail = reason)"),
    }

    try:
        commit = subprocess.check_output(
            ["git", "-C", YANG, "rev-parse", "HEAD"]).decode().strip()
    except Exception:
        commit = None

    manifest = {
        "snapshot": "v141-natural-mixture",
        "purpose": ("Frozen full-corpus mixture manifest at corpus "
                    "v141 — preflight evidence for a future "
                    "natural-mixture full-corpus training run. Data "
                    "prep only; no training was run."),
        "corpus_commit": commit,
        "combined_file": {
            "path": "yang-learn/tinker-snapshot-v141/train_v141_combined.jsonl",
            "records": EXPECTED_TRAIN,
            "bytes": combined_bytes,
            "sha256": combined_sha,
            "construction": ("byte-preserving concatenation of "
                             "corpus/train.jsonl + train_v*_additions "
                             "in version order; source record format "
                             "unchanged; no dedupe, no exclusions, no "
                             "rebalancing"),
            "storage": ("NOT committed to git: at 190,334,046 bytes it "
                        "exceeds GitHub's 100 MB single-file limit and "
                        "this repo uses no LFS (the v98 snapshot file, "
                        "67.6 MB, is committed; this one cannot be). "
                        "The file lives on disk at the path above and "
                        "is byte-identically reproducible from the "
                        "committed sources with build_snapshot_data.py "
                        "(verified: two runs, identical sha256). The "
                        "manifest, summary and builder are committed."),
            "missing_additions_versions": missing_versions,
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
            "The mixture below is the corpus exactly as generated — "
            "natural proportions, no rebalancing, no upsampling, no "
            "exclusions (the v98 EXCLUSION_LEDGER is not applied). "
            "Any future full-corpus run claiming to train on the "
            "natural mixture must reproduce these shares from this "
            "frozen file."),
        "checks": {
            "duplicate_prompt_completion_pairs": {
                "duplicate_groups": len(dup_pairs),
                "duplicate_records_beyond_first": dup_records,
                "duplicate_groups_by_family": dict(dup_by_family),
                "note": ("counts duplicates present in the source "
                         "files; concatenation introduced none and "
                         "no source file was modified"),
            },
            "prompt_overlap_dev": {
                "dev_records": dev_total, "overlapping_prompts": dev_overlap,
                "overlapping_train_record_ids": dev_ids,
                "note": ("both collisions are v1-era base-file records; "
                         "C-TE-035 is the record the candidate-v98 "
                         "EXCLUSION_LEDGER removed for colliding with "
                         "dev C-TE-059")},
            "prompt_overlap_holdout": {
                "holdout_records": hold_total,
                "overlapping_prompts": hold_overlap,
                "overlapping_train_record_ids": hold_ids,
                "accounting": ("corpus/held_out_v3.jsonl + "
                               "corpus/holdout_v4..v141.jsonl")},
            "prompt_overlap_base_held_out_file": {
                "records": base_total, "overlapping_prompts": base_overlap,
                "overlapping_train_record_ids": base_ids,
                "note": ("yang-learn/held_out.jsonl (8 records, v1-era) "
                         "is outside the 21,743 corpus holdout "
                         "accounting; checked separately")},
        },
    }
    with open(MANIFEST, "w") as f:
        json.dump(manifest, f, indent=1, sort_keys=False)
    print(f"manifest written: {MANIFEST}")

    # ---- human summary
    lines = []
    lines.append("# v141 frozen corpus — natural mixture manifest")
    lines.append("")
    lines.append(f"Combined train file: `train_v141_combined.jsonl` — "
                 f"{EXPECTED_TRAIN:,} records, {combined_bytes:,} bytes, "
                 f"sha256 `{combined_sha}`.")
    lines.append("")
    lines.append("Construction: byte-preserving concatenation of "
                 "`corpus/train.jsonl` + every `train_v*_additions.jsonl` "
                 "in version order (v2–v141; v92 has no additions file). "
                 "No dedupe, no exclusions (the v98 EXCLUSION_LEDGER is "
                 "not applied), no rebalancing. Built by "
                 "`build_snapshot_data.py`; full per-file inventory and "
                 "hashes in `MIXTURE_MANIFEST.json`.")
    lines.append("")
    lines.append("Storage: the combined file itself is not in git — at "
                 "190 MB it exceeds GitHub's 100 MB single-file limit "
                 "and this repo uses no LFS (the 67.6 MB v98 snapshot "
                 "file is committed; this one cannot be). It lives on "
                 "disk at `yang-learn/tinker-snapshot-v141/"
                 "train_v141_combined.jsonl` and is byte-identically "
                 "reproducible from the committed sources with the "
                 "committed builder (verified: two runs, identical "
                 "sha256).")
    lines.append("")
    lines.append("Supervised tokens counted with the tml_v0 renderer "
                 "exactly as in `skill-tranche/build_arms.py` "
                 "(TrainOnWhat.ALL_ASSISTANT_MESSAGES). Totals: "
                 f"{total_sup:,} supervised tokens of {total_tot:,} "
                 "total tokens.")
    lines.append("")
    lines.append("## The natural mixture (as it stands — nothing adjusted)")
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
                 f"introduced none; no source file modified).")
    lines.append(f"- Prompt-hash overlap vs dev split "
                 f"({dev_total:,} records): {dev_overlap} "
                 f"({', '.join(dev_ids)} — v1-era base-file collisions; "
                 f"C-TE-035 is the record the candidate-v98 "
                 f"EXCLUSION_LEDGER removed for colliding with dev "
                 f"C-TE-059).")
    lines.append(f"- Prompt-hash overlap vs corpus holdouts "
                 f"({hold_total:,} records): {hold_overlap}.")
    lines.append(f"- Prompt-hash overlap vs the v1-era "
                 f"`yang-learn/held_out.jsonl` ({base_total} records, "
                 f"outside the holdout accounting): {base_overlap}.")
    lines.append("")
    lines.append("This manifest is the preflight evidence for a future "
                 "natural-mixture full-corpus run: the failed replay "
                 "arm showed engineered mixes are dangerous "
                 "(`skill-tranche/REPLAY_ARM_RESULTS.md`), so the run "
                 "trains on this mixture as it stands or not at all.")
    lines.append("")
    with open(SUMMARY, "w") as f:
        f.write("\n".join(lines))
    print(f"summary written: {SUMMARY}")


if __name__ == "__main__":
    main()
