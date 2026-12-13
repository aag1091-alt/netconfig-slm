# Corpus v257 build log — DEPTH tranche 254 (RS, LISP ipv6 profiles)

Plan: `yang-learn/CORPUS_V257_PLAN.md` (commit fb2c9d1,
committed BEFORE any v257 generation). Built 2026-12-13 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v256 completed the LISP ipv6 IV/SR/TE depth
and deferred RS to this tranche. This tranche supplies RS over
all 3 classes of the v256 supply (2 range leaves + the
preference enumeration leaf), following the v215/v241/v245
extended small-supply pattern. This tranche launches NO
training, spends $0, and publishes nothing to Hugging Face —
its records land in later snapshots.

Generator: `gen_corpus_v257.py` (adapted from
gen_corpus_v245.py; disclosed adaptations in
CORPUS_V257_PLAN.md §3: scope ucse → LISP, version v245 → v257,
supply v244 → v256, profile ids P887–P892/P893/P894 →
P935–P940 train / P941/P942 holdout, part name rs_ucseipv6 →
rs_lispipv6, profile titles prefixed "LISP " (rule texts,
nouns, predicates and question values unchanged), finalize
base-file set extended through v256, coverage dir v245cov →
v257cov, tranche 242 → 254, denominator_normalized 68248 →
68250, finalize blocker text updated for the v252 LISP probe
(22 NO-GO classes) plus the PCS_PARENT_MUST blocker). The
adapted generator was diffed against gen_corpus_v245.py
(normalizing the renamed tokens) before any generation: the
only differences are the intended version/scope/profile changes
above (the three adapted verifiers diffed identically clean in
kind). The class derivation was re-run pre-generation on
2026-12-13 (derive_v257.py + derive_out.txt in
hidden_files/v257probe/): exactly 3 classes (2 range /
1 enumeration), all 3 present in the v256 records,
ALL_LEAVES_OK True — matching the v252 probe. All files passed
py_compile before any generation.

Baseline (counted on disk 2026-12-13, manifest accounting):
train 192,603 / dev 11,891 / holdouts 37,171; coverage 75,189
raw / 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v257 (generated FIRST)

Generator: `gen_corpus_v257.py holdout`. Reservations: profiles
P941/P942 only.

- generated **120**: RS 120 (P941 60 / P942 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v257
- independent verification `verify_v257_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v257.py`, `verify_v257_common.py`,
`verify_v257_holdout.py` and `verify_v257_rs.py` were written
after the plan commit fb2c9d1 and are committed with this batch
(same as v20–v256 practice); no v257 generation preceded the
plan commit.

## Batch 2 — RS (`rs_lispipv6`)

Generator: `gen_corpus_v257.py rs_lispipv6`. Profiles
P935–P940 over all 3 classes (2 range leaves + the preference
enumeration leaf; per profile: one single-leaf rule per leaf
plus one pair rule over the two range leaves).

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts
  allowed 232 / not_allowed 128
- independent verification `verify_v257_rs.py`: **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: **0** (RS records carry no yangson arbitration;
  base ranges are pyang facts from the v256 classes() table)
- prompt dedupes: **0** (holdout 0, RS 0)
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche — RS
  only; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +335 / dev +25; holdout-v257 120
- corpus total after v257: **train 192,938** / dev 11,916 /
  holdouts 37,291
- coverage (strict, v3_coverage.py): before v257 75,189 raw /
  39,775 normalized → after v257 additions **75,189 raw /
  39,775 normalized** (flat — every RS rule-target leaf was
  already evidenced by v256; 97.6% of the 77,026 goal). This
  tranche's gain is RS depth over 3 classes, reported as such.
- manifest: `corpus/manifest_v257_addendum.json`
- git freeze check: no v1–v256 corpus file modified by this
  build (all v257 work in new files)
- MILESTONE: with v257 the LISP ipv6 ground has full
  IV/SR/TE/RS depth and the whole LISP tree is complete on the
  v252 probe map (interface-native v252/v253, isis v254/v255,
  ipv6 v256/v257). Next frontier: Multilink, Vif, overlay and
  smaller remaining non-reserved interface types. Blockers
  unchanged (B1, VRF_DEF_MUST, NO_RENDERER, PCS_PARENT_MUST);
  reserved pools stay holdout-only; training held, $0 spend.
