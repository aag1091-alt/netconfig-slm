# Corpus v124 build log — DEPTH tranche 121 (IV + SR/TE, /native/interface/FiftyGigabitEthernet, interface-native subtrees)

Plan: `yang-learn/CORPUS_V124_PLAN.md` (commit 60523a95, committed
BEFORE any v124 generation). Built 2026-12-07 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v123 completed every protocol subtree deferred in
v114 under FortyGigabitEthernet; this tranche opens the next
interface list type, FiftyGigabitEthernet, scoped exactly as
v114 scoped FortyGigabitEthernet (interface-native subtrees
only, RS deferred to v125).

Generator: `gen_corpus_v124.py` (adapted from gen_corpus_v114.py;
disclosed adaptations per plan §3: FortyGigabitEthernet →
FiftyGigabitEthernet in all paths, part naming fgi → 50gi,
version ids v114 → v124, holdout IP 10.114.0.1 → 10.124.0.1,
tranche 111 → 121, class-count assertions 112/76 → 113/77, the
one surplus NO_GO entry ipv6/ospf/process/id removed (its
FiftyGigabitEthernet counterpart arbitrated GO in the v124
probe; deferred subtree, no effect on this tranche), finalize
base-file set extended with the v114–v123 additions, NO-GO
comment and blocker text updated with the v124 probe numbers).
The adapted generator was diffed against gen_corpus_v114.py
(normalizing the renamed tokens) before any generation: the
only differences are the intended version/list-type/count
changes. The class derivation was run pre-generation as a
confirmation count on 2026-12-07: exactly 113 classes
(86 range / 27 enumeration), 77 SR/TE-eligible — matching the
v124 probe and plan §1; the generator asserts 113 / 77. All
files passed py_compile before any generation.

Baseline (counted on disk 2026-12-07, manifest accounting):
train 130,899 / dev 6,710 / holdouts 18,693; coverage 75,132 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — holdout-v124 (generated FIRST)

Generator: `gen_corpus_v124.py holdout`. Reservations: interface
name 1/0/24 + holdout IP 10.124.0.1 only.

- generated **380**: IV 226 + SR 77 + TE 77
- yangson drops **0**; prompt-overlap drops **0**
- final **380**: IV 226 / SR 77 / TE 77, split held_out_v124 —
  the v114 holdout shape (376) plus the one extra interface-native
  class (IV +2, SR/TE +1 each)
- independent verification `verify_v124_holdout.py`: **380
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v124.py`, `verify_v124_holdout.py`,
`verify_v124_iv.py`, `verify_v124_srte.py` and
`verify_v124_common.py` were written after the plan commit
60523a95 and are committed with this batch (same as v114
practice); no v124 generation preceded the plan commit.

## Batch 2 — IV (`iv_50gi`)

Generator: `gen_corpus_v124.py iv_50gi`. All 113 classes.

- generated **907**; yangson drops **0**; prompt dedupes **0**
- final **907**: valid 509 / invalid 398; splits train 880 /
  dev 27 (the v114 IV shape, 898, plus the 9 records of the one
  extra interface-native class, cts/role-based/sgt-map/sgt)
- independent verification `verify_v124_iv.py`: **907 checked,
  0 errors** (first run clean); holdout re-verified in the
  finalize cross-checks below

## Batch 3 — SR/TE (`srte_50gi`)

Generator: `gen_corpus_v124.py srte_50gi`. The 77 eligible
classes only.

- generated **616**; yangson drops **0**; prompt dedupes **10**
  (cross-variant prompt collisions of the established kind —
  identical scenario prompts generated from different variant
  pairs; dropped, never relabeled — the same count as v114)
- final **606**: SR 303 / TE 303; splits train 580 / dev 26
- independent verification `verify_v124_srte.py` (incl.
  independent apply-check): **606 checked, 0 errors** (first
  run clean)

## Drops summary (whole build)

- yangson drops: **0** across all batches
- prompt-collision dedupes: **10** (all in SR/TE, above)
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred to
  v125; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize (2026-12-07)

`gen_corpus_v124.py finalize` assembled the IV part (907) and
the SR/TE part (606) into `train_v124_additions.jsonl`
(**1,460**) and `dev_v124_additions.jsonl` (**53**) and wrote
`manifest_v124_addendum.json`. By family: train = IV 880 /
SR 290 / TE 290; dev = IV 27 / SR 13 / TE 13.

Strict coverage (v3_coverage.py accounting, file set = v123 set
+ v124 train/dev additions): **75,134 raw / 39,775 normalized**
(of 154,052 / 68,248 eligible; 75,134 raw = 97.5% of the
77,026-path 50% goal) — **+2 raw / flat normalized vs v123**:
two concrete FiftyGigabitEthernet switchport-config leaf paths
(port-security max-addresses, private-vlan association
primary-range) are direct-evidenced for the first time by these
IV/SR/TE records, under normalized paths already covered; the
tranche is otherwise depth, not breadth.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v124 (gated in-generator; independently verified by
verify_v124_holdout.py / verify_v124_iv.py / verify_v124_srte.py,
all 0 errors). Git freeze check: the v124 commits (plan
60523a95, batches 22284dfe / 471663a2 / e24181e4 and this
finalize) touch only v124 files — no v1–v123 corpus file,
generator, or the scoped library was modified.

Corpus totals after v124: **train 130,899 + 1,460 = 132,359**;
dev 6,710 + 53 = 6,763; holdouts 18,693 + 380 = 19,073.

MILESTONE: with v124 the FiftyGigabitEthernet interface-native
subtrees have IV/SR/TE depth (113 classes; SR/TE over the 77
eligible classes, mirroring v93's GigabitEthernet shape — the
FiftyGig slice is the first interface list type since
GigabitEthernet to carry the full 113-class native set,
including cts/role-based/sgt-map/sgt). Next frontiers: RS
profiles over these classes (v125), the deferred
protocol-under-FiftyGig subtrees (ospfv3 first), the remaining
interface list types, cross-family compositions tranche 2+, or
the held B1 library extension. Blockers unchanged (B1,
VRF_DEF_MUST, NO_RENDERER); reserved pools stay holdout-only;
training held, $0 spend.
