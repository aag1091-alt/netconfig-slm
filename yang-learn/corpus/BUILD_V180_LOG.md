# Corpus v180 build log — DEPTH tranche 177 (IV + SR/TE, Dialer/ospfv3)

Plan: `yang-learn/CORPUS_V180_PLAN.md` (commit 478a506d8, committed
BEFORE any v180 generation). Built 2026-12-09 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v178 completed the Dialer interface-native subtrees
(6 GO classes, IV only) and v179 their RS profiles; this tranche
takes the FIRST of the protocol subtrees v178 deferred —
**ospfv3 under Dialer** (103 GO classes in the v178 probe
supply), mirroring v166's ospfv3-under-AppGigabitEthernet
tranche with the list type changed (integer interface key).
RS profiles over these classes are deferred to v181. This
tranche launches NO training, spends $0, and publishes nothing
to Hugging Face — its records land in later snapshots.

Generator: `gen_corpus_v180.py` (adapted from gen_corpus_v178.py;
disclosed adaptations in CORPUS_V180_PLAN.md §3: scope
interface-native subtrees → ospfv3 subtree only
(SCOPE_SUBTREE = "ospfv3", DEFERRED_SUBTREES filter replaced by
the scope filter, the v166 mechanism), class-count assertions
6/0 → 103/67, part names iv_dialer/srte_dialer →
iv_dialerospf/srte_dialerospf, holdout IP 10.178.0.1 →
10.180.0.1, finalize base-file set extended with the
v178–v179 additions, RS deferral v179 → v181, tranche
175 → 177). The adapted generator was diffed against
gen_corpus_v178.py (normalizing the renamed tokens) before any
generation: the only differences are the intended
version/scope/count changes above. The class derivation was
run pre-generation as a confirmation count on 2026-12-09
(in-memory derivation from the transformed v178 generator;
derive_v180.py + derive_out.txt in hidden_files/v180probe/):
exactly 103 classes (99 range / 4 enumeration), 67
SR/TE-eligible, 0 PRE_EXCLUDED — identical counts to the
v156/v166 Ethernet-family ospfv3 sets. No generator bring-up
fixes were needed; all files passed py_compile before any
generation.

Baseline (counted on disk 2026-12-09, manifest accounting):
train 160,071 / dev 8,889 / holdouts 27,289; coverage 75,154 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — holdout-v180 (generated FIRST)

Generator: `gen_corpus_v180.py holdout`. Reservations:
Dialer name 24 only, holdout IP 10.180.0.1.

- generated **340**: IV 206 + SR 67 + TE 67
- yangson drops **8** (SR/TE only: 4 scenario pairs whose
  before/after states yangson rejected — the multi-area-id-cost
  leaf-omitted-state class of disagreement documented since
  v95, identical to the v156/v166 ospfv3 holdout drops;
  dropped, never relabeled); prompt-overlap drops **0**
- final **332**: IV 206 / SR 63 / TE 63, split held_out_v180
- independent verification `verify_v180_holdout.py`: **332
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v180.py`, `verify_v180_holdout.py`,
`verify_v180_iv.py`, `verify_v180_srte.py` and
`verify_v180_common.py` were written after the plan commit
478a506d8 and are committed with this batch (same as v20–v179
practice); no v180 generation preceded the plan commit.

## Batch 2 — IV (`iv_dialerospf`)

Generator: `gen_corpus_v180.py iv_dialerospf`. All 103 classes.

- generated **903**; yangson drops **0**; prompt dedupes **0**
- final **903**: splits train 876 / dev 27; verdicts invalid
  404 / valid 499
- independent verification `verify_v180_iv.py`: **903 checked,
  0 errors** (first run clean)

## Batch 3 — SR/TE (`srte_dialerospf`)

Generator: `gen_corpus_v180.py srte_dialerospf`. The 67 eligible
classes only.

- generated **536**; yangson drops **32** (after 24 / before 8 —
  the multi-area-id-cost classes whose leaf-omitted SR/TE
  states yangson rejects, the v95-documented behaviour,
  identical to v156/v166; dropped, never relabeled); prompt
  dedupes **0**
- final **504**: SR 252 / TE 252; splits train 478 / dev 26
- independent verification `verify_v180_srte.py`: **504
  checked, 0 errors** (first run clean); holdout re-verified
  after the train parts landed: **332 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: 40 (holdout SR/TE 8, train SR/TE 32; IV 0)
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred to
  v181 (the v178→v179 pattern); PM breadth exhausted at v21;
  PV NO_RENDERER

## Finalize

- additions: train +1,354 / dev +53; holdout-v180 332
- corpus total after v180: **train 161,425** / dev 8,942 /
  holdouts 27,621
- coverage (strict, v3_coverage.py): before v180 75,154 raw /
  39,775 normalized → after v180 additions **75,154 raw /
  39,775 normalized** (flat by design — every ospfv3-under-Dialer
  rule-target leaf was already evidenced by the v5–v21 PM
  breadth; depth, not breadth; 97.5% of the 77,026 goal)
- manifest: `corpus/manifest_v180_addendum.json`
- git freeze check: no v1–v179 corpus file modified by this
  build (all v180 work in new files)
- MILESTONE: with v180 the ospfv3-under-Dialer subtree has
  IV/SR/TE depth over the v178 probe map (103 GO classes, 67
  SR/TE-eligible; batch counts identical in shape to the
  v156/v166 Ethernet ospfv3 tranches). Next frontier: RS
  profiles over the ospfv3 range classes (v181), then the
  remaining deferred Dialer protocol subtrees (ip, then ipv6 —
  28 GO classes) and the remaining non-reserved interface list
  types. Blockers unchanged (B1, VRF_DEF_MUST, NO_RENDERER);
  reserved pools stay holdout-only; training held, $0 spend.
