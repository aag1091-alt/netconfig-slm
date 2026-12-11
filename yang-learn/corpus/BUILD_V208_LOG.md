# Corpus v208 build log — DEPTH tranche 205 (IV + SR/TE, Virtual-Template/ospfv3 only)

Plan: `yang-learn/CORPUS_V208_PLAN.md` (commit 9f822caba,
committed BEFORE any v208 generation). Built 2026-12-10 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v206 completed the Virtual-Template
interface-native subtrees (IV/SR/TE) and v207 their RS profiles;
the v207 log named the next frontier: the deferred
Virtual-Template protocol subtrees, ospfv3 first. This tranche
takes that subtree — **ospfv3 under Virtual-Template only**
(103 GO classes of the v206 probe), mirroring v198's
ospfv3-under-Tunnel tranche, RS deferred to v209. This tranche
launches NO training, spends $0, and publishes nothing to
Hugging Face — its records land in later snapshots.

Generator: `gen_corpus_v208.py` (adapted from gen_corpus_v206.py;
disclosed adaptations in CORPUS_V208_PLAN.md §3: scope
Virtual-Template interface-native subtrees →
Virtual-Template/ospfv3 only (DEFERRED filter replaced by the
SCOPE_SUBTREE filter, the v198 mechanism), NO_GO set replaced
with the four Virtual-Template ospfv3 entries of
gen_corpus_v206.py, class-count assertions 60/32 → 103/67, part
names iv_virtualtemplate/srte_virtualtemplate →
iv_virtualtemplateospf/srte_virtualtemplateospf, holdout IP
10.206.0.1 → 10.208.0.1, finalize base-file set extended through
v207, RS deferral v207 → v209, tranche 203 → 205, coverage dir
v206cov → v208cov). The adapted generator was diffed against
gen_corpus_v206.py (normalizing the renamed tokens) before any
generation: the only differences are the intended
version/scope/count changes above (the four adapted verifiers
diffed identically clean). No generator bring-up fixes were
needed. The class derivation was re-run pre-generation on
2026-12-10 (derive_v208.py + derive_out.txt in
hidden_files/v208probe/): exactly 103 classes (99 range / 4
enumeration), 67 SR/TE-eligible, 0 PRE_EXCLUDED — matching the
v206 probe's ospfv3 GO count. All files passed py_compile before
any generation.

Baseline (counted on disk 2026-12-10, manifest accounting):
train 173,546 / dev 10,017 / holdouts 31,309; coverage 75,175 raw
/ 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v208 (generated FIRST)

Generator: `gen_corpus_v208.py holdout`. Reservations:
Virtual-Template name 24 only, holdout IP 10.208.0.1.

- generated **340**: IV 206 + SR 67 + TE 67
- yangson drops **8** (all SR/TE: before 2, after 6; dropped,
  never relabeled)
- prompt-overlap drops **0**
- final **332**: IV 206 / SR 63 / TE 63, split held_out_v208
- independent verification `verify_v208_holdout.py`: **332
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v208.py`, `verify_v208_common.py`,
`verify_v208_holdout.py`, `verify_v208_iv.py` and
`verify_v208_srte.py` were written after the plan commit
9f822caba and are committed with this batch (same as v186–v207
practice); no v208 generation preceded the plan commit.

## Batch 2 — IV (`iv_virtualtemplateospf`)

Generator: `gen_corpus_v208.py iv_virtualtemplateospf`. All 103
classes.

- generated **903**; yangson drops **0**; prompt dedupes **0**
- final **903**: splits train 876 / dev 27; verdicts
  invalid 404 / valid 499
- independent verification `verify_v208_iv.py`: **903 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **332 checked, 0 errors**

## Batch 3 — SR/TE (`srte_virtualtemplateospf`)

Generator: `gen_corpus_v208.py srte_virtualtemplateospf`. The 67
eligible classes, 4 variants each.

- generated **536**; yangson drops **32** (before 8, after 24 —
  dropped, never relabeled); prompt dedupes **0**
- final **504**: SR 252 / TE 252; splits train 478 / dev 26
- independent verification `verify_v208_srte.py`: **504
  checked, 0 errors** (first run clean)

## Drops summary (whole build)

- yangson drops: **40** — holdout 8 (SR/TE), IV 0, SR/TE 32;
  every dropped record's intended label was disagreed by
  yangson on its fuller generated state; dropped, never
  relabeled
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred to
  v209; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +1,354 / dev +53; holdout-v208 332
- corpus total after v208: **train 174,900** / dev 10,070 /
  holdouts 31,641
- coverage (strict, v3_coverage.py): before v208 75,175 raw /
  39,775 normalized → after v208 additions **75,175 raw /
  39,775 normalized** (flat by design — every ospfv3-under-
  Virtual-Template leaf was already evidenced by the v5–v21 PM
  breadth; 97.6% of the 77,026 goal)
- manifest: `corpus/manifest_v208_addendum.json`
- git freeze check: no v1–v207 corpus file modified by this
  build (all v208 work in new files)
- MILESTONE: with v208 the ospfv3-under-Virtual-Template subtree
  has IV/SR/TE depth over the v206 probe map (103 GO classes).
  Next frontier: RS profiles over these classes (v209), then
  the remaining deferred Virtual-Template protocol subtrees
  (isis, ip, ipv6 — 63 GO classes), the remaining non-reserved
  interface list types, cross-family compositions, or the held
  B1 library extension. Blockers unchanged (B1, VRF_DEF_MUST,
  NO_RENDERER); reserved pools stay holdout-only; training
  held, $0 spend.
