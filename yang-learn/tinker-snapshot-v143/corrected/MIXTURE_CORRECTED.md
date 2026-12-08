# v143 frozen corpus — CORRECTED natural mixture manifest

Corrected combined train file: `train_v143_combined_corrected.jsonl` — 141,884 records, 190,929,221 bytes, sha256 `5a569ad94dc3ed920869b8f0e8b13f56d4358a96ea4a711e8f4756d58aff591b` (matches the independently verified expectation).

Construction: the frozen v143 combined file (`../train_v143_combined.jsonl`, 141,891 records) with the candidate-v98 EXCLUSION_LEDGER applied — a byte-preserving line filter dropping exactly the 7 ledger records (prompt-sha256 match, the ledger's own method; the dropped ID set is asserted equal to the ledger ID set). No dedupe, no rebalancing. Built by `build_corrected_snapshot.py`; full detail in `MIXTURE_MANIFEST_CORRECTED.json`.

Layout: this `corrected/` subdir of `tinker-snapshot-v143/` — the corrected file is a derivative of the frozen v143 snapshot, not a new snapshot, so the parent's builder/manifest/summary stay untouched and the derivative's artifacts live together here.

Storage: the corrected combined file itself is not in git — at ~190 MB it exceeds GitHub's 100 MB single-file limit and this repo uses no LFS, exactly as the parent snapshot. It lives on disk at `yang-learn/tinker-snapshot-v143/corrected/train_v143_combined_corrected.jsonl` and is byte-identically reproducible from the committed sources (parent builder, then this builder).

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

Supervised tokens counted with the tml_v0 renderer exactly as in the parent manifest (TrainOnWhat.ALL_ASSISTANT_MESSAGES). Totals: 6,809,538 supervised tokens of 27,838,970 total tokens (uncorrected: 6,810,143 of 27,841,785).

## The corrected natural mixture (deltas vs uncorrected)

| family | records | Δ records | record share | supervised tokens | Δ sup tokens | token share |
|---|---:|---:|---:|---:|---:|---:|
| path_meaning | 72,478 | +0 | 51.08% | 2,054,844 | +0 | 30.18% |
| typed_edit | 10,036 | -1 | 7.07% | 1,795,792 | -133 | 26.37% |
| state_reconstruction | 9,735 | -1 | 6.86% | 1,445,113 | -241 | 21.22% |
| revised_schema | 20,546 | +0 | 14.48% | 736,626 | +0 | 10.82% |
| instance_validity | 28,562 | -5 | 20.13% | 662,091 | -231 | 9.72% |
| paired_view | 527 | +0 | 0.37% | 115,072 | +0 | 1.69% |

## typed_edit split (corrected)

| subform | records | Δ records | share of typed_edit | supervised tokens | token share of typed_edit |
|---|---:|---:|---:|---:|---:|
| keys_form | 9,380 | +0 | 93.46% | 1,717,731 | 95.65% |
| plain_legacy | 552 | -1 | 5.50% | 70,938 | 3.95% |
| negative_string_error | 104 | +0 | 1.04% | 7,123 | 0.40% |

Detail counts (key form within plain_legacy; error codes within negative_string_error; reasons within other):

- `negative_string_error:invalid_key`: 37
- `negative_string_error:target_not_found`: 67
- `plain_legacy:keyless`: 67
- `plain_legacy:with_key`: 485 (Δ -1 vs uncorrected)

## Sanity checks (corrected file)

- Duplicate prompt+completion pairs inside the corrected train set: 26 groups, 26 records beyond the first occurrence (uncorrected: 28 groups, 28 records).
- Prompt-hash overlap vs dev split (7,500 records): 0 (uncorrected: 2 — C-SR-043, C-TE-035, both ledger exclusions).
- Prompt-hash overlap vs corpus holdouts (21,909 records): 0.
- Prompt-hash overlap vs the v1-era `yang-learn/held_out.jsonl` (8 records): 0.
- Prompt-hash overlap vs `corpus/benchmark.jsonl` (209 records): 0 (the 5 benchmark-colliding records were ledger exclusions).
- Prompt-hash overlap vs bench214 prompt sets (214 records: benchmark + held-out slice): 0.

## Conclusion

Removing 7 of 141,891 records (0.005%) moves no family share by more than 0.005 percentage points and leaves the typed_edit keys-form dominance intact (95.6% of typed_edit supervised tokens). The natural-mixture conclusion of the parent manifest is unchanged: the future full-corpus run trains on this corrected mixture as it stands or not at all — and with the exclusions applied, the corrected snapshot has zero prompt overlap with dev, holdouts, and benchmarks.
