# v270 frozen corpus -- CORRECTED natural mixture manifest

Corrected combined train file: `train_v270_combined_corrected.jsonl` -- 195,635 records, 278,920,325 bytes, sha256 `f336bf2b19e1df17a71bab6ca617a5526924b55a5758f32bf6d0702fa0895a1f` (verified by an independent second filter pass).

Construction: the frozen v270 combined file (`../train_v270_combined.jsonl`, 195,642 records) with the candidate-v98 EXCLUSION_LEDGER applied -- a byte-preserving line filter dropping exactly the 7 ledger records (prompt-sha256 match, the ledger's own method; the dropped ID set is asserted equal to the ledger ID set, so no v248..v270 record was dropped). No dedupe (within-train duplicate pairs kept with multiplicities, Codex #414), no rebalancing. Built by `build_corrected_snapshot.py`; full detail in `MIXTURE_MANIFEST_CORRECTED.json`.

Storage: the corrected combined file itself is not in git -- it exceeds GitHub's 100 MB single-file limit and this repo uses no LFS, exactly as the v143 line. It lives on disk at `yang-learn/tinker-snapshot-v270/corrected/train_v270_combined_corrected.jsonl` and is byte-identically reproducible from the committed sources (parent builder, then this builder).

## The 7 exclusions (candidate-v98 EXCLUSION_LEDGER)

| train record | source | collided with |
|---|---|---|
| C-IV-253 | corpus/train.jsonl | benchmark B-IV-043 |
| C-IV-256 | corpus/train.jsonl | benchmark B-IV-043 |
| YL-IV-04 | corpus/train.jsonl | benchmark B-IV-044 |
| C-IV-271 | corpus/train.jsonl | benchmark B-IV-046 |
| C-IV-274 | corpus/train.jsonl | benchmark B-IV-046 |
| C-SR-043 | corpus/train.jsonl | dev C-SR-073 |
| C-TE-035 | corpus/train.jsonl | dev C-TE-059 |

Supervised tokens counted with the tml_v0 renderer exactly as in the parent manifest (TrainOnWhat.ALL_ASSISTANT_MESSAGES). Totals: 9,970,528 supervised tokens of 41,601,666 total tokens (uncorrected: 9,971,133 of 41,604,481).

## The corrected natural mixture (deltas vs uncorrected)

| family | records | Δ records | record share | supervised tokens | Δ sup tokens | token share |
|---|---:|---:|---:|---:|---:|---:|
| typed_edit | 16,097 | -1 | 8.23% | 2,886,311 | -133 | 28.95% |
| state_reconstruction | 15,796 | -1 | 8.07% | 2,269,701 | -241 | 22.76% |
| path_meaning | 72,478 | +0 | 37.05% | 2,054,844 | +0 | 20.61% |
| revised_schema | 41,316 | +0 | 21.12% | 1,484,937 | +0 | 14.89% |
| instance_validity | 49,421 | -5 | 25.26% | 1,159,663 | -231 | 11.63% |
| paired_view | 527 | +0 | 0.27% | 115,072 | +0 | 1.15% |

## typed_edit split (corrected)

| subform | records | Δ records | share of typed_edit | supervised tokens | token share of typed_edit |
|---|---:|---:|---:|---:|
| keys_form | 15,441 | +0 | 95.92% | 2,808,250 | 97.30% |
| plain_legacy | 552 | -1 | 3.43% | 70,938 | 2.46% |
| negative_string_error | 104 | +0 | 0.65% | 7,123 | 0.25% |

Detail counts (key form within plain_legacy; error codes within negative_string_error; reasons within other):

- `negative_string_error:invalid_key`: 37
- `negative_string_error:target_not_found`: 67
- `plain_legacy:keyless`: 67
- `plain_legacy:with_key`: 485 (Δ -1 vs uncorrected)

## Sanity checks (corrected file)

- Duplicate prompt+completion pairs inside the corrected train set: 26 groups, 26 records beyond the first occurrence (kept with multiplicities, Codex #414).
- Prompt-hash overlap vs dev split (12,380 records): 0 (uncorrected: 2 -- C-SR-043, C-TE-035, both ledger exclusions).
- Prompt-hash overlap vs corpus holdouts (38,251 records): 0.
- Prompt-hash overlap vs the v1-era `yang-learn/held_out.jsonl` (8 records): 0.
- Prompt-hash overlap vs bench v1 `corpus/benchmark.jsonl` (209 records): 0 (the 5 benchmark-colliding records were ledger exclusions).
- Prompt-hash overlap vs bench214 unsealed (206 records; sealed 8 not read): 0.
- Prompt-hash overlap vs NetConfEval step-1 (translation 1,665, conflict 1,680): 0 / 0.

## Conclusion

Removing 7 of 195,642 records (0.004%) leaves the natural mixture unchanged in every practical respect, and with the exclusions applied the corrected snapshot has zero prompt overlap with dev, holdouts, bench v1, bench214 and NetConfEval. This corrected file is the v270 training snapshot.
