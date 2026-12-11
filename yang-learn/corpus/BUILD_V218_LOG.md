# Corpus v218 build log — DEPTH tranche 215 (IV + SR/TE, Vlan/ospfv3 only)

Plan: `yang-learn/CORPUS_V218_PLAN.md` (commit 940ca12f9,
committed BEFORE any v218 generation). Built 2026-12-11 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v216 completed IV/SR/TE depth over the
Vlan interface-native subtrees and v217 their RS profiles; the
v217 log named the next frontier: the deferred Vlan protocol
subtrees (ospfv3 first — 191 GO classes). This tranche supplies
IV/SR/TE over the **ospfv3-under-Vlan** classes (103 GO classes
of the v216 probe), mirroring v208's ospfv3-under-Virtual-Template
tranche; RS over these classes is deferred to v219. This tranche
launches NO training, spends $0, and publishes nothing to Hugging
Face — its records land in later snapshots.

Generator: `gen_corpus_v218.py` (adapted from gen_corpus_v216.py;
disclosed adaptations in CORPUS_V218_PLAN.md §3: scope Vlan
interface-native subtrees → Vlan ospfv3 subtree only (DEFERRED
filter replaced by the SCOPE_SUBTREE filter, the v208 mechanism),
NO_GO set replaced with the four Vlan ospfv3 entries of
gen_corpus_v216.py, class-count assertions 94/59 → 103/67, part
names iv_vlan/srte_vlan → iv_vlanospf/srte_vlanospf, holdout IP
10.216.0.1 → 10.218.0.1, finalize base-file set extended through
v217, RS deferral v217 → v219, tranche 213 → 215, coverage dir
v216cov → v218cov; residual provenance texts — the docstring's
interface-native scope description, the class-table and
finalize blocker texts' deferred-subtree counts, and the
"v218 fresh probe" attributions (the probe was v216's, reused as
the arbitration basis) — were corrected in-place before any
generation, no labels changed). The adapted generator was
diffed against gen_corpus_v216.py (normalizing the renamed
tokens) before any generation: the only differences are the
intended version/scope/count changes above (the four adapted
verifiers diffed identically clean). The class derivation was
re-run pre-generation on 2026-12-11
(derive_v218.py + derive_out.txt in hidden_files/v218probe/):
exactly 103 classes (99 range / 4 enumeration), 67
SR/TE-eligible, 0 PRE_EXCLUDED — matching the v216 probe's
ospfv3 GO count. All files passed py_compile before any
generation.

Baseline (counted on disk 2026-12-11, manifest accounting):
train 178,357 / dev 10,400 / holdouts 32,747; coverage 75,175 raw
/ 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v218 (generated FIRST)

Generator: `gen_corpus_v218.py holdout`. Reservations:
interface name 24 ONLY, holdout IP 10.218.0.1.

- generated **340**: IV 206 / SR 67 / TE 67
- yangson drops **8** (4 SR/TE pairs: after:invalid ×3 pairs,
  before:invalid ×1 pair — the known ospfv3 classes whose
  SR/TE states yangson rejects, cf. the v208/v198 logs;
  dropped, never relabeled)
- prompt-overlap drops **0**
- final **332**: IV 206 / SR 63 / TE 63, split held_out_v218
- independent verification `verify_v218_holdout.py`: **332
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v218.py`, `verify_v218_common.py`,
`verify_v218_holdout.py`, `verify_v218_iv.py` and
`verify_v218_srte.py` were written after the plan commit
940ca12f9 and are committed with this batch (same as v20–v217
practice); no v218 generation preceded the plan commit.

## Batch 2 — IV (`iv_vlanospf`)

Generator: `gen_corpus_v218.py iv_vlanospf`. IV over all 103
ospfv3 classes.

- generated **903**; yangson drops **0**; prompt dedupes **0**
- final **903**: splits train 873 / dev 30; verdicts
  invalid 404 / valid 499
- independent verification `verify_v218_iv.py`: **903 checked,
  0 errors** (first run clean); holdout re-verified after the
  IV part landed: **332 checked, 0 errors**

## Batch 3 — SR/TE (`srte_vlanospf`)

Generator: `gen_corpus_v218.py srte_vlanospf`. SR/TE over the
67 eligible classes only.

- generated **536**; yangson drops **32** (after:invalid 24 /
  before:invalid 8 — the known ospfv3 classes whose SR/TE
  states yangson rejects, cf. the v208/v198 logs; dropped,
  never relabeled); prompt dedupes **0**
- final **504**: splits train 478 / dev 26; SR 252 / TE 252
- independent verification `verify_v218_srte.py`: **504
  checked, 0 errors** (first run clean)

## Drops summary (whole build)

- yangson drops: **40** — holdout SR/TE 8 (after 6 / before 2)
  + SR/TE 32 (after 24 / before 8), all the known ospfv3
  classes whose SR/TE before/after states yangson rejects
  (the multi-area-id-cost and related classes of the
  v95/v106/v116/v126/v136/v146/v156/v166/v208 logs);
  IV drops 0. Dropped, never relabeled.
- prompt-collision dedupes: 0
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred to
  v219; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +1,351 / dev +56; holdout-v218 332
- corpus total after v218: **train 179,708** / dev 10,456 /
  holdouts 33,079
- coverage (strict, v3_coverage.py): before v218 75,175 raw /
  39,775 normalized → after v218 additions **75,175 raw /
  39,775 normalized** (flat — every in-scope leaf was already
  evidenced by the v5–v21 PM breadth; 97.6% of the 77,026 goal;
  depth tranches over interface subtrees are flat by design)
- manifest: `corpus/manifest_v218_addendum.json`
- git freeze check: no v1–v217 corpus file modified by this
  build (all v218 work in new files)
- MILESTONE: with v218 the ospfv3-under-Vlan classes have
  IV/SR/TE depth over the v216 probe map (103 GO classes;
  SR/TE depth realized over the classes whose states yangson
  accepts, the rejecting classes' pairs dropped and disclosed
  above). Next frontier: RS profiles over these classes
  (v219), then the deferred Vlan protocol subtrees (isis,
  then ip/ipv6 — 88 GO classes), the remaining non-reserved
  interface list types, cross-family compositions, or the
  held B1 library extension. Blockers unchanged (B1,
  VRF_DEF_MUST, NO_RENDERER); reserved pools stay
  holdout-only; training held, $0 spend.
