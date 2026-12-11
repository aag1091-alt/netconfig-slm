# Corpus v214 build log — DEPTH tranche 211 (IV + SR/TE, Virtual-Template/ipv6 only)

Plan: `yang-learn/CORPUS_V214_PLAN.md` (commit 7bd84e0e5,
committed BEFORE any v214 generation). Built 2026-12-10 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v212 completed IV/SR/TE over the 18
ip-under-Virtual-Template GO classes of the v206 probe and
v213 their RS profiles; this tranche takes the fourth and last
deferred protocol subtree (ipv6, 3 GO classes) and defers RS
to v215 (the v212→v213 pattern). This tranche launches NO
training, spends $0, and publishes nothing to Hugging Face —
its records land in later snapshots.

Generator: `gen_corpus_v214.py` (adapted from gen_corpus_v212.py;
disclosed adaptations in CORPUS_V214_PLAN.md §3: scope
ip → ipv6, version v212 → v214 throughout, NO_GO replaced by
the 8 Virtual-Template ipv6 entries of the v206 generator,
class-count assertions 18/12 → 3/3, part names
iv_virtualtemplateip/srte_virtualtemplateip →
iv_virtualtemplateipv6/srte_virtualtemplateipv6, holdout IP
10.212.0.1 → 10.214.0.1, finalize base-file set extended through
v213, RS deferral v213 → v215, tranche 209 → 211, coverage dir
v212cov → v214cov; the residual v212-era scope strings in the
docstring, class-table comments and finalize addendum (ip counts,
deferred-subtree text, RS deferral) were corrected in-place
before any generation, no labels changed). The adapted
generator was diffed against gen_corpus_v212.py (normalizing
the renamed tokens) before any generation: the only differences
are the intended version/scope/profile changes above. The class
derivation was re-run pre-generation on 2026-12-10
(derive_v214.py + derive_out.txt in hidden_files/v214probe/):
exactly 3 classes (2 range / 1 enumeration), 3 SR/TE-eligible,
0 PRE_EXCLUDED — matching the v206 probe. No generator bring-up
fixes were needed; all files passed py_compile before any
generation.

Baseline (counted on disk 2026-12-10, manifest accounting):
train 176,535 / dev 10,250 / holdouts 32,193; coverage 75,175 raw
/ 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v214 (`holdout`)

Generator: `gen_corpus_v214.py holdout`. Reservations: interface
name 24 only, holdout IP 10.214.0.1.

- generated **12** (IV 6 / SR 3 / TE 3); prompt overlap dropped **0**
- yangson drops: IV 0, SR/TE 0
- final **12**: split `held_out_v214`
- independent verification `verify_v214_holdout.py`: **12 checked,
  0 errors** (first run clean)

Note: `gen_corpus_v214.py`, `verify_v214_common.py`,
`verify_v214_holdout.py`, `verify_v214_iv.py` and
`verify_v214_srte.py` were written after the plan commit
7bd84e0e5 and are committed with this batch (same as v20–v213
practice); no v214 generation preceded the plan commit.

## Batch 2 — IV (`iv_virtualtemplateipv6`)

Generator: `gen_corpus_v214.py iv_virtualtemplateipv6`. All 3 classes.

- generated **23**; yangson drops **0**; prompt dedupes **0**
- final **23**: splits train 0 / dev 23; verdicts invalid 10 / valid 13
  (split outcome disclosed: the per-part dev quota 26 with
  whole-group assignment — 3 scenario groups totalling 23 records,
  all under the quota — puts every IV record in dev; the quota was
  carried unchanged from v212 per the plan, not adjusted)
- independent verification `verify_v214_iv.py`: **23 checked,
  0 errors** (first run clean); holdout re-verified after the
  IV part landed: **12 checked, 0 errors**

## Batch 3 — SR/TE (`srte_virtualtemplateipv6`)

Generator: `gen_corpus_v214.py srte_virtualtemplateipv6`. The 3 eligible
classes only.

- generated **24**; yangson drops **0**; prompt dedupes **0**
- final **24**: splits train 0 / dev 24; families SR 12 / TE 12
  (same disclosed whole-group quota outcome as batch 2: 12 scenario
  groups totalling 24 records, all under the quota 26)
- independent verification `verify_v214_srte.py`: **24 checked,
  0 errors** (first run clean)

## Drops summary (whole build)

- yangson drops: 0 across all batches
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred to
  v215; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +0 / dev +47; holdout-v214 12
  (train +0 is the disclosed whole-group quota outcome of
  batches 2–3 — every IV/SR/TE record in this 3-class tranche
  landed in dev; no record was moved or relabelled to change it)
- corpus total after v214: **train 176,535** / dev 10,297 /
  holdouts 32,205
- coverage (strict, v3_coverage.py): before v214 75,175 raw /
  39,775 normalized → after v214 additions **75,175 raw /
  39,775 normalized** (flat — the 3 ipv6-under-Virtual-Template
  leaves were already directly evidenced by PM breadth;
  97.6% of the 77,026 goal)
- manifest: `corpus/manifest_v214_addendum.json`
- git freeze check: no v1–v213 corpus file modified by this
  build (all v214 work in new files)
- MILESTONE: with v214 the ipv6-under-Virtual-Template subtree
  has IV/SR/TE depth over the v206 probe map, completing all
  four deferred Virtual-Template protocol subtrees (ospfv3
  v208/v209, isis v210/v211, ip v212/v213, ipv6 v214). Next
  frontier: RS profiles over the ipv6 classes (v215), the
  remaining non-reserved interface list types, cross-family
  compositions, or the held B1 library extension. Blockers
  unchanged (B1, VRF_DEF_MUST, NO_RENDERER); reserved pools stay
  holdout-only; training held, $0 spend.
