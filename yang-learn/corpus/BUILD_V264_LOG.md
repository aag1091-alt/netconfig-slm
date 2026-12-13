# Corpus v264 build log — DEPTH tranche 261 (IV + SR/TE, Vif interface-native)

Plan: `yang-learn/CORPUS_V264_PLAN.md` (commit 3b9b3bbc0,
committed BEFORE any v264 generation). Built 2026-12-13 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v263 completed the Multilink tree on the
v258 probe map and named the next frontier: Vif, overlay and
smaller remaining non-reserved interface types. This tranche
opens Vif — the largest of those (804 wide facts) — with its
interface-native subtrees only (6 GO classes), the v178 Dialer /
v248 vmi / v258 Multilink pattern: the 18 ip-subtree and 3
ipv6-subtree GO classes are deferred to their own later
tranches and RS profiles are deferred to v265. This tranche
launches NO training, spends $0, and publishes nothing to
Hugging Face — its records land in later snapshots.

Generator: `gen_corpus_v264.py` (adapted from
gen_corpus_v258.py; disclosed adaptations in
CORPUS_V264_PLAN.md §3: scope Multilink/interface-native →
Vif/interface-native, version v258 → v264, NO_GO replaced with
the 5 v264-probe Vif NO-GO classes, DEFERRED_SUBTREES unchanged
("ospfv3", "isis", "ip", "ipv6"), assertions 6/0 unchanged, part
names iv_multilink/srte_multilink → iv_vif/srte_vif, holdout IP
10.99.58.1 → 10.99.64.1 (the v256/v258 10.99.x pattern — the
version-based 10.<v>.0.1 pool cannot extend past 255), finalize
base-file set extended through v263, coverage dir v258cov →
v264cov, tranche 255 → 261, RS deferral v259 → v265, finalize
blocker text updated for the v264 probe (32 candidates, 27 GO /
5 NO-GO)). The adapted generator was diffed against
gen_corpus_v258.py (normalizing the renamed tokens) before any
generation: the only differences are the intended
version/scope/count changes above (the adapted verifiers
diffed identically clean in kind). No adaptation defect was
found in this tranche's diff. The class derivation was re-run
pre-generation on 2026-12-13 (derive_v264.py + derive_out.txt
in hidden_files/v264probe/): exactly 6 classes (6 range / 0
enumeration), 0 SR/TE-eligible, 0 PRE_EXCLUDED — identical to
plan §1, with every class matching the v264 probe's
interface-native GO set. All files passed py_compile before any
generation.

Baseline (counted on disk 2026-12-13, manifest accounting):
train 194,173 / dev 12,118 / holdouts 37,735; coverage 75,189
raw / 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v264 (generated FIRST)

Generator: `gen_corpus_v264.py holdout`. Reservations: Vif
name 24 only, holdout IP 10.99.64.1.

- generated **12**: IV 12 (6 classes × 1 bad + 1 valid;
  SR/TE holdout scenarios 0 — no eligible class)
- yangson drops **0**; prompt-overlap drops **0**
- final **12**: split held_out_v264
- independent verification `verify_v264_holdout.py`: **12
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v264.py`, `verify_v264_common.py`,
`verify_v264_holdout.py`, `verify_v264_iv.py` and
`verify_v264_srte.py` were written after the plan commit
3b9b3bbc0 and are committed with this batch (same as v20–v263
practice); no v264 generation preceded the plan commit.

## Batch 2 — IV (`iv_vif`)

Generator: `gen_corpus_v264.py iv_vif`. All 6 in-scope classes.

- generated **54**; yangson drops **0**; prompt dedupes **0**
- final **54**: splits train 27 / dev 27; verdicts
  invalid 24 / valid 30
- independent verification `verify_v264_iv.py`: **54 checked,
  0 errors** (first run clean)

## Batch 3 — SR/TE (`srte_vif`)

Generator: `gen_corpus_v264.py srte_vif`. The 0 eligible
classes only — all 6 in-scope classes sit under a choice (the
backup/interface and uplink-extension/interface choices), so
no class is SR/TE-eligible and the batch is empty by
construction (the v178/v248/v258 precedent).

- generated **0**; final **0** (empty part file, produced so
  finalize's part set is complete)
- independent verification `verify_v264_srte.py`: no records
  found, 0 errors
- holdout re-verified after the train parts landed:
  **12 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: **0** across all batches
- prompt dedupes: **0** (holdout 0, IV 0, SR/TE 0)
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred
  to v265; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +27 / dev +27; holdout-v264 12
- corpus total after v264: **train 194,200** / dev 12,145 /
  holdouts 37,747
- coverage (strict, v3_coverage.py): before v264 75,189 raw /
  39,775 normalized → after v264 additions **75,189 raw /
  39,775 normalized** (flat — every IV-evidenced leaf was
  already evidenced by PM breadth; 97.6% of the 77,026 goal).
  This tranche's gain is IV depth over 6 classes, reported
  as such.
- manifest: `corpus/manifest_v264_addendum.json`
- git freeze check: no v1–v263 corpus file modified by this
  build (all v264 work in new files)
- MILESTONE: with v264 the Vif interface-native ground has
  IV depth (SR/TE empty by construction — no eligible class).
  Next frontier: RS profiles over the 6 Vif native classes
  (v265), then the deferred Vif ip subtree (18 GO classes,
  12 SR/TE-eligible) and ipv6 subtree (3 GO classes) in their
  own IV/SR/TE + RS tranches; then overlay and smaller types.
  Blockers unchanged (B1, VRF_DEF_MUST, NO_RENDERER,
  PCS_PARENT_MUST); reserved pools stay holdout-only;
  training held, $0 spend.
