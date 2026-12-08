# v141 frozen corpus — natural mixture manifest

Combined train file: `train_v141_combined.jsonl` — 141,422 records, 190,334,046 bytes, sha256 `86e1ce6915c7e2459a229c5d37899557c1705f38f171de3c0ba8417eba4dc92b`.

Construction: byte-preserving concatenation of `corpus/train.jsonl` + every `train_v*_additions.jsonl` in version order (v2–v141; v92 has no additions file). No dedupe, no exclusions (the v98 EXCLUSION_LEDGER is not applied), no rebalancing. Built by `build_snapshot_data.py`; full per-file inventory and hashes in `MIXTURE_MANIFEST.json`.

Storage: the combined file itself is not in git — at 190 MB it exceeds GitHub's 100 MB single-file limit and this repo uses no LFS (the 67.6 MB v98 snapshot file is committed; this one cannot be). It lives on disk at `yang-learn/tinker-snapshot-v141/train_v141_combined.jsonl` and is byte-identically reproducible from the committed sources with the committed builder (verified: two runs, identical sha256).

Supervised tokens counted with the tml_v0 renderer exactly as in `skill-tranche/build_arms.py` (TrainOnWhat.ALL_ASSISTANT_MESSAGES). Totals: 6,788,077 supervised tokens of 27,744,534 total tokens.

## The natural mixture (as it stands — nothing adjusted)

| family | records | record share | supervised tokens | token share | avg sup/record |
|---|---:|---:|---:|---:|---:|
| path_meaning | 72,478 | 51.25% | 2,054,844 | 30.27% | 28.4 |
| typed_edit | 10,006 | 7.08% | 1,790,833 | 26.38% | 179.0 |
| state_reconstruction | 9,705 | 6.86% | 1,441,713 | 21.24% | 148.6 |
| revised_schema | 20,211 | 14.29% | 724,785 | 10.68% | 35.9 |
| instance_validity | 28,495 | 20.15% | 660,830 | 9.74% | 23.2 |
| paired_view | 527 | 0.37% | 115,072 | 1.70% | 218.3 |

## typed_edit split (replay-arm lesson: form matters)

| subform | records | share of typed_edit | supervised tokens | token share of typed_edit |
|---|---:|---:|---:|---:|
| keys_form | 9,349 | 93.43% | 1,712,639 | 95.63% |
| plain_legacy | 553 | 5.53% | 71,071 | 3.97% |
| negative_string_error | 104 | 1.04% | 7,123 | 0.40% |

Detail counts (key form within plain_legacy; error codes within negative_string_error; reasons within other):

- `negative_string_error:invalid_key`: 37
- `negative_string_error:target_not_found`: 67
- `plain_legacy:keyless`: 67
- `plain_legacy:with_key`: 486

## Sanity checks

- Duplicate prompt+completion pairs inside the combined train set: 28 groups, 28 records beyond the first occurrence (present in the source files; concatenation introduced none; no source file modified).
- Prompt-hash overlap vs dev split (7,423 records): 2 (C-SR-043, C-TE-035 — v1-era base-file collisions; C-TE-035 is the record the candidate-v98 EXCLUSION_LEDGER removed for colliding with dev C-TE-059).
- Prompt-hash overlap vs corpus holdouts (21,743 records): 0.
- Prompt-hash overlap vs the v1-era `yang-learn/held_out.jsonl` (8 records, outside the holdout accounting): 0.

This manifest is the preflight evidence for a future natural-mixture full-corpus run: the failed replay arm showed engineered mixes are dangerous (`skill-tranche/REPLAY_ARM_RESULTS.md`), so the run trains on this mixture as it stands or not at all.
