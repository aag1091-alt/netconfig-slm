# Corpus v212 build log — DEPTH tranche 209 (IV + SR/TE, Virtual-Template/ip only)

Plan: `yang-learn/CORPUS_V212_PLAN.md` (commit 67bae5c18,
committed BEFORE any v212 generation). Built 2026-12-10 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v206 completed the Virtual-Template
interface-native subtrees (IV/SR/TE) and v207 their RS profiles;
v208 took the first deferred protocol subtree (ospfv3) and v209
its RS profiles; v210 took the second (isis) and v211 its RS
profiles. This tranche takes the third deferred subtree —
**ip under Virtual-Template only** (18 GO classes of the v206
probe), mirroring v202's ip-under-Tunnel tranche, RS deferred
to v213. This tranche launches NO training, spends $0, and
publishes nothing to Hugging Face — its records land in later
snapshots.

Generator: `gen_corpus_v212.py` (adapted from gen_corpus_v210.py;
disclosed adaptations in CORPUS_V212_PLAN.md §3: scope subtree
isis → ip, version v210 → v212 throughout, NO_GO set replaced
with the 7 Virtual-Template ip entries of gen_corpus_v206.py,
class-count assertions 42/24 → 18/12, part names
iv_virtualtemplateisis/srte_virtualtemplateisis →
iv_virtualtemplateip/srte_virtualtemplateip, holdout IP
10.210.0.1 → 10.212.0.1, finalize base-file set extended through
v211, RS deferral v211 → v213, tranche 207 → 209, coverage dir
v210cov → v212cov; three residual v210-era strings the token
transform missed — the frozen-corpus ranges, the tokens note and
the holdout-range text — were corrected in-place before any
generation, no labels changed). The adapted generator was diffed
against gen_corpus_v210.py (normalizing the renamed tokens)
before any generation: the only differences are the intended
version/scope/count changes above. No generator bring-up fixes
were needed. The class derivation was re-run pre-generation on
2026-12-10 (derive_v212.py + derive_out.txt in
hidden_files/v212probe/: an in-memory transformation of the v206
generator — NO_GO replaced by the 7 Virtual-Template ip entries,
the deferred-subtree filter replaced by the ip scope filter):
exactly 18 classes (18 range / 0 enumeration), 12 SR/TE-eligible,
0 PRE_EXCLUDED — matching the v206 probe's ip GO count. All files
passed py_compile before any generation.

Baseline (counted on disk 2026-12-10, manifest accounting):
train 175,997 / dev 10,172 / holdouts 32,013; coverage 75,175 raw
/ 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v212 (generated FIRST)

Generator: `gen_corpus_v212.py holdout`. Reservations:
Virtual-Template name 24 only, holdout IP 10.212.0.1.

- generated **60**: IV 36 + SR 12 + TE 12
- yangson drops **0**
- prompt-overlap drops **0**
- final **60**: IV 36 / SR 12 / TE 12, split held_out_v212
- independent verification `verify_v212_holdout.py`: **60
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v212.py`, `verify_v212_common.py`,
`verify_v212_holdout.py`, `verify_v212_iv.py` and
`verify_v212_srte.py` were written after the plan commit
67bae5c18 and are committed with this batch (same as v186–v211
practice); no v212 generation preceded the plan commit.

## Batch 2 — IV (`iv_virtualtemplateip`)

Generator: `gen_corpus_v212.py iv_virtualtemplateip`. All 18
classes.

- generated **160**; yangson drops **0**; prompt dedupes **0**
- final **160**: splits train 133 / dev 27; verdicts
  invalid 72 / valid 88
- independent verification `verify_v212_iv.py`: **160 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **60 checked, 0 errors**

## Batch 3 — SR/TE (`srte_virtualtemplateip`)

Generator: `gen_corpus_v212.py srte_virtualtemplateip`. The 12
eligible classes only.

- generated **96**; yangson drops **0**; prompt dedupes **0**
- final **96**: SR 48 / TE 48; splits train 70 / dev 26
- independent verification `verify_v212_srte.py`: **96 checked,
  0 errors** (first run clean)

## Drops summary (whole build)

- yangson drops: 0 across all batches
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred to
  v213; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +203 / dev +53; holdout-v212 60
- corpus total after v212: **train 176,200** / dev 10,225 /
  holdouts 32,073
- coverage (strict, v3_coverage.py): before v212 75,175 raw /
  39,775 normalized → after v212 additions **75,175 raw /
  39,775 normalized** (flat by design — every IV/SR/TE
  rule-target leaf was already evidenced; 97.6% of the 77,026 goal)
- manifest: `corpus/manifest_v212_addendum.json`
- git freeze check: no v1–v211 corpus file modified by this
  build (all v212 work in new files)
- MILESTONE: with v212 the ip-under-Virtual-Template subtree
  has IV/SR/TE depth over the v206 probe map. Next frontier: RS
  profiles over these classes (v213), then the last deferred
  Virtual-Template protocol subtree (ipv6, 3 GO classes), the
  remaining non-reserved interface list types, cross-family
  compositions, or the held B1 library extension. Blockers
  unchanged (B1, VRF_DEF_MUST, NO_RENDERER); reserved pools stay
  holdout-only; training held, $0 spend.
