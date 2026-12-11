# Corpus v227 build log — DEPTH tranche 224 (RS, Loopback interface-native profiles)

Plan: `yang-learn/CORPUS_V227_PLAN.md` (commit 6b7c54463,
committed BEFORE any v227 generation). Built 2026-12-11 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v226 completed IV/SR/TE over the 15
Loopback interface-native GO classes of the v226 probe and deferred RS
to this tranche (the v216→v217 pattern). This tranche
launches NO training, spends $0, and publishes nothing to
Hugging Face — its records land in later snapshots.

Generator: `gen_corpus_v227.py` (adapted from gen_corpus_v225.py;
disclosed adaptations in CORPUS_V227_PLAN.md §3: scope
ipv6-under-Vlan → Loopback interface-native, version v225 → v227 throughout, supply
v224 → v226, profile ids P815–P820/P821/P822 →
P823–P828 train / P829/P830 holdout, part name rs_vlanipv6 →
rs_loopback, finalize base-file set extended through v226,
coverage dir v225cov → v227cov, tranche 222 → 224, RS precedent
lists extended through v225, finalize blocker text updated for
the 33 NO-GO Loopback classes of the v226 probe, the v225 file's
leftover v205 plan/build-log strings in finalize corrected to
v227, and the profile definitions replaced wholesale with the
plan §1 Loopback definitions over the 10 RS-targeted leaves).
The adapted generator was diffed against gen_corpus_v225.py
(normalizing the renamed tokens) before any generation: the
only differences are the intended version/scope/profile changes
above (one adaptation bug caught in bring-up and fixed before
any generation: the first make_gen pass anchored the docstring
replacement to the start of file, so the v225 docstring survived
with stale v224/P815 references — the anchor was corrected and
the generator regenerated, still before any v227 record existed).
The class derivation was re-run pre-generation on 2026-12-11
(derive_v227.py + derive_out.txt in hidden_files/v227probe/):
exactly 15 classes (12 range / 3 enumeration), all 10 chosen
paths present in the v226 classes() table and in the v226
train/dev/holdout records, ranges identical to the plan §1
values, every class must/when-free by the v226 class filter.
All question values lie inside each
leaf's base schema range, so every verdict is decided by the
profile predicate alone. All files passed py_compile before any
generation.

Baseline (counted on disk 2026-12-11, manifest accounting):
train 182,156 / dev 10,786 / holdouts 33,897; coverage 75,182 raw
/ 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v227 (`holdout`)

Generator: `gen_corpus_v227.py holdout`. Profiles P829/P830 only.

- generated **120**; prompt overlap dropped **0**
- final **120**: all revised_schema, split `held_out_v227`
- independent verification `verify_v227_holdout.py`: **120 checked,
  0 errors** (first run clean)

Note: `gen_corpus_v227.py`, `verify_v227_common.py`,
`verify_v227_holdout.py` and `verify_v227_rs.py` were written
after the plan commit 6b7c54463 and are committed with this batch
(same as v20–v226 practice); no v227 generation preceded the plan
commit.

## Batch 2 — RS (`rs_loopback`)

Generator: `gen_corpus_v227.py rs_loopback`. Profiles P823–P828.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts allowed 230 /
  not_allowed 130
- independent verification `verify_v227_rs.py`: **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **120 checked, 0 errors**

One generator fix disclosed: the first `rs_loopback` invocation
failed with a NameError before any record was written — the
adapted gen_rs still called the v225 profile function name
(`_rs_profiles225`); the call was corrected to
`_rs_profiles227` in the adaptation script and the generator
regenerated (that one-line change is committed with this batch);
no labels changed.

## Drops summary (whole build)

- yangson drops: n/a (RS tranche — profile rules, no yangson
  arbitration; RS records carry `validation: {tool: none}`)
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche —
  IV/SR/TE for these classes landed in v226; PM breadth
  exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +335 / dev +25; holdout-v227 120
- corpus total after v227: **train 182,491** / dev 10,811 /
  holdouts 34,017
- coverage (strict, v3_coverage.py): before v227 75,182 raw /
  39,775 normalized → after v227 additions **75,182 raw /
  39,775 normalized** (flat by design — every RS rule-target
  leaf was already evidenced by v226; 97.6% of the 77,026 goal)
- manifest: `corpus/manifest_v227_addendum.json`
- git freeze check: no v1–v226 corpus file modified by this
  build (all v227 work in new files)
- MILESTONE: with v227 the Loopback interface-native subtrees
  have full IV/SR/TE/RS depth over the v226 probe map (RS over
  10 of the 12 range leaves; the 3 enumeration classes, the
  key-target Tunnel name leaf and the ungrounded lisp requests
  leaf keep their v226 depth only). Next frontier: the deferred
  Loopback protocol subtrees (ospfv3 first, then isis/ip/ipv6 —
  153 GO classes), the other non-reserved interface list types,
  cross-family compositions, or the held B1 library extension.
  Blockers unchanged (B1, VRF_DEF_MUST, NO_RENDERER); reserved
  pools stay holdout-only; training held, $0 spend.
