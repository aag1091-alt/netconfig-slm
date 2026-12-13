# Corpus v258 build log — DEPTH tranche 255 (IV + SR/TE, Multilink interface-native)

Plan: `yang-learn/CORPUS_V258_PLAN.md` (commit 131567dae,
committed BEFORE any v258 generation). Built 2026-12-13 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v257 completed the LISP tree on the v252
probe map and named the next frontier: Multilink, Vif, overlay
and smaller remaining non-reserved interface types. This tranche
opens Multilink — the largest of those (819 wide facts) — with
its interface-native subtrees only (6 GO classes), the v178
Dialer / v248 vmi pattern: the 18 ip-subtree and 3 ipv6-subtree
GO classes are deferred to their own later tranches and RS
profiles are deferred to v259. This tranche launches NO
training, spends $0, and publishes nothing to Hugging Face —
its records land in later snapshots.

Generator: `gen_corpus_v258.py` (adapted from
gen_corpus_v248.py; disclosed adaptations in
CORPUS_V258_PLAN.md §3: scope vmi/interface-native →
Multilink/interface-native, version v248 → v258, NO_GO replaced
with the 9 v258-probe Multilink NO-GO classes, DEFERRED_SUBTREES
unchanged ("ospfv3", "isis", "ip", "ipv6"), assertions 6/0
unchanged, part names iv_vmi/srte_vmi →
iv_multilink/srte_multilink, holdout IP 10.248.0.1 → 10.99.58.1
(the v256 pattern — the version-based 10.<v>.0.1 pool cannot
extend past 255), finalize base-file set extended through v257,
coverage dir v248cov → v258cov, tranche 245 → 255, RS deferral
v249 → v259, denominator_normalized 68248 → 68250, finalize
blocker text updated for the v258 probe (36 candidates, 27 GO /
9 NO-GO)). The adapted generator was diffed against
gen_corpus_v248.py (normalizing the renamed tokens) before any
generation: the only differences are the intended
version/scope/profile changes above (the adapted verifiers
diffed identically clean in kind). One adaptation bug was
caught by that diff BEFORE any generation: the token sweep had
turned the holdout IP into the invalid 10.258.0.1 — corrected
to 10.99.58.1 in the generator and the holdout verifier, no
records written before the fix. The class derivation was
re-run pre-generation on 2026-12-13 (derive_v258.py +
derive_out.txt in hidden_files/v258probe/): exactly 6 classes
(6 range / 0 enumeration), 0 SR/TE-eligible, 0 PRE_EXCLUDED —
identical to plan §1. All files passed py_compile before any
generation.

Baseline (counted on disk 2026-12-13, manifest accounting):
train 192,938 / dev 11,916 / holdouts 37,291; coverage 75,189
raw / 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v258 (generated FIRST)

Generator: `gen_corpus_v258.py holdout`. Reservations:
Multilink name 24 only, holdout IP 10.99.58.1.

- generated **12**: IV 12 (6 classes × 1 bad + 1 valid;
  SR/TE holdout scenarios 0 — no eligible class)
- yangson drops **0**; prompt-overlap drops **0**
- final **12**: split held_out_v258
- independent verification `verify_v258_holdout.py`: **12
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v258.py`, `verify_v258_common.py`,
`verify_v258_holdout.py`, `verify_v258_iv.py` and
`verify_v258_srte.py` were written after the plan commit
131567dae and are committed with this batch (same as v20–v257
practice); no v258 generation preceded the plan commit.

## Batch 2 — IV (`iv_multilink`)

Generator: `gen_corpus_v258.py iv_multilink`. All 6 in-scope classes.

- generated **54**; yangson drops **0**; prompt dedupes **0**
- final **54**: splits train 27 / dev 27; verdicts
  invalid 24 / valid 30
- independent verification `verify_v258_iv.py`: **54 checked,
  0 errors** (first run clean)

## Batch 3 — SR/TE (`srte_multilink`)

Generator: `gen_corpus_v258.py srte_multilink`. The 0 eligible
classes only — all 6 in-scope classes sit under a choice (the
backup/interface and uplink-extension/interface choices), so
no class is SR/TE-eligible and the batch is empty by
construction (the v178/v248 precedent).

- generated **0**; final **0** (empty part file, produced so
  finalize's part set is complete)
- independent verification `verify_v258_srte.py`: no records
  found, 0 errors
- holdout re-verified after the train parts landed:
  **12 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: **0** across all batches
- prompt dedupes: **0** (holdout 0, IV 0, SR/TE 0)
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred
  to v259; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +27 / dev +27; holdout-v258 12
- corpus total after v258: **train 192,965** / dev 11,943 /
  holdouts 37,303
- coverage (strict, v3_coverage.py): before v258 75,189 raw /
  39,775 normalized → after v258 additions **75,189 raw /
  39,775 normalized** (flat — every IV-evidenced leaf was
  already evidenced by PM breadth; 97.6% of the 77,026 goal).
  This tranche's gain is IV depth over 6 classes, reported
  as such.
- manifest: `corpus/manifest_v258_addendum.json`
- git freeze check: no v1–v257 corpus file modified by this
  build (all v258 work in new files)
- MILESTONE: with v258 the Multilink interface-native ground
  has IV depth (SR/TE empty by construction — no eligible
  class). Next frontier: RS profiles over the 6 Multilink
  native classes (v259), then the deferred Multilink ip
  subtree (18 GO classes, 12 SR/TE-eligible) and ipv6 subtree
  (3 GO classes) in their own IV/SR/TE + RS tranches; then
  Vif, overlay and smaller types. Blockers unchanged (B1,
  VRF_DEF_MUST, NO_RENDERER, PCS_PARENT_MUST); reserved pools
  stay holdout-only; training held, $0 spend.
