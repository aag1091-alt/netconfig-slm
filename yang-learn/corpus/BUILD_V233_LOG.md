# Corpus v233 build log — DEPTH tranche 230 (IV + SR/TE, ipv6-under-Loopback)

Plan: `yang-learn/CORPUS_V233_PLAN.md` (commit 01b63ebff,
committed BEFORE any v233 generation). Built 2026-12-11 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v231/v232 completed IV/SR/TE + RS depth over
the ip-under-Loopback classes and named the next frontier: the
last deferred Loopback protocol subtree, ipv6 (11 GO classes).
This tranche supplies IV/SR/TE over those classes; RS is
deferred to v234. This tranche launches NO training, spends $0,
and publishes nothing to Hugging Face — its records land in
later snapshots.

Generator: `gen_corpus_v233.py` (adapted from gen_corpus_v231.py;
disclosed adaptations in CORPUS_V233_PLAN.md §3: scope
Loopback ip → Loopback ipv6, NO_GO set replaced with the 11
Loopback ipv6 entries of gen_corpus_v226.py, class-count
assertions 35/27 → 11/10, part names iv_loopbackip/srte_loopbackip
→ iv_loopbackipv6/srte_loopbackipv6, holdout IP 10.231.0.1 →
10.233.0.1, finalize base-file set extended through v232, RS
deferral v232 → v234, tranche 228 → 230, coverage dir v231cov →
v233cov). The adapted generator was diffed against
gen_corpus_v231.py (normalizing the renamed tokens) before any
generation: the only differences are the intended
version/scope/count changes above (the four adapted verifiers
diffed identically clean, apart from the same token changes).
Residual provenance texts in the finalize/manifest block (scope
description, blocker text, frozen-range ranges) were corrected
by hand before any generation; no labels changed. Two
string-quote slips introduced by that hand correction were caught
by py_compile and fixed before any generation. The class
derivation was re-run pre-generation on 2026-12-11
(derive_v233.py + derive_out.txt in hidden_files/v233probe/):
exactly 11 classes (9 range / 2 enumeration), 10 SR/TE-eligible,
0 PRE_EXCLUDED — matching the v226 probe's ipv6 GO count. All
files passed py_compile before any generation.

Baseline (counted on disk 2026-12-11, manifest accounting):
train 184,991 / dev 11,011 / holdouts 34,727; coverage 75,182 raw
/ 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v233 (generated FIRST)

Generator: `gen_corpus_v233.py holdout`. Reservations:
interface name 24 ONLY, holdout IP 10.233.0.1.

- generated **42**: IV 22 / SR 10 / TE 10
- yangson drops **0**
- prompt-overlap drops **0**
- final **42**: IV 22 / SR 10 / TE 10, split held_out_v233
- independent verification `verify_v233_holdout.py`: **42
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v233.py`, `verify_v233_common.py`,
`verify_v233_holdout.py`, `verify_v233_iv.py` and
`verify_v233_srte.py` were written after the plan commit
01b63ebff and are committed with this batch (same as v20–v232
practice); no v233 generation preceded the plan commit.

## Batch 2 — IV (`iv_loopbackipv6`)

Generator: `gen_corpus_v233.py iv_loopbackipv6`. IV over all 11
ipv6 classes.

- generated **89**; yangson drops **0**; prompt dedupes **0**
- final **89**: splits train 57 / dev 32; verdicts
  invalid 40 / valid 49
- independent verification `verify_v233_iv.py`: **89 checked,
  0 errors** (first run clean); holdout re-verified after the
  IV part landed: **42 checked, 0 errors**

## Batch 3 — SR/TE (`srte_loopbackipv6`)

Generator: `gen_corpus_v233.py srte_loopbackipv6`. SR/TE over
the 10 eligible classes only.

- generated **80**; yangson drops **0**; prompt dedupes **0**
- final **80**: splits train 54 / dev 26; SR 40 / TE 40
- independent verification `verify_v233_srte.py`: **80 checked,
  0 errors** (first run clean)

## Drops summary (whole build)

- yangson drops: **0**
- prompt-collision dedupes: 0
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred to
  v234; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +111 / dev +58; holdout-v233 42
- corpus total after v233: **train 185,102** / dev 11,069 /
  holdouts 34,769
- coverage (strict, v3_coverage.py): before v233 75,182 raw /
  39,775 normalized → after v233 additions **75,189 raw /
  39,775 normalized** (+7 raw / +0 normalized — new concrete
  Loopback/ipv6 leaves under already-covered normalized paths;
  97.6% of the 77,026 goal)
- manifest: `corpus/manifest_v233_addendum.json`
- git freeze check: no v1–v232 corpus file modified by this
  build (all v233 work in new files)
- MILESTONE: with v233 the ipv6-under-Loopback classes have
  full IV/SR/TE depth over the v226 probe map (11 GO classes),
  completing IV/SR/TE over all four deferred Loopback protocol
  subtrees. Next frontier: RS profiles over these classes
  (v234 — 9 range leaves, thin supply, methodology call in the
  v234 plan), then the remaining non-reserved interface list
  types, cross-family compositions, or the held B1 library
  extension. Blockers unchanged (B1, VRF_DEF_MUST, NO_RENDERER);
  reserved pools stay holdout-only; training held, $0 spend.
