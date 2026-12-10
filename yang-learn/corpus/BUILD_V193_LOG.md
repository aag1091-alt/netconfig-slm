# Corpus v193 build log — DEPTH tranche 190 (RS, ip-under-Port-channel profiles)

Plan: `yang-learn/CORPUS_V193_PLAN.md` (commit eeb9ded94, committed
BEFORE any v193 generation). Built 2026-12-09 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v192 completed IV/SR/TE over the 35
ip-under-Port-channel GO classes of the v186 probe and deferred
RS to this tranche (the v188→v189 / v190→v191 pattern). This
tranche launches NO training, spends $0, and publishes nothing
to Hugging Face — its records land in later snapshots.

Baseline (counted on disk 2026-12-09, manifest accounting):
train 167,338 / dev 9,426 / holdouts 29,383; coverage 75,161 raw
/ 39,775 normalized (97.6% of the 77,026 goal).

Generator: `gen_corpus_v193.py` (adapted from gen_corpus_v191.py,
the isis-under-Port-channel RS generator: scope subtree isis → ip
in all paths, version v191 → v193 throughout, profile ids
P679–P684/P685/P686 → P687–P692 train / P693/P694 holdout, part
name rs_portchannelisis → rs_portchannelip, RS precedent list
extended with v191, finalize base-file set extended with the
v192 additions, coverage dir v191cov → v193cov). The adapted
generator was diffed against gen_corpus_v191.py (normalizing the
renamed tokens) before any generation: the only differences are
the intended version/scope/profile/path changes above. The
profiles themselves are newly authored for this tranche over 24
of the 35 v192 range leaves (plan §1 supply note; the other 11
range leaves keep their v192 IV/SR/TE depth only). The class
derivation was re-run pre-generation on 2026-12-09
(derive_v193.py + derive_out.txt in hidden_files/v193probe/):
exactly 35 classes (35 range / 0 enumeration), all 24 chosen
paths present with ranges identical to the plan §1 values, every
class must/when-free by the v192 class filter. All question
values lie inside each leaf's base schema range, so every
verdict is decided by the profile predicate alone. No generator
bring-up fixes were needed; all files passed py_compile before
any generation.

## Batch 1 — holdout-v193 (`holdout`)

Generator: `gen_corpus_v193.py holdout`. Profiles P693/P694 only.

- generated **120**; prompt overlap dropped **0**
- final **120**: all revised_schema, split `held_out_v193`
- independent verification `verify_v193_holdout.py`: **120 checked,
  0 errors** (first run clean)

Note: `gen_corpus_v193.py`, `verify_v193_common.py`,
`verify_v193_holdout.py` and `verify_v193_rs.py` were written
after the plan commit eeb9ded94 and are committed with this batch
(same as v20–v192 practice); no v193 generation preceded the plan
commit.

## Batch 2 — RS (`rs_portchannelip`)

Generator: `gen_corpus_v193.py rs_portchannelip`. Profiles
P687–P692.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts allowed 233 /
  not_allowed 127
- independent verification `verify_v193_rs.py`: **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: n/a (RS tranche — profile rules, no yangson
  arbitration; RS records carry `validation: {tool: none}`)
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche —
  IV/SR/TE for these classes landed in v192; PM breadth
  exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +335 / dev +25; holdout-v193 120
- corpus total after v193: **train 167,673** / dev 9,451 /
  holdouts 29,503
- coverage (strict, v3_coverage.py): before v193 75,161 raw /
  39,775 normalized → after v193 additions **75,161 raw /
  39,775 normalized** (flat by design — every RS rule-target
  leaf was already evidenced by v192; 97.6% of the 77,026 goal)
- manifest: `corpus/manifest_v193_addendum.json`
- git freeze check: no v1–v192 corpus file modified by this
  build (all v193 work in new files)
- MILESTONE: with v193 the ip-under-Port-channel subtree has
  full IV/SR/TE/RS depth over the v186 probe map (RS over 24 of
  the 35 range leaves; the other 11 range leaves keep their
  v192 IV/SR/TE depth only). Next frontier: RS profiles are
  complete for the ip subtree — the remaining deferred
  Port-channel protocol subtree (ipv6 — 11 GO classes), then the
  remaining non-reserved interface list types. Blockers
  unchanged (B1, VRF_DEF_MUST, NO_RENDERER); reserved pools stay
  holdout-only; training held, $0 spend.
