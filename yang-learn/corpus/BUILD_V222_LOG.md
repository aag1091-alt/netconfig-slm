# Corpus v222 build log — DEPTH tranche 219 (IV + SR/TE, Vlan/ip only)

Plan: `yang-learn/CORPUS_V222_PLAN.md` (commit e49d8388c,
committed BEFORE any v222 generation). Built 2026-12-11 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v220 completed IV/SR/TE depth over the
isis-under-Vlan classes and v221 their RS profiles; the v221
log named the next frontier: the deferred Vlan protocol
subtrees (ip, then ipv6 — 46 GO classes). This tranche
supplies IV/SR/TE over the **ip-under-Vlan** classes (35 GO
classes of the v216 probe), mirroring v212's
ip-under-Virtual-Template tranche; RS over these classes is
deferred to v223. This tranche launches NO training, spends $0,
and publishes nothing to Hugging Face — its records land in
later snapshots.

Generator: `gen_corpus_v222.py` (adapted from gen_corpus_v220.py;
disclosed adaptations in CORPUS_V222_PLAN.md §3: scope Vlan
isis subtree → Vlan ip subtree only (SCOPE_SUBTREE value),
NO_GO set replaced with the 7 Vlan ip entries of
gen_corpus_v216.py, class-count assertions 42/24 → 35/27, part
names iv_vlanisis/srte_vlanisis → iv_vlanip/srte_vlanip,
holdout IP 10.220.0.1 → 10.222.0.1, finalize base-file set
extended through v221, RS deferral v221 → v223, tranche
217 → 219, coverage dir v220cov → v222cov; two residual
v220-era comment strings the token transform missed — the
class-table and scope comments describing ip/ipv6 as deferred
— were corrected in-place before any generation, no labels
changed). The adapted generator was diffed against
gen_corpus_v220.py (normalizing the renamed tokens) before any
generation: the only differences are the intended
version/scope/count changes above (the four adapted verifiers
diffed identically clean). The class derivation was re-run
pre-generation on 2026-12-11 (derive_v222.py + derive_out.txt
in hidden_files/v222probe/): exactly 35 classes (35 range / 0
enumeration), 27 SR/TE-eligible, 0 PRE_EXCLUDED — matching the
v216 probe's ip GO count. All files passed py_compile before
any generation.

Baseline (counted on disk 2026-12-11, manifest accounting):
train 180,791 / dev 10,566 / holdouts 33,449; coverage 75,175 raw
/ 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v222 (generated FIRST)

Generator: `gen_corpus_v222.py holdout`. Reservations:
interface name 24 ONLY, holdout IP 10.222.0.1.

- generated **124**: IV 70 / SR 27 / TE 27
- yangson drops **0**
- prompt-overlap drops **0**
- final **124**: IV 70 / SR 27 / TE 27, split held_out_v222
- independent verification `verify_v222_holdout.py`: **124
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v222.py`, `verify_v222_common.py`,
`verify_v222_holdout.py`, `verify_v222_iv.py` and
`verify_v222_srte.py` were written after the plan commit
e49d8388c and are committed with this batch (same as v20–v221
practice); no v222 generation preceded the plan commit.

## Batch 2 — IV (`iv_vlanip`)

Generator: `gen_corpus_v222.py iv_vlanip`. IV over all 35
ip classes.

- generated **313**; yangson drops **0**; prompt dedupes **0**
- final **313**: splits train 279 / dev 34; verdicts
  invalid 140 / valid 173
- independent verification `verify_v222_iv.py`: **313 checked,
  0 errors** (first run clean); holdout re-verified after the
  IV part landed: **124 checked, 0 errors**

## Batch 3 — SR/TE (`srte_vlanip`)

Generator: `gen_corpus_v222.py srte_vlanip`. SR/TE over the
27 eligible classes only.

- generated **216**; yangson drops **0**; prompt dedupes **0**
- final **216**: splits train 190 / dev 26; SR 108 / TE 108
- independent verification `verify_v222_srte.py`: **216
  checked, 0 errors** (first run clean)

## Drops summary (whole build)

- yangson drops: **0** across all batches
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred to
  v223; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +469 / dev +60; holdout-v222 124
- corpus total after v222: **train 181,260** / dev 10,626 /
  holdouts 33,573
- coverage (strict, v3_coverage.py): before v222 75,175 raw /
  39,775 normalized → after v222 additions **75,175 raw /
  39,775 normalized** (flat — every in-scope leaf was already
  evidenced by the v5–v21 PM breadth; 97.6% of the 77,026 goal;
  depth tranches over interface subtrees are flat by design)
- manifest: `corpus/manifest_v222_addendum.json`
- git freeze check: no v1–v221 corpus file modified by this
  build (all v222 work in new files)
- MILESTONE: with v222 the ip-under-Vlan subtree has
  IV/SR/TE depth over the v216 probe map (35 GO classes, all
  27 SR/TE-eligible classes realized with 0 yangson drops).
  Next frontier: RS profiles over these classes (v223), then
  the last deferred Vlan protocol subtree (ipv6 — 11 GO
  classes), the remaining non-reserved interface list types,
  cross-family compositions, or the held B1 library
  extension. Blockers unchanged (B1, VRF_DEF_MUST,
  NO_RENDERER); reserved pools stay holdout-only; training
  held, $0 spend.
