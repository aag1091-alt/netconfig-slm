# v270 frozen corpus -- natural mixture manifest

Combined train file: `train_v270_combined.jsonl` -- 195,642 records, 278,933,861 bytes, sha256 `0337233371a33ad92c6d92a0ab775e355bd46acd0a58ec528cbe5703f1d7dde8`.

Construction: byte-preserving concatenation of the v247 release-candidate freeze (`../release-candidate-v247/train_v247_combined.jsonl`, 189,393 records, sha256 asserted) + every `train_v248..v270_additions.jsonl` in version order (6,249 records). No dedupe, no exclusions (the EXCLUSION_LEDGER is applied in `corrected/`), no rebalancing. Built by `build_snapshot_data.py`; full per-file inventory and hashes in `MIXTURE_MANIFEST.json`.

Storage: the combined file itself is not in git -- it exceeds GitHub's 100 MB single-file limit and this repo uses no LFS (same as the v143 snapshot). It lives on disk at `yang-learn/tinker-snapshot-v270/train_v270_combined.jsonl` and is byte-identically reproducible from the committed sources with the committed builder.

Supervised tokens counted with the tml_v0 renderer exactly as in `skill-tranche/build_arms.py` (TrainOnWhat.ALL_ASSISTANT_MESSAGES). Totals: 9,971,133 supervised tokens of 41,604,481 total tokens.

## The natural mixture (as it stands -- nothing adjusted)

| family | records | record share | supervised tokens | token share | avg sup/record |
|---|---:|---:|---:|---:|---:|
| typed_edit | 16,098 | 8.23% | 2,886,444 | 28.95% | 179.3 |
| state_reconstruction | 15,797 | 8.07% | 2,269,942 | 22.77% | 143.7 |
| path_meaning | 72,478 | 37.05% | 2,054,844 | 20.61% | 28.4 |
| revised_schema | 41,316 | 21.12% | 1,484,937 | 14.89% | 35.9 |
| instance_validity | 49,426 | 25.26% | 1,159,894 | 11.63% | 23.5 |
| paired_view | 527 | 0.27% | 115,072 | 1.15% | 218.3 |

## typed_edit split (replay-arm lesson: form matters)

| subform | records | share of typed_edit | supervised tokens | token share of typed_edit |
|---|---:|---:|---:|---:|
| keys_form | 15,441 | 95.92% | 2,808,250 | 97.29% |
| plain_legacy | 553 | 3.44% | 71,071 | 2.46% |
| negative_string_error | 104 | 0.65% | 7,123 | 0.25% |

Detail counts (key form within plain_legacy; error codes within negative_string_error; reasons within other):

- `negative_string_error:invalid_key`: 37
- `negative_string_error:target_not_found`: 67
- `plain_legacy:keyless`: 67
- `plain_legacy:with_key`: 486

## Sanity checks

- Duplicate prompt+completion pairs inside the combined train set: 28 groups, 28 records beyond the first occurrence (present in the source files; concatenation introduced none; no source file modified; kept with multiplicities per Codex #414).
- Prompt-hash overlap vs dev split (12,380 records): 2 (C-SR-043, C-TE-035 -- v1-era collisions, both EXCLUSION_LEDGER records, removed in corrected/).
- Prompt-hash overlap vs corpus holdouts (38,251 records): 0.
- Prompt-hash overlap vs the v1-era `yang-learn/held_out.jsonl` (8 records, outside the holdout accounting): 0.
- Prompt-hash overlap vs bench v1 `corpus/benchmark.jsonl` (209 records): 3 (v1-era collisions; the colliding records are EXCLUSION_LEDGER entries, removed in corrected/).
- Prompt-hash overlap vs bench214 unsealed (206 records; sealed 8 not read): 0.
- Prompt-hash overlap vs NetConfEval step-1 (translation 1,665, conflict 1,680): 0 / 0.

The training run trains on the corrected derivative in `corrected/` (EXCLUSION_LEDGER applied), exactly as the v143 run trained on its corrected snapshot.
