# Corpus v197 build log — DEPTH tranche 194 (RS, Tunnel interface-native profiles)

Plan: `yang-learn/CORPUS_V197_PLAN.md` (commit 386d80a93,
committed BEFORE any v197 generation). Built 2026-12-10 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v196 completed IV/SR/TE over the 40
interface-native GO classes of the v196 fresh probe over Tunnel
and deferred RS to this tranche (the v186→v187 pattern). This
tranche launches NO training, spends $0, and publishes nothing
to Hugging Face — its records land in later snapshots.

Generator: `gen_corpus_v197.py` (adapted from gen_corpus_v195.py;
disclosed adaptations: scope ipv6-under-Port-channel → Tunnel
interface-native subtrees, version v195 → v197 throughout,
profile ids P695–P700/P701/P702 → P703–P708 train / P709/P710
holdout, part name rs_portchannelipv6 → rs_tunnel, finalize
base-file set extended through v196, coverage dir v195cov →
v197cov, tranche 192 → 194, and the finalize validation/blocker
texts updated to the v196 level). The profiles themselves are
newly authored for the 25 Tunnel range leaves of the plan §1
(the v195 profile set's leaves do not exist under Tunnel). The
class derivation was re-run pre-generation on 2026-12-10
(derive_v197.py + derive_out.txt in hidden_files/v197probe/):
exactly 40 classes (36 range / 4 enumeration), all 25 chosen
paths present with ranges identical to the plan §1 values, every
class must/when-free by the v196 class filter. The one range
class yangson dropped in full in v196 (lisp nbr-proxy-reply
requests) is excluded from RS targeting per the v187 precedent.
All question values lie inside each leaf's base schema range, so
every verdict is decided by the profile predicate alone. No
generator bring-up fixes were needed; all files passed py_compile
before any generation.

Baseline (counted on disk 2026-12-10, manifest accounting):
train 168,512 / dev 9,591 / holdouts 29,773; coverage 75,168 raw
/ 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v197 (`holdout`)

Generator: `gen_corpus_v197.py holdout`. Profiles P709/P710 only.

- generated **120**; prompt overlap dropped **0**
- final **120**: all revised_schema, split `held_out_v197`
- independent verification `verify_v197_holdout.py`: **120 checked,
  0 errors** (first run clean)

Note: `gen_corpus_v197.py`, `verify_v197_common.py`,
`verify_v197_holdout.py` and `verify_v197_rs.py` were written
after the plan commit 386d80a93 and are committed with this batch
(same as v20–v196 practice); no v197 generation preceded the plan
commit.

## Batch 2 — RS (`rs_tunnel`)

Generator: `gen_corpus_v197.py rs_tunnel`. Profiles P703–P708.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts allowed 231 /
  not_allowed 129
- independent verification `verify_v197_rs.py`: **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: n/a (RS tranche — profile rules, no yangson
  arbitration; RS records carry `validation: {tool: none}`)
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche —
  IV/SR/TE for these classes landed in v196; PM breadth
  exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +335 / dev +25; holdout-v197 120
- corpus total after v197: **train 168,847** / dev 9,616 /
  holdouts 29,893
- coverage (strict, v3_coverage.py): before v197 75,168 raw /
  39,775 normalized → after v197 additions **75,168 raw /
  39,775 normalized** (flat by design — every RS rule-target
  leaf was already evidenced by v196; 97.6% of the 77,026 goal)
- manifest: `corpus/manifest_v197_addendum.json`
- git freeze check: no v1–v196 corpus file modified by this
  build (all v197 work in new files)
- MILESTONE: with v197 the Tunnel interface-native subtrees
  have full IV/SR/TE/RS depth over the v196 probe map (RS over
  25 of the 35 evidenced range classes; the lisp nbr-proxy-reply
  range class dropped in full by yangson in v196 keeps no depth
  in any family). Next frontier: the deferred Tunnel protocol
  subtrees (ospfv3 first — 190 GO classes), the remaining
  non-reserved interface list types, cross-family compositions,
  or the held B1 library extension. Blockers unchanged (B1,
  VRF_DEF_MUST, NO_RENDERER); reserved pools stay holdout-only;
  training held, $0 spend.
