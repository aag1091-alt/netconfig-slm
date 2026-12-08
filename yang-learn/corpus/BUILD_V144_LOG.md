# Corpus v144 build log — DEPTH tranche 141 (IV + SR/TE, /native/interface/FourHundredGigE, interface-native subtrees)

Plan: `yang-learn/CORPUS_V144_PLAN.md` (commit bcb7d045, committed
BEFORE any v144 generation). Built 2026-12-07 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; Codex acts as coordinator/reviewer on the Muse
Board; generation never waits on the board. v143 completed every
protocol subtree deferred in v134 under TwoHundredGigE; this
tranche opens the next interface list type, FourHundredGigE,
scoped exactly as v134 scoped TwoHundredGigE
(interface-native subtrees only, RS deferred to v145). The
full-corpus training run on the corrected v143 snapshot was
launched at Avinash's word on 2026-12-07 and proceeds
separately; this tranche launches NO training, spends $0, and
publishes nothing to Hugging Face — its records land in later
snapshots.

Generator: `gen_corpus_v144.py` (adapted from gen_corpus_v134.py;
disclosed adaptations per plan §3: TwoHundredGigE →
FourHundredGigE in all paths, part naming 200g → 400g,
version ids v134 → v144, holdout IP 10.134.0.1 → 10.144.0.1,
tranche 131 → 141, class-count assertions UNCHANGED at 111/75 —
the fresh v144 probe's GO/NO-GO/PRE_EXCLUDED sets are identical
to v134's after list-type normalization, verified by direct set
comparison of probe_v144_result.json against
probe_v134_result.json (364 candidates, 303 GO / 61 NO-GO /
1 PRE_EXCLUDED), the NO_GO set renamed only, finalize base-file
set extended with the v134–v143 additions, NO-GO comment and
blocker text updated with the v144 probe numbers). The adapted
generator was diffed against gen_corpus_v134.py (normalizing the
renamed tokens) before any generation: the only differences are
the intended version/list-type changes above. All files passed
py_compile before any generation; the generator's class
derivation asserts exactly 111 classes / 75 SR/TE-eligible,
matching the probe and plan §1.

Baseline (counted on disk 2026-12-07, manifest accounting):
train 141,891 / dev 7,500 / holdouts 21,909; coverage 75,134 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — holdout-v144 (generated FIRST)

Generator: `gen_corpus_v144.py holdout`. Reservations: interface
name 1/0/24 + holdout IP 10.144.0.1 only.

- generated **372**: IV 222 + SR 75 + TE 75
- yangson drops **0**; prompt-overlap drops **0**
- final **372**: IV 222 / SR 75 / TE 75, split held_out_v144 —
  exactly the v134 holdout shape (the probe sets are identical
  after list-type normalization)
- independent verification `verify_v144_holdout.py`: **372
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v144.py`, `verify_v144_holdout.py`,
`verify_v144_iv.py`, `verify_v144_srte.py` and
`verify_v144_common.py` were written after the plan commit
bcb7d045 and are committed with this batch (same as v134
practice); no v144 generation preceded the plan commit.

## Batch 2 — IV (`iv_400g`)

Generator: `gen_corpus_v144.py iv_400g`. All 111 classes.

- generated **889**; yangson drops **0**; prompt dedupes **0**
- final **889**: valid 499 / invalid 390; splits train 857 /
  dev 32 (record totals and verdicts identical to v134's IV
  batch; the train/dev split differs slightly — 862/27 in
  v134 — because split assignment follows the record ids,
  which carry the version)
- independent verification `verify_v144_iv.py`: **889 checked,
  0 errors** (first run clean); holdout re-verified in the
  finalize cross-checks below

## Batch 3 — SR/TE (`srte_400g`)

Generator: `gen_corpus_v144.py srte_400g`. The 75 eligible
classes only.

- generated **600**; yangson drops **0**; prompt dedupes **10**
  (cross-variant prompt collisions of the established kind —
  identical scenario prompts generated from different variant
  pairs; dropped, never relabeled — the same count as v134)
- final **590**: SR 295 / TE 295; splits train 564 / dev 26
  (identical in every count to v134's SR/TE batch)
- independent verification `verify_v144_srte.py` (incl.
  independent apply-check): **590 checked, 0 errors** (first
  run clean)

## Drops summary (whole build)

- yangson drops: **0** across all batches
- prompt-collision dedupes: **10** (all in SR/TE, above)
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred to
  v145; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize (2026-12-07)

`gen_corpus_v144.py finalize` assembled the IV part (889) and
the SR/TE part (590) into `train_v144_additions.jsonl`
(**1,421**) and `dev_v144_additions.jsonl` (**58**) and wrote
`manifest_v144_addendum.json`. By family: train = IV 857 /
SR 282 / TE 282; dev = IV 32 / SR 13 / TE 13.

Strict coverage (v3_coverage.py accounting, file set = v143 set
+ v144 train/dev additions): **75,134 raw / 39,775 normalized**
(of 154,052 / 68,248 eligible; 75,134 raw = 97.5% of the
77,026-path 50% goal) — **flat vs v143**, as expected for this
depth tranche: every FourHundredGigE interface-native leaf was
already direct-evidenced by the v5–v21 PM breadth records (the
before/after coverage files both already carry the
FourHundredGigE paths); the tranche is depth, not breadth.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v144 (gated in-generator; independently verified by
verify_v144_holdout.py / verify_v144_iv.py / verify_v144_srte.py,
all 0 errors). Git freeze check: the v144 commits (plan
bcb7d045, batches cd3d39f1 / d36d63ac / c4f709a8 and this
finalize) touch only v144 files — no v1–v143 corpus file,
generator, or the scoped library was modified. (The
tinker-v143 training logs changing in the working tree belong
to the separately launched full-corpus training run, not to
this tranche.)

Corpus totals after v144: **train 141,891 + 1,421 = 143,312**;
dev 7,500 + 58 = 7,558; holdouts 21,909 + 372 = 22,281.

MILESTONE: with v144 the FourHundredGigE interface-native
subtrees have IV/SR/TE depth (111 classes; SR/TE over the 75
eligible classes — the same class set as TwoHundredGigE after
list-type normalization, cts classes absent under both). Next
frontiers: RS profiles over these classes (v145), the deferred
protocol-under-FourHundredGigE subtrees (ospfv3 first), the
remaining interface list types, cross-family compositions
tranche 2+, or the held B1 library extension. Blockers
unchanged (B1, VRF_DEF_MUST, NO_RENDERER); reserved pools stay
holdout-only; no training launched by this tranche, $0 spend.
