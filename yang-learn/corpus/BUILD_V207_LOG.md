# Corpus v207 build log — DEPTH tranche 204 (RS, Virtual-Template interface-native profiles)

Plan: `yang-learn/CORPUS_V207_PLAN.md` (commit f11058481,
committed BEFORE any v207 generation). Built 2026-12-10 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v206 completed IV/SR/TE over the 60
Virtual-Template interface-native GO classes of the v206 probe
and deferred RS to this tranche (the v196→v197 / v202→v203
pattern). This tranche launches NO training, spends $0, and
publishes nothing to Hugging Face — its records land in later
snapshots.

Generator: `gen_corpus_v207.py` (adapted from gen_corpus_v203.py;
disclosed adaptations: scope ip-under-Tunnel → Virtual-Template
interface-native, version v203 → v207 throughout, supply
references v202 → v206, profile ids P727–P732/P733/P734 →
P743–P748 train / P749/P750 holdout, part name rs_tunnelip →
rs_virtualtemplate, group prefixes rs203/hrs203 → rs207/hrs207,
coverage outputs before203/after203 → before207/after207,
finalize base-file set extended through v206, coverage dir
v203cov → v207cov, tranche 200 → 204, RS precedent lists extended
through v205, and the finalize blocker text updated for the 101
NO-GO Virtual-Template classes of the v206 probe; the 24 rule
leaves, nouns and all profile definitions are newly authored for
the Virtual-Template supply, per CORPUS_V207_PLAN.md §1). The
adapted generator was diffed against gen_corpus_v203.py
(normalizing the renamed tokens) before any generation: the only
differences are the intended version/scope/profile changes above
plus the newly authored paths/nouns/profiles. The class
derivation was re-run pre-generation on 2026-12-10
(derive_v207.py + derive_out.txt in hidden_files/v207probe/):
exactly 60 classes (39 range / 21 enumeration), 0 PRE_EXCLUDED,
all 24 chosen paths present in the v206 classes() table and in
the v206 train/dev/holdout records, ranges identical to the
v206 §1 values, every class must/when-free by the v206 class
filter. All question values lie inside each leaf's base schema
range, so every verdict is decided by the profile predicate
alone. No generator bring-up fixes were needed. All files passed
py_compile before any generation.

Baseline (counted on disk 2026-12-10, manifest accounting):
train 173,211 / dev 9,992 / holdouts 31,189; coverage 75,175 raw
/ 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v207 (`holdout`)

Generator: `gen_corpus_v207.py holdout`. Profiles P749/P750 only.

- generated **120**; prompt overlap dropped **0**
- final **120**: all revised_schema, split `held_out_v207`
- independent verification `verify_v207_holdout.py`: **120 checked,
  0 errors** (first run clean)

Note: `gen_corpus_v207.py`, `verify_v207_common.py`,
`verify_v207_holdout.py` and `verify_v207_rs.py` were written
after the plan commit f11058481 and are committed with this batch
(same as v20–v206 practice); no v207 generation preceded the plan
commit.

## Batch 2 — RS (`rs_virtualtemplate`)

Generator: `gen_corpus_v207.py rs_virtualtemplate`. Profiles P743–P748.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts allowed 227 /
  not_allowed 133
- independent verification `verify_v207_rs.py`: **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: n/a (RS tranche — profile rules, no yangson
  arbitration; RS records carry `validation: {tool: none}`)
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche —
  IV/SR/TE for these classes landed in v206; PM breadth
  exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +335 / dev +25; holdout-v207 120
- corpus total after v207: **train 173,546** / dev 10,017 /
  holdouts 31,309
- coverage (strict, v3_coverage.py): before v207 75,175 raw /
  39,775 normalized → after v207 additions **75,175 raw /
  39,775 normalized** (flat by design — every RS rule-target
  leaf was already evidenced by v206; 97.6% of the 77,026 goal)
- manifest: `corpus/manifest_v207_addendum.json`
- git freeze check: no v1–v206 corpus file modified by this
  build (all v207 work in new files)
- One text-only finalize fix, disclosed: the generator's blocker
  string initially carried the v203 count "81 NO-GO" for the
  Virtual-Template classes; corrected to 101 (the v206 probe
  count) and finalize re-run — manifest regenerated, no data
  changed.
- MILESTONE: with v207 the Virtual-Template interface-native
  subtrees have full IV/SR/TE/RS depth over the v206 probe map
  (RS over 24 of 39 range leaves; the other 15 range leaves and
  the 21 enumeration classes keep their v206 IV/SR/TE depth
  only). Next frontier: the deferred Virtual-Template protocol
  subtrees (ospfv3 first — 166 GO classes), the remaining
  non-reserved interface list types, cross-family compositions,
  or the held B1 library extension. Blockers unchanged (B1,
  VRF_DEF_MUST, NO_RENDERER); reserved pools stay holdout-only;
  training held, $0 spend.
