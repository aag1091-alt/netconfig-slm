# Corpus v232 build log — DEPTH tranche 229 (RS, ip-under-Loopback profiles)

Plan: `yang-learn/CORPUS_V232_PLAN.md` (commit 5874d82a2,
committed BEFORE any v232 generation). Built 2026-12-11 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v231 completed IV/SR/TE depth over the
ip-under-Loopback classes and named the next frontier: RS
profiles over these classes (v232). This tranche supplies that
RS over 24 of the 35 v231 range leaves (the v223 pattern).
This tranche launches NO training, spends $0, and publishes
nothing to Hugging Face — its records land in later snapshots.

Generator: `gen_corpus_v232.py` (adapted from gen_corpus_v223.py;
disclosed adaptations in CORPUS_V232_PLAN.md §3: scope
Vlan → Loopback, version v223 → v232, supply references
v222 → v231, probe references v216 → v226, profile ids P807–P812/P813/P814 →
P839–P844 train / P845/P846 holdout, part name rs_vlanip →
rs_loopbackip, finalize base-file set extended through v231,
coverage dir v223cov → v232cov, tranche 220 → 229, finalize
blocker text updated for the v226 Loopback probe (33 NO-GO)).
The adapted generator was diffed against gen_corpus_v223.py
(normalizing the renamed tokens) before any generation: the
only differences are the intended version/scope/profile changes
above (the three adapted verifiers diffed identically clean).
One generator fix disclosed: the docstring RS-method list's
v203-origin entry (carried in v223's list as a stray "v223" from
its own adaptation) was restored to v203 by hand before any
generation; no labels changed. The class derivation was re-run
pre-generation on 2026-12-11 (derive_v232.py + derive_out.txt in
hidden_files/v232probe/): exactly 35 classes (35 range /
0 enumeration), 27 SR/TE-eligible, 0 PRE_EXCLUDED, all 24
RS-targeted leaves present with the plan §1 ranges and
evidenced in the v231 records. All files passed py_compile
before any generation.

Baseline (counted on disk 2026-12-11, manifest accounting):
train 184,656 / dev 10,986 / holdouts 34,607; coverage 75,182 raw
/ 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v232 (generated FIRST)

Generator: `gen_corpus_v232.py holdout`. Reservations:
profiles P845/P846 only.

- generated **120**: RS 120 (P845 60 / P846 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v232
- independent verification `verify_v232_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v232.py`, `verify_v232_common.py`,
`verify_v232_holdout.py` and `verify_v232_rs.py` were written
after the plan commit 5874d82a2 and are committed with this batch
(same as v20–v231 practice); no v232 generation preceded the plan
commit.

## Batch 2 — RS (`rs_loopbackip`)

Generator: `gen_corpus_v232.py rs_loopbackip`. Profiles P839–P844,
24 distinct range leaves.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts
  allowed 233 / not_allowed 127
- independent verification `verify_v232_rs.py`: **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: **0** — RS records carry no yangson arbitration
  (profile rules, `validation: {tool: none}`)
- prompt-collision dedupes: 0
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche — IV/SR/TE
  were v231; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +335 / dev +25; holdout-v232 120
- corpus total after v232: **train 184,991** / dev 11,011 /
  holdouts 34,727
- coverage (strict, v3_coverage.py): before v232 75,182 raw /
  39,775 normalized → after v232 additions **75,182 raw /
  39,775 normalized** (flat — every RS rule-target leaf was
  already evidenced by v231; 97.6% of the 77,026 goal)
- manifest: `corpus/manifest_v232_addendum.json`
- git freeze check: no v1–v231 corpus file modified by this
  build (all v232 work in new files)
- note: the first finalize invocation was interrupted by a
  service restart after the additions files were written and
  the before-coverage was computed; finalize was re-run once
  (it is idempotent — additions rewritten identically, sorted
  by id) and completed cleanly with the counts above; no batch
  was regenerated.
- MILESTONE: with v232 the ip-under-Loopback subtree has
  full IV/SR/TE/RS depth over the v226 probe map (35 GO classes,
  RS over 24 of the 35 range leaves; the remaining 11 range
  leaves keep their v231 IV/SR/TE depth only). Next frontier:
  the last deferred Loopback protocol subtree (ipv6 — 11 GO
  classes), the remaining non-reserved interface list types,
  cross-family compositions, or the held B1 library extension.
  Blockers unchanged (B1, VRF_DEF_MUST, NO_RENDERER); reserved
  pools stay holdout-only; training held, $0 spend.
