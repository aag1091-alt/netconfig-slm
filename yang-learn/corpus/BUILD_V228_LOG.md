# Corpus v228 build log — DEPTH tranche 225 (IV + SR/TE, Loopback/ospfv3 only)

Plan: `yang-learn/CORPUS_V228_PLAN.md` (commit 6a3f82f63,
committed BEFORE any v228 generation). Built 2026-12-11 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v226 completed IV/SR/TE depth over the
Loopback interface-native subtrees and v227 their RS profiles;
the v227 log named the next frontier: the deferred Loopback
protocol subtrees (ospfv3 first — 153 GO classes). This tranche
supplies IV/SR/TE over the **ospfv3-under-Loopback** classes
(103 GO classes of the v226 probe), mirroring v218's
ospfv3-under-Vlan tranche; RS over these classes is deferred to
v229. This tranche launches NO training, spends $0, and publishes
nothing to Hugging Face — its records land in later snapshots.

Generator: `gen_corpus_v228.py` (adapted from gen_corpus_v226.py;
disclosed adaptations in CORPUS_V228_PLAN.md §3: scope Loopback
interface-native subtrees → Loopback ospfv3 subtree only
(DEFERRED filter replaced by the SCOPE_SUBTREE filter, the v198
mechanism), NO_GO set replaced with the four Loopback ospfv3
entries of gen_corpus_v226.py, class-count assertions 15/8 →
103/67, part names iv_loopback/srte_loopback →
iv_loopbackospf/srte_loopbackospf, holdout IP 10.226.0.1 →
10.228.0.1, finalize base-file set extended through v227, RS
deferral v227 → v229, tranche 223 → 225, coverage dir
v226cov → v228cov; residual provenance texts — the docstring's
interface-native scope description, the class-table and
finalize blocker texts' deferred-subtree counts, the "341
candidates" stale probe count in the v226 finalize text
(corrected to the v226 probe's actual 201), and the probe
attributions (the probe was v226's, reused as the arbitration
basis) — were corrected in the adaptation, no labels changed).
The adapted generator was diffed against gen_corpus_v226.py
(normalizing the renamed tokens) before any generation: the
only differences are the intended version/scope/count changes
above (the four adapted verifiers diffed identically clean).
The class derivation was re-run pre-generation on 2026-12-11
(derive_v228.py + derive_out.txt in hidden_files/v228probe/):
exactly 103 classes (99 range / 4 enumeration), 67
SR/TE-eligible, 0 PRE_EXCLUDED — matching the v226 probe's
ospfv3 GO count. All files passed py_compile before any
generation.

Baseline (counted on disk 2026-12-11, manifest accounting):
train 182,491 / dev 10,811 / holdouts 34,017; coverage 75,182 raw
/ 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v228 (generated FIRST)

Generator: `gen_corpus_v228.py holdout`. Reservations:
interface name 24 ONLY, holdout IP 10.228.0.1.

- generated **340**: IV 206 / SR 67 / TE 67
- yangson drops **8** (4 SR/TE pairs: after:invalid ×3 pairs,
  before:invalid ×1 pair — the known ospfv3 classes whose
  SR/TE states yangson rejects, cf. the v218/v208/v198 logs;
  dropped, never relabeled)
- prompt-overlap drops **0**
- final **332**: IV 206 / SR 63 / TE 63, split held_out_v228
- independent verification `verify_v228_holdout.py`: **332
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v228.py`, `verify_v228_common.py`,
`verify_v228_holdout.py`, `verify_v228_iv.py` and
`verify_v228_srte.py` were written after the plan commit
6a3f82f63 and are committed with this batch (same as v20–v227
practice); no v228 generation preceded the plan commit.

## Batch 2 — IV (`iv_loopbackospf`)

Generator: `gen_corpus_v228.py iv_loopbackospf`. IV over all 103
ospfv3 classes.

- generated **903**; yangson drops **0**; prompt dedupes **0**
- final **903**: splits train 876 / dev 27; verdicts
  invalid 404 / valid 499
- independent verification `verify_v228_iv.py`: **903 checked,
  0 errors** (first run clean); holdout re-verified after the
  IV part landed: **332 checked, 0 errors**

## Batch 3 — SR/TE (`srte_loopbackospf`)

Generator: `gen_corpus_v228.py srte_loopbackospf`. SR/TE over the
67 eligible classes only.

- generated **536**; yangson drops **32** (after:invalid 24 /
  before:invalid 8 — the known ospfv3 classes whose SR/TE
  states yangson rejects, cf. the v218/v208/v198 logs; dropped,
  never relabeled); prompt dedupes **0**
- final **504**: splits train 478 / dev 26; SR 252 / TE 252
- independent verification `verify_v228_srte.py`: **504 checked,
  0 errors** (first run clean)

## Drops summary (whole build)

- yangson drops: **40** — holdout SR/TE 8 (after 6 / before 2)
  + SR/TE 32 (after 24 / before 8), all the known ospfv3
  classes whose SR/TE before/after states yangson rejects
  (the multi-area-id-cost and related classes of the
  v95/v106/v116/v126/v136/v146/v156/v166/v208/v218 logs);
  IV drops 0. Dropped, never relabeled.
- prompt-collision dedupes: 0
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred to
  v229; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +1,354 / dev +53; holdout-v228 332
- corpus total after v228: **train 183,845** / dev 10,864 /
  holdouts 34,349
- coverage (strict, v3_coverage.py): before v228 75,182 raw /
  39,775 normalized → after v228 additions **75,182 raw /
  39,775 normalized** (flat — every in-scope leaf was already
  evidenced by the v5–v21 PM breadth; 97.6% of the 77,026 goal;
  depth tranches over interface subtrees are flat by design)
- manifest: `corpus/manifest_v228_addendum.json`
- git freeze check: no v1–v227 corpus file modified by this
  build (all v228 work in new files)
- MILESTONE: with v228 the ospfv3-under-Loopback classes have
  IV/SR/TE depth over the v226 probe map (103 GO classes;
  SR/TE depth realized over the classes whose states yangson
  accepts, the rejecting classes' pairs dropped and disclosed
  above). Next frontier: RS profiles over these classes
  (v229), then the deferred Loopback protocol subtrees (isis,
  then ip/ipv6 — 50 GO classes), the remaining non-reserved
  interface list types, cross-family compositions, or the
  held B1 library extension. Blockers unchanged (B1,
  VRF_DEF_MUST, NO_RENDERER); reserved pools stay
  holdout-only; training held, $0 spend.
