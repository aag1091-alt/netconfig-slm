# Corpus v213 build log — DEPTH tranche 210 (RS, ip-under-Virtual-Template profiles)

Plan: `yang-learn/CORPUS_V213_PLAN.md` (commit ea5c305d6,
committed BEFORE any v213 generation). Built 2026-12-10 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v212 completed IV/SR/TE over the 18
ip-under-Virtual-Template GO classes of the v206 probe and
deferred RS to this tranche (the v210→v211 pattern). This tranche
launches NO training, spends $0, and publishes nothing to
Hugging Face — its records land in later snapshots.

Generator: `gen_corpus_v213.py` (adapted from gen_corpus_v203.py;
disclosed adaptations in CORPUS_V213_PLAN.md §3: scope
Tunnel → Virtual-Template, version v203 → v213 throughout, probe
references v196 → v206, prior-tranche references v202 → v212,
profile ids P727–P732/P733/P734 → P767–P772 train / P773/P774
holdout, part name rs_tunnelip → rs_virtualtemplateip, the ospf
source paths and nouns (P_M–P_X / M–X of v203) dropped — the
ip-under-Virtual-Template supply is igmp-only, its 12 RS-target
leaves are v203's A–L paths with the interface list type changed,
train profiles P770–P772 and holdout profiles P773/P774 authored
this run (the small-supply second pass), finalize
base-file set extended through v212, coverage dir v203cov →
v213cov, tranche 200 → 210, RS precedent lists extended
through v211, and the finalize blocker text updated for the 101
NO-GO Virtual-Template classes of the v206 probe; two residual
v203-era strings the token transform missed — the 81 NO-GO count
(→ 101) and the docstring RS-method list's v203 entry (re-ordered
after the generic token pass) — were corrected in-place before any
generation, no labels changed). The adapted
generator was diffed against gen_corpus_v203.py (normalizing the
renamed tokens) before any generation: the only differences are
the intended version/scope/profile changes above. The class
derivation was re-run pre-generation on 2026-12-10
(derive_v213.py + derive_out.txt in hidden_files/v213probe/):
exactly 18 classes (18 range / 0 enumeration), all 12 chosen
paths present in the v212 classes() table and in the v212
records, ranges identical to the v212 §1 values, every class
must/when-free by the v212 class filter, all 12 RS-target leaves
SR/TE-eligible in v212; the 6 choice-ancestor leaves confirmed
present but ineligible (IV depth only). All question values lie inside each leaf's base schema
range, so every verdict is decided by the profile predicate
alone. No generator bring-up fixes were needed; all files passed
py_compile before any generation.

Baseline (counted on disk 2026-12-10, manifest accounting):
train 176,200 / dev 10,225 / holdouts 32,073; coverage 75,175 raw
/ 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v213 (`holdout`)

Generator: `gen_corpus_v213.py holdout`. Profiles P773/P774 only.

- generated **120**; prompt overlap dropped **0**
- final **120**: all revised_schema, split `held_out_v213`
- independent verification `verify_v213_holdout.py`: **120 checked,
  0 errors** (first run clean)

Note: `gen_corpus_v213.py`, `verify_v213_common.py`,
`verify_v213_holdout.py` and `verify_v213_rs.py` were written
after the plan commit ea5c305d6 and are committed with this batch
(same as v20–v212 practice); no v213 generation preceded the plan
commit.

## Batch 2 — RS (`rs_virtualtemplateip`)

Generator: `gen_corpus_v213.py rs_virtualtemplateip`. Profiles P767–P772.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts allowed 243 /
  not_allowed 117
- independent verification `verify_v213_rs.py`: **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: n/a (RS tranche — profile rules, no yangson
  arbitration; RS records carry `validation: {tool: none}`)
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche —
  IV/SR/TE for these classes landed in v212; PM breadth
  exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +335 / dev +25; holdout-v213 120
- corpus total after v213: **train 176,535** / dev 10,250 /
  holdouts 32,193
- coverage (strict, v3_coverage.py): before v213 75,175 raw /
  39,775 normalized → after v213 additions **75,175 raw /
  39,775 normalized** (flat by design — every RS rule-target
  leaf was already evidenced by v212; 97.6% of the 77,026 goal)
- manifest: `corpus/manifest_v213_addendum.json`
- git freeze check: no v1–v212 corpus file modified by this
  build (all v213 work in new files)
- MILESTONE: with v213 the ip-under-Virtual-Template subtree
  has full IV/SR/TE/RS depth over the v206 probe map (RS over
  all 12 non-choice range leaves; the 6 choice-ancestor leaves
  keep IV depth only). Next frontier: the last deferred
  Virtual-Template protocol subtree (ipv6, 3 GO classes), the
  remaining non-reserved interface list types, cross-family
  compositions, or the held B1 library extension. Blockers
  unchanged (B1, VRF_DEF_MUST, NO_RENDERER); reserved pools stay
  holdout-only; training held, $0 spend.
