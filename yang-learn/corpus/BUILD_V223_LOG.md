# Corpus v223 build log — DEPTH tranche 220 (RS, ip-under-Vlan profiles)

Plan: `yang-learn/CORPUS_V223_PLAN.md` (commit 80bc997d9,
committed BEFORE any v223 generation). Built 2026-12-11 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v222 completed IV/SR/TE depth over the
ip-under-Vlan classes and named the next frontier: RS
profiles over these classes (v223). This tranche supplies that
RS over 24 of the 35 v222 range leaves (the v203 pattern).
This tranche launches NO training, spends $0, and publishes
nothing to Hugging Face — its records land in later snapshots.

Generator: `gen_corpus_v223.py` (adapted from gen_corpus_v203.py;
disclosed adaptations in CORPUS_V223_PLAN.md §3: scope
Tunnel → Vlan, version v203 → v223, supply references
v202 → v222, probe references v196 → v216, profile ids
P727–P732/P733/P734 → P807–P812 train / P813/P814 holdout, part
name rs_tunnelip → rs_vlanip, finalize
base-file set extended through v222, coverage dir v203cov →
v223cov, tranche 200 → 220, RS precedent lists extended
through v221, and the finalize blocker text updated for the 56
NO-GO Vlan classes of the v216 probe (the 7 ip ones via NO_GO
in v222); one residual v203-era string the token transform
missed — the ip NO-GO count in the finalize blocker text
(10 → 7, the v222 count) — was corrected in-place before any
generation, no labels changed). The
adapted generator was diffed against gen_corpus_v203.py
(normalizing the renamed tokens) before any generation: the
only differences are the intended version/scope/profile changes
above (the three adapted verifiers diffed identically clean).
The class derivation was re-run pre-generation on 2026-12-11
(derive_v223.py + derive_out.txt in hidden_files/v223probe/):
exactly 35 classes (35 range / 0 enumeration), 27 SR/TE-eligible,
0 PRE_EXCLUDED, all 24 RS-targeted leaves present with the plan
§1 ranges and evidenced in the v222 records. All files passed
py_compile before any generation.

Baseline (counted on disk 2026-12-11, manifest accounting):
train 181,260 / dev 10,626 / holdouts 33,573; coverage 75,175 raw
/ 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v223 (generated FIRST)

Generator: `gen_corpus_v223.py holdout`. Reservations:
profiles P813/P814 only.

- generated **120**: RS 120 (P813 60 / P814 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v223
- independent verification `verify_v223_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v223.py`, `verify_v223_common.py`,
`verify_v223_holdout.py` and `verify_v223_rs.py` were written
after the plan commit 80bc997d9 and are committed with this
batch (same as v20–v222 practice); no v223 generation preceded
the plan commit.

## Batch 2 — RS (`rs_vlanip`)

Generator: `gen_corpus_v223.py rs_vlanip`. Profiles P807–P812,
24 distinct range leaves.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts
  allowed 233 / not_allowed 127
- independent verification `verify_v223_rs.py`: **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: **0** — RS records carry no yangson arbitration
  (profile rules, `validation: {tool: none}`)
- prompt-collision dedupes: 0
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche —
  IV/SR/TE were v222; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +335 / dev +25; holdout-v223 120
- corpus total after v223: **train 181,595** / dev 10,651 /
  holdouts 33,693
- coverage (strict, v3_coverage.py): before v223 75,175 raw /
  39,775 normalized → after v223 additions **75,175 raw /
  39,775 normalized** (flat — every RS rule-target leaf was
  already evidenced by v222; 97.6% of the 77,026 goal)
- manifest: `corpus/manifest_v223_addendum.json`
- git freeze check: no v1–v222 corpus file modified by this
  build (all v223 work in new files)
- MILESTONE: with v223 the ip-under-Vlan subtree has
  full IV/SR/TE/RS depth over the v216 probe map (35 GO classes,
  RS over 24 of 35 range leaves; the remaining 11 range leaves
  keep their v222 IV/SR/TE depth only). Next frontier: the
  last deferred Vlan protocol subtree (ipv6 — 11 GO
  classes), the remaining non-reserved interface list types,
  cross-family compositions, or the held B1 library extension.
  Blockers unchanged (B1, VRF_DEF_MUST, NO_RENDERER); reserved
  pools stay holdout-only; training held, $0 spend.
