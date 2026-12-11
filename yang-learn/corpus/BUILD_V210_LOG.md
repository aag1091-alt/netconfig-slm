# Corpus v210 build log — DEPTH tranche 207 (IV + SR/TE, Virtual-Template/isis only)

Plan: `yang-learn/CORPUS_V210_PLAN.md` (commit b96c18a03,
committed BEFORE any v210 generation). Built 2026-12-10 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v206 completed the Virtual-Template
interface-native subtrees (IV/SR/TE) and v207 their RS profiles;
v208 took the first deferred protocol subtree (ospfv3) and v209
its RS profiles. This tranche takes the second deferred subtree —
**isis under Virtual-Template only** (42 GO classes of the v206
probe), mirroring v200's isis-under-Tunnel tranche, RS deferred
to v211. This tranche launches NO training, spends $0, and
publishes nothing to Hugging Face — its records land in later
snapshots.

Generator: `gen_corpus_v210.py` (adapted from gen_corpus_v208.py;
disclosed adaptations in CORPUS_V210_PLAN.md §3: scope subtree
ospfv3 → isis, version v208 → v210 throughout, NO_GO set replaced
with the 17 Virtual-Template isis entries of gen_corpus_v206.py,
class-count assertions 103/67 → 42/24, part names
iv_virtualtemplateospf/srte_virtualtemplateospf →
iv_virtualtemplateisis/srte_virtualtemplateisis, holdout IP
10.208.0.1 → 10.210.0.1, finalize base-file set extended through
v209, RS deferral v209 → v211, tranche 205 → 207, coverage dir
v208cov → v210cov). The adapted generator was diffed against
gen_corpus_v208.py (normalizing the renamed tokens) before any
generation: the only differences are the intended
version/scope/count changes above. No generator bring-up fixes
were needed. The class derivation was re-run pre-generation on
2026-12-10 (derive_v210.py + derive_out.txt in
hidden_files/v210probe/): exactly 42 classes (24 range / 18
enumeration), 24 SR/TE-eligible, 0 PRE_EXCLUDED — matching the
v206 probe's isis GO count. All files passed py_compile before
any generation.

Baseline (counted on disk 2026-12-10, manifest accounting):
train 175,235 / dev 10,095 / holdouts 31,761; coverage 75,175 raw
/ 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v210 (generated FIRST)

Generator: `gen_corpus_v210.py holdout`. Reservations:
Virtual-Template name 24 only, holdout IP 10.210.0.1.

- generated **132**: IV 84 + SR 24 + TE 24
- yangson drops **0**
- prompt-overlap drops **0**
- final **132**: IV 84 / SR 24 / TE 24, split held_out_v210
- independent verification `verify_v210_holdout.py`: **132
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v210.py`, `verify_v210_common.py`,
`verify_v210_holdout.py`, `verify_v210_iv.py` and
`verify_v210_srte.py` were written after the plan commit
b96c18a03 and are committed with this batch (same as v186–v209
practice); no v210 generation preceded the plan commit.

## Batch 2 — IV (`iv_virtualtemplateisis`)

Generator: `gen_corpus_v210.py iv_virtualtemplateisis`. All 42
classes.

- generated **289**; yangson drops **0**; prompt dedupes **0**
- final **289**: splits train 263 / dev 26; verdicts
  invalid 132 / valid 157
- independent verification `verify_v210_iv.py`: **289 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **132 checked, 0 errors**

## Batch 3 — SR/TE (`srte_virtualtemplateisis`)

Generator: `gen_corpus_v210.py srte_virtualtemplateisis`. The 24
eligible classes only.

- generated **192**; yangson drops **0**; prompt dedupes **2**
- final **190**: SR 95 / TE 95; splits train 164 / dev 26
- independent verification `verify_v210_srte.py`: **190 checked,
  0 errors** (first run clean)

## Drops summary (whole build)

- yangson drops: 0 across all batches
- prompt-collision dedupes: 2 (both SR/TE batch 3)
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred to
  v211; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +427 / dev +52; holdout-v210 132
- corpus total after v210: **train 175,662** / dev 10,147 /
  holdouts 31,893
- coverage (strict, v3_coverage.py): before v210 75,175 raw /
  39,775 normalized → after v210 additions **75,175 raw /
  39,775 normalized** (flat by design — every IV/SR/TE
  rule-target leaf was already evidenced; 97.6% of the 77,026 goal)
- manifest: `corpus/manifest_v210_addendum.json`
- git freeze check: no v1–v209 corpus file modified by this
  build (all v210 work in new files)
- MILESTONE: with v210 the isis-under-Virtual-Template subtree
  has IV/SR/TE depth over the v206 probe map. Next frontier: RS
  profiles over these classes (v211), then the remaining deferred
  Virtual-Template protocol subtrees (ip 18, ipv6 3 GO classes),
  the remaining non-reserved interface list types, cross-family
  compositions, or the held B1 library extension. Blockers
  unchanged (B1, VRF_DEF_MUST, NO_RENDERER); reserved pools stay
  holdout-only; training held, $0 spend.
