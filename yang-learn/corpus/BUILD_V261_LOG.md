# Corpus v261 build log — DEPTH tranche 258 (RS, Multilink ip profiles)

Plan: `yang-learn/CORPUS_V261_PLAN.md` (commit 0da2ad855,
committed BEFORE any v261 generation). Built 2026-12-13 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v260 completed the Multilink ip subtree
IV/SR/TE depth on the v258 probe map (18 classes, 12
SR/TE-eligible) and deferred RS to this tranche. This tranche
supplies that RS over all 18 v260 range classes (6 train profiles
P951–P956, 2 holdout profiles P957/P958). This tranche launches
NO training, spends $0, and publishes nothing to Hugging Face —
its records land in later snapshots.

Generator: `gen_corpus_v261.py` (adapted from
gen_corpus_v259.py; disclosed adaptations in
CORPUS_V261_PLAN.md §3: scope Multilink interface-native →
Multilink ip subtree, version v259 → v261, supply v258 → v260,
profile ids P943–P948/P949/P950 → P951–P956 / P957/P958, part
name rs_multilink → rs_multilinkip, profile functions
_rs_profiles259/_rs_profiles_holdout → _rs_profiles261/
_rs_profiles_holdout261, the 6 v259 path/noun constants replaced
by the 18 v260 ip path/noun constants, finalize base-file set
extended through v260, coverage dir v259cov → v261cov, tranche
256 → 258, RS precedent lists extended through v259, finalize
blocker text updated for the v260 scope (18 ip GO in scope, 3
ipv6 GO deferred, 9 NO-GO)). The adapted generator was diffed
against gen_corpus_v259.py (normalizing the renamed tokens)
before any generation: the only differences are the intended
version/scope/profile changes above (the three adapted
verifiers diffed identically clean in kind). A value-list audit
was run BEFORE any generation: all 18 distinct leaves covered,
every tested value inside its leaf's base schema range, no
within-profile leaf reuse, 15 questions per rule — 0 problems.
The class derivation was re-run pre-generation on 2026-12-13
(derive_v261.py + derive_out.txt in hidden_files/v261probe/):
exactly 18 classes (18 range / 0 enumeration), ranges identical
to plan §1, all leaves present in the v260 records,
ALL_LEAVES_OK True. All files passed py_compile before any
generation.

Baseline (counted on disk 2026-12-13, manifest accounting):
train 193,503 / dev 12,021 / holdouts 37,483; coverage 75,189
raw / 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v261 (generated FIRST)

Generator: `gen_corpus_v261.py holdout`. Reservations:
profiles P957/P958 only.

- generated **120**: RS 120 (P957 60 / P958 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v261
- independent verification `verify_v261_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v261.py`, `verify_v261_common.py`,
`verify_v261_holdout.py` and `verify_v261_rs.py` were written
after the plan commit 0da2ad855 and are committed with this
batch (same as v20–v260 practice); no v261 generation preceded
the plan commit.

## Batch 2 — RS (`rs_multilinkip`)

Generator: `gen_corpus_v261.py rs_multilinkip`. Profiles P951–P956.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts
  allowed 233 / not_allowed 127
- independent verification `verify_v261_rs.py`: **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  RS part landed: **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: **0** across all batches (RS carries
  `validation: {tool: none}` — profile rules, no yangson
  arbitration, per the RS method)
- prompt dedupes: **0** (holdout 0, RS 0)
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche —
  IV/SR/TE were supplied by v260; PM breadth exhausted at v21;
  PV NO_RENDERER

## Finalize

- additions: train +335 / dev +25; holdout-v261 120
- corpus total after v261: **train 193,838** / dev 12,046 /
  holdouts 37,603
- coverage (strict, v3_coverage.py): before v261 75,189 raw /
  39,775 normalized → after v261 additions **75,189 raw /
  39,775 normalized** (flat — every RS rule-target leaf was
  already evidenced by v260; 97.6% of the 77,026 goal). This
  tranche's gain is RS depth over 18 classes, reported as such.
- manifest: `corpus/manifest_v261_addendum.json`
- git freeze check: no v1–v260 corpus file modified by this
  build (all v261 work in new files)
- MILESTONE: with v261 the Multilink ip subtree has full
  IV/SR/TE/RS depth over the v258 probe map — RS over all 18
  in-scope range leaves. Next frontier: the deferred Multilink
  ipv6 subtree (3 GO classes) in its own IV/SR/TE + RS
  tranches, completing Multilink on the v258 probe map; then
  Vif, overlay and smaller types. Blockers unchanged (B1,
  VRF_DEF_MUST, NO_RENDERER, PCS_PARENT_MUST); reserved pools
  stay holdout-only; training held, $0 spend.
