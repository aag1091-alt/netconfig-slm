# Corpus v263 build log — DEPTH tranche 260 (RS, Multilink ipv6 profiles)

Plan: `yang-learn/CORPUS_V263_PLAN.md` (commit fb9b5bea5,
committed BEFORE any v263 generation). Built 2026-12-13 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v262 completed the Multilink ipv6 IV/SR/TE
depth and deferred RS to this tranche. This tranche supplies RS
over all 3 classes of the v262 supply (2 range leaves + the
preference enumeration leaf), following the v215/v241/v245/v257
extended small-supply pattern. This tranche launches NO
training, spends $0, and publishes nothing to Hugging Face —
its records land in later snapshots.

Generator: `gen_corpus_v263.py` (adapted from
gen_corpus_v257.py; disclosed adaptations in
CORPUS_V263_PLAN.md §3: scope LISP → Multilink, version v257 → v263,
supply v256 → v262, profile ids P935–P940/P941/P942 →
P959–P964 train / P965/P966 holdout, part name rs_lispipv6 →
rs_multilinkipv6, profile titles prefixed "Multilink " (rule
texts, nouns, predicates and question values unchanged),
finalize base-file set extended through v262, coverage dir
v257cov → v263cov, tranche 254 → 260, RS precedent lists
extended through v261, finalize blocker text updated for the
v258 Multilink probe (9 NO-GO classes) plus the PCS_PARENT_MUST
blocker; two adaptation defects were caught and fixed during
bring-up, before any generation — the docstring scope title and
one precedent-list entry that the version sweep had reordered;
no labels changed). The adapted generator was diffed against
gen_corpus_v257.py (normalizing the renamed tokens) before any
generation: the only differences are the intended
version/scope/profile changes above (the three adapted
verifiers diffed identically clean in kind). The class
derivation was re-run pre-generation on 2026-12-13
(derive_v263.py + derive_out.txt in hidden_files/v263probe/):
exactly 3 classes (2 range / 1 enumeration), all 3 present in
the v262 records, ALL_LEAVES_OK True — matching the v258 probe.
All files passed py_compile before any generation.

Baseline (counted on disk 2026-12-13, manifest accounting):
train 193,838 / dev 12,093 / holdouts 37,615; coverage 75,189
raw / 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v263 (generated FIRST)

Generator: `gen_corpus_v263.py holdout`. Reservations: profiles
P965/P966 only.

- generated **120**: RS 120 (P965 60 / P966 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v263
- independent verification `verify_v263_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v263.py`, `verify_v263_common.py`,
`verify_v263_holdout.py` and `verify_v263_rs.py` were written
after the plan commit fb9b5bea5 and are committed with this batch
(same as v20–v262 practice); no v263 generation preceded the
plan commit.

## Batch 2 — RS (`rs_multilinkipv6`)

Generator: `gen_corpus_v263.py rs_multilinkipv6`. Profiles
P959–P964 over all 3 classes (2 range leaves + the preference
enumeration leaf; per profile: one single-leaf rule per leaf
plus one pair rule over the two range leaves).

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts
  allowed 232 / not_allowed 128
- independent verification `verify_v263_rs.py`: **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: **0** (RS records carry no yangson arbitration;
  base ranges are pyang facts from the v262 classes() table)
- prompt dedupes: **0** (holdout 0, RS 0)
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche — RS
  only; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +335 / dev +25; holdout-v263 120
- corpus total after v263: **train 194,173** / dev 12,118 /
  holdouts 37,735
- coverage (strict, v3_coverage.py): before v263 75,189 raw /
  39,775 normalized → after v263 additions **75,189 raw /
  39,775 normalized** (flat — every RS rule-target leaf was
  already evidenced by v262; 97.6% of the 77,026 goal). This
  tranche's gain is RS depth over 3 classes, reported as such.
- manifest: `corpus/manifest_v263_addendum.json`
- git freeze check: no v1–v262 corpus file modified by this
  build (all v263 work in new files)
- MILESTONE: with v263 the Multilink ipv6 ground has full
  IV/SR/TE/RS depth and the whole Multilink tree is complete on
  the v258 probe map (interface-native v258/v259, ip v260/v261,
  ipv6 v262/v263). Next frontier: Vif, overlay and smaller
  remaining non-reserved interface types. Blockers unchanged
  (B1, VRF_DEF_MUST, NO_RENDERER, PCS_PARENT_MUST); reserved
  pools stay holdout-only; training held, $0 spend.
