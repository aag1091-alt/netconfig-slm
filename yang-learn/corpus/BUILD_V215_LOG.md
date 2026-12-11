# Corpus v215 build log — DEPTH tranche 212 (RS, ipv6-under-Virtual-Template profiles)

Plan: `yang-learn/CORPUS_V215_PLAN.md` (commit a112ef1ac,
committed BEFORE any v215 generation). Built 2026-12-10 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v214 completed IV/SR/TE over the 3
ipv6-under-Virtual-Template GO classes of the v206 probe and
deferred RS to this tranche (the v212→v213 pattern). This tranche
launches NO training, spends $0, and publishes nothing to
Hugging Face — its records land in later snapshots.

Generator: `gen_corpus_v215.py` (adapted from gen_corpus_v213.py;
disclosed adaptations in CORPUS_V215_PLAN.md §3: scope
ip → ipv6, version v213 → v215 throughout, prior-tranche
references v212 → v214, profile ids P767–P772/P773/P774 →
P775–P780 train / P781/P782 holdout, part name
rs_virtualtemplateip → rs_virtualtemplateipv6, the 12 igmp
source paths and nouns replaced by the 3 ipv6 nd/ra paths and
nouns, the enum question builders (_enum_oneofq / _enum_notq,
adapted from gen_corpus_v23.py) and the pair question builder
added, all profile definitions authored this run (the extended
small-supply pattern), finalize base-file set extended through
v214, coverage dir v213cov → v215cov, tranche 210 → 212, RS
precedent lists extended through v213, and the finalize blocker
text updated for the v214 ipv6 supply; three residual
transform-era strings — the docstring RS-method list's
self-reference (→ v213), the docstring distinct-leaf sentence
(superseded by the 3-leaf supply note) and the finalize
validation list's self-reference (→ v213) — were corrected
in-place before any generation, no labels changed). The adapted
generator was diffed against gen_corpus_v213.py (normalizing the
renamed tokens) before any generation: the only differences are
the intended version/scope/profile changes above. The class
derivation was re-run pre-generation on 2026-12-10
(derive_v215.py + derive_out.txt in hidden_files/v215probe/):
exactly 3 classes (2 range / 1 enumeration), all 3 chosen
paths present in the v214 classes() table and in the v214
records, ranges identical to the v214 §1 values, every class
must/when-free by the v214 class filter, all 3 RS-target leaves
SR/TE-eligible in v214. All question values lie inside each leaf's base schema
range, so every verdict is decided by the profile predicate
alone. No generator bring-up fixes were needed; all files passed
py_compile before any generation.

Baseline (counted on disk 2026-12-10, manifest accounting):
train 176,535 / dev 10,297 / holdouts 32,205; coverage 75,175 raw
/ 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v215 (`holdout`)

Generator: `gen_corpus_v215.py holdout`. Profiles P781/P782 only.

- generated **120**; prompt overlap dropped **0**
- final **120**: all revised_schema, split `held_out_v215`
- independent verification `verify_v215_holdout.py`: **120 checked,
  0 errors** (first run clean)

Note: `gen_corpus_v215.py`, `verify_v215_common.py`,
`verify_v215_holdout.py` and `verify_v215_rs.py` were written
after the plan commit a112ef1ac and are committed with this batch
(same as v20–v214 practice); no v215 generation preceded the plan
commit.

## Batch 2 — RS (`rs_virtualtemplateipv6`)

Generator: `gen_corpus_v215.py rs_virtualtemplateipv6`. Profiles P775–P780.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts allowed 232 /
  not_allowed 128
- independent verification `verify_v215_rs.py`: **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: n/a (RS tranche — profile rules, no yangson
  arbitration; RS records carry `validation: {tool: none}`)
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche —
  IV/SR/TE for these classes landed in v214; PM breadth
  exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +335 / dev +25; holdout-v215 120
- corpus total after v215: **train 176,870** / dev 10,322 /
  holdouts 32,325
- coverage (strict, v3_coverage.py): before v215 75,175 raw /
  39,775 normalized → after v215 additions **75,175 raw /
  39,775 normalized** (flat by design — every RS rule-target
  leaf was already evidenced by v214; 97.6% of the 77,026 goal)
- manifest: `corpus/manifest_v215_addendum.json`
- git freeze check: no v1–v214 corpus file modified by this
  build (all v215 work in new files)
- MILESTONE: with v215 the ipv6-under-Virtual-Template subtree
  has full IV/SR/TE/RS depth over the v206 probe map, completing
  all four deferred Virtual-Template protocol subtrees
  (ospfv3 v208/v209, isis v210/v211, ip v212/v213, ipv6
  v214/v215) at full depth. Next frontier: the remaining
  non-reserved interface list types, cross-family compositions,
  or the held B1 library extension. Blockers
  unchanged (B1, VRF_DEF_MUST, NO_RENDERER); reserved pools stay
  holdout-only; training held, $0 spend.
