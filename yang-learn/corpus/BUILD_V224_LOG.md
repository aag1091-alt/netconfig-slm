# Corpus v224 build log — DEPTH tranche 221 (IV + SR/TE, Vlan/ipv6 only)

Plan: `yang-learn/CORPUS_V224_PLAN.md` (commit c32535e15,
committed BEFORE any v224 generation). Built 2026-12-11 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v222 completed IV/SR/TE depth over the
ip-under-Vlan classes and v223 their RS profiles; the v223
log named the next frontier: the last deferred Vlan protocol
subtree (ipv6 — 11 GO classes). This tranche supplies IV/SR/TE
over the **ipv6-under-Vlan** classes (11 GO classes of the v216
probe), mirroring v214's ipv6-under-Virtual-Template tranche;
RS over these classes is deferred to v225. This tranche launches
NO training, spends $0, and publishes nothing to Hugging Face —
its records land in later snapshots.

Generator: `gen_corpus_v224.py` (adapted from gen_corpus_v222.py;
disclosed adaptations in CORPUS_V224_PLAN.md §3: scope Vlan
ip subtree → Vlan ipv6 subtree only (SCOPE_SUBTREE value),
NO_GO set replaced with the 11 Vlan ipv6 entries of
gen_corpus_v216.py, class-count assertions 35/27 → 11/10, part
names iv_vlanip/srte_vlanip → iv_vlanipv6/srte_vlanipv6,
holdout IP 10.222.0.1 → 10.224.0.1, finalize base-file set
extended through v223, RS deferral v223 → v225, tranche
219 → 221, coverage dir v222cov → v224cov). The adapted
generator was diffed against gen_corpus_v222.py (normalizing
the renamed tokens) before any generation: the only differences
are the intended version/scope/count changes above (the four
adapted verifiers diffed identically clean). The class
derivation was re-run pre-generation on 2026-12-11
(derive_v224.py + derive_out.txt in hidden_files/v224probe/):
exactly 11 classes (9 range / 2 enumeration), 10
SR/TE-eligible, 0 PRE_EXCLUDED — matching the v216 probe's
ipv6 GO count. All files passed py_compile before any
generation.

Baseline (counted on disk 2026-12-11, manifest accounting):
train 181,595 / dev 10,651 / holdouts 33,693; coverage 75,175 raw
/ 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v224 (generated FIRST)

Generator: `gen_corpus_v224.py holdout`. Reservations:
interface name 24 ONLY, holdout IP 10.224.0.1.

- generated **42**: IV 22 / SR 10 / TE 10
- yangson drops **0**
- prompt-overlap drops **0**
- final **42**: IV 22 / SR 10 / TE 10, split held_out_v224
- independent verification `verify_v224_holdout.py`: **42
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v224.py`, `verify_v224_common.py`,
`verify_v224_holdout.py`, `verify_v224_iv.py` and
`verify_v224_srte.py` were written after the plan commit
c32535e15 and are committed with this batch (same as v20–v223
practice); no v224 generation preceded the plan commit.

## Batch 2 — IV (`iv_vlanipv6`)

Generator: `gen_corpus_v224.py iv_vlanipv6`. IV over all 11
ipv6 classes.

- generated **89**; yangson drops **0**; prompt dedupes **0**
- final **89**: splits train 63 / dev 26; verdicts
  invalid 40 / valid 49
- independent verification `verify_v224_iv.py`: **89 checked,
  0 errors** (first run clean); holdout re-verified after the
  IV part landed: **42 checked, 0 errors**

## Batch 3 — SR/TE (`srte_vlanipv6`)

Generator: `gen_corpus_v224.py srte_vlanipv6`. SR/TE over the
10 eligible classes only.

- generated **80**; yangson drops **0**; prompt dedupes **0**
- final **80**: splits train 54 / dev 26; SR 40 / TE 40
- independent verification `verify_v224_srte.py`: **80
  checked, 0 errors** (first run clean)

## Drops summary (whole build)

- yangson drops: **0** across all batches
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred to
  v225; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +117 / dev +52; holdout-v224 42
- corpus total after v224: **train 181,712** / dev 10,703 /
  holdouts 33,735
- coverage (strict, v3_coverage.py): before v224 75,175 raw /
  39,775 normalized → after v224 additions **75,182 raw /
  39,775 normalized** (+7 raw / flat normalized — 7 concrete
  ipv6-under-Vlan paths first directly evidenced here, under
  normalized paths already covered; 97.6% of the 77,026 goal)
- manifest: `corpus/manifest_v224_addendum.json`
- git freeze check: no v1–v223 corpus file modified by this
  build (all v224 work in new files)
- MILESTONE: with v224 the ipv6-under-Vlan subtree has
  IV/SR/TE depth over the v216 probe map (11 GO classes, all
  10 SR/TE-eligible classes realized with 0 yangson drops).
  Next frontier: RS profiles over these classes (v225) — with
  v225 the Vlan map is complete — then the remaining
  non-reserved interface list types, cross-family
  compositions, or the held B1 library extension. Blockers
  unchanged (B1, VRF_DEF_MUST, NO_RENDERER); reserved pools
  stay holdout-only; training held, $0 spend.
