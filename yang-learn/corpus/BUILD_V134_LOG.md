# Corpus v134 build log — DEPTH tranche 131 (IV + SR/TE, /native/interface/TwoHundredGigE, interface-native subtrees)

Plan: `yang-learn/CORPUS_V134_PLAN.md` (commit 0e2b3aac, committed
BEFORE any v134 generation). Built 2026-12-07 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v133 completed every protocol subtree deferred in
v124 under FiftyGigabitEthernet; this tranche opens the next
interface list type, TwoHundredGigE, scoped exactly as
v124 scoped FiftyGigabitEthernet (interface-native subtrees
only, RS deferred to v135).

Generator: `gen_corpus_v134.py` (adapted from gen_corpus_v124.py;
disclosed adaptations per plan §3: FiftyGigabitEthernet →
TwoHundredGigE in all paths, part naming 50gi → 200g,
version ids v124 → v134, holdout IP 10.124.0.1 → 10.134.0.1,
tranche 121 → 131, class-count assertions 113/77 → 111/75, the
cts NO_GO entry removed (not a TwoHundredGigE candidate at all),
finalize base-file set extended with the v124–v133 additions,
NO-GO comment and blocker text updated with the v134 probe
numbers). The adapted generator was diffed against
gen_corpus_v124.py (normalizing the renamed tokens) before any
generation: the only differences are the intended
version/list-type/count changes above. The class derivation was
run pre-generation as a confirmation count on 2026-12-07:
exactly 111 classes (84 range / 27 enumeration), 75
SR/TE-eligible — matching the v134 probe and plan §1; the
generator asserts 111 / 75, and its NO_GO set matches the probe
NO-GO set exactly (61 classes, empty diff both ways). All files
passed py_compile before any generation.

Baseline (counted on disk 2026-12-07, manifest accounting):
train 136,410 / dev 7,107 / holdouts 20,305; coverage 75,134 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — holdout-v134 (generated FIRST)

Generator: `gen_corpus_v134.py holdout`. Reservations: interface
name 1/0/24 + holdout IP 10.134.0.1 only.

- generated **372**: IV 222 + SR 75 + TE 75
- yangson drops **0**; prompt-overlap drops **0**
- final **372**: IV 222 / SR 75 / TE 75, split held_out_v134 —
  the v124 holdout shape (380) minus the two cts classes absent
  under TwoHundredGigE (IV −4, SR/TE −2 each)
- independent verification `verify_v134_holdout.py`: **372
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v134.py`, `verify_v134_holdout.py`,
`verify_v134_iv.py`, `verify_v134_srte.py` and
`verify_v134_common.py` were written after the plan commit
0e2b3aac and are committed with this batch (same as v124
practice); no v134 generation preceded the plan commit.

## Batch 2 — IV (`iv_200g`)

Generator: `gen_corpus_v134.py iv_200g`. All 111 classes.

- generated **889**; yangson drops **0**; prompt dedupes **0**
- final **889**: valid 499 / invalid 390; splits train 862 /
  dev 27 (the v124 IV shape, 907, minus the 18 records of the
  two cts classes absent under TwoHundredGigE)
- independent verification `verify_v134_iv.py`: **889 checked,
  0 errors** (first run clean); holdout re-verified in the
  finalize cross-checks below

## Batch 3 — SR/TE (`srte_200g`)

Generator: `gen_corpus_v134.py srte_200g`. The 75 eligible
classes only.

- generated **600**; yangson drops **0**; prompt dedupes **10**
  (cross-variant prompt collisions of the established kind —
  identical scenario prompts generated from different variant
  pairs; dropped, never relabeled — the same count as v124)
- final **590**: SR 295 / TE 295; splits train 564 / dev 26
- independent verification `verify_v134_srte.py` (incl.
  independent apply-check): **590 checked, 0 errors** (first
  run clean)

## Drops summary (whole build)

- yangson drops: **0** across all batches
- prompt-collision dedupes: **10** (all in SR/TE, above)
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred to
  v135; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize (2026-12-07)

`gen_corpus_v134.py finalize` assembled the IV part (889) and
the SR/TE part (590) into `train_v134_additions.jsonl`
(**1,426**) and `dev_v134_additions.jsonl` (**53**) and wrote
`manifest_v134_addendum.json`. By family: train = IV 862 /
SR 282 / TE 282; dev = IV 27 / SR 13 / TE 13.

Strict coverage (v3_coverage.py accounting, file set = v133 set
+ v134 train/dev additions): **75,134 raw / 39,775 normalized**
(of 154,052 / 68,248 eligible; 75,134 raw = 97.5% of the
77,026-path 50% goal) — **flat vs v133**, as expected for this
depth tranche: every TwoHundredGigE interface-native leaf was
already direct-evidenced by the v5–v21 PM breadth records (the
before/after coverage files both already carry the
TwoHundredGigE paths); the tranche is depth, not breadth.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v134 (gated in-generator; independently verified by
verify_v134_holdout.py / verify_v134_iv.py / verify_v134_srte.py,
all 0 errors). Git freeze check: the v134 commits (plan
0e2b3aac, batches 841d34df / c9b0eb3c / dc8b0757 and this
finalize) touch only v134 files — no v1–v133 corpus file,
generator, or the scoped library was modified.

Corpus totals after v134: **train 136,410 + 1,426 = 137,836**;
dev 7,107 + 53 = 7,160; holdouts 20,305 + 372 = 20,677.

MILESTONE: with v134 the TwoHundredGigE interface-native
subtrees have IV/SR/TE depth (111 classes; SR/TE over the 75
eligible classes — the FiftyGigabitEthernet native set minus
the two cts classes, which do not exist under TwoHundredGigE).
Next frontiers: RS profiles over these classes (v135), the
deferred protocol-under-TwoHundredGigE subtrees (ospfv3
first), the remaining interface list types, cross-family
compositions tranche 2+, or the held B1 library extension.
Blockers unchanged (B1, VRF_DEF_MUST, NO_RENDERER); reserved
pools stay holdout-only; training held, $0 spend.
