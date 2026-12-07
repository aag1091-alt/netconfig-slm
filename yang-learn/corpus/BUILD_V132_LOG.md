# Corpus v132 build log — DEPTH tranche 129 (IV + SR/TE, ipv6-under-FiftyGigabitEthernet only)

Plan: `yang-learn/CORPUS_V132_PLAN.md` (commit da6a38cd, committed
BEFORE any v132 generation). Built 2026-12-07 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v124 deferred the protocol-under-FiftyGigabitEthernet
subtrees; ospfv3 landed in v126/v127, isis in v128/v129, ip in
v130/v131; this tranche takes the fourth and last deferred
subtree, ipv6. RS is deferred to v133 (the v130→v131 pattern).

Generator: `gen_corpus_v132.py` (adapted from gen_corpus_v130.py;
disclosed adaptations in CORPUS_V132_PLAN.md §3:
SCOPE_SUBTREE ip → ipv6, v130 → v132, tranche 127 → 129, holdout IP
10.130.0.1 → 10.132.0.1, frozen range v1–v129 → v1–v131, RS
deferral v131 → v133, finalize base-file set extended with the
v130–v131 additions, part names iv_50ip/srte_50ip →
iv_50ipv6/srte_50ipv6, id prefixes vc_130/scen130 → vc_132/scen132,
assertions 35 classes / 27 SR-TE-eligible → 12 classes /
11 SR-TE-eligible). The NO_GO set is carried unchanged from
gen_corpus_v130.py (the v124 probe's 62-class
FiftyGigabitEthernet set). The adapted generator was diffed
against gen_corpus_v130.py (normalizing the renamed tokens)
before any generation: the only differences are the intended
version/scope/count changes above. The class derivation was run
pre-generation as a confirmation count on 2026-12-07: exactly 12
classes (10 range / 2 enumeration), 11 SR/TE-eligible,
0 PRE_EXCLUDED — matching the v124 probe (the v122
FortyGigabitEthernet set plus the GO ospf/process/instance
class); the generator asserts 12 / 11.

Baseline (counted on disk 2026-12-07, manifest accounting):
train 135,942 / dev 7,029 / holdouts 20,139; coverage 75,134 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — holdout-v132 (generated FIRST)

Generator: `gen_corpus_v132.py holdout`. Reservations: interface
name 1/0/24 + holdout IP 10.132.0.1 only.

- generated **46**: IV 24 + SR 11 + TE 11
- yangson drops **0**; prompt-overlap drops **0**
- final **46**: IV 24 / SR 11 / TE 11, split held_out_v132 —
  the v122 holdout shape (42) plus the one extra GO class
  (12 vs 11 classes, 11 vs 10 SR/TE-eligible)
- independent verification `verify_v132_holdout.py`: **46
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v132.py`, `verify_v132_holdout.py`,
`verify_v132_iv.py`, `verify_v132_srte.py` and
`verify_v132_common.py` were written after the plan commit
da6a38cd and are committed with this batch (same as v20–v131
practice); no v132 generation preceded the plan commit.

## Batch 2 — IV (`iv_50ipv6`)

Generator: `gen_corpus_v132.py iv_50ipv6`. All 12 classes.

- generated **98**; yangson drops **0**; prompt dedupes **0**
- final **98**: valid 54 / invalid 44; splits train 71 / dev 27
  (dev quota 26 assigned by whole scenario groups, the v4
  assign_splits behaviour — v122's 11-class set realized
  89 records / train 62 / dev 27; the extra GO class adds 9)
- independent verification `verify_v132_iv.py`: **98 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **46 checked, 0 errors**

## Batch 3 — SR/TE (`srte_50ipv6`)

Generator: `gen_corpus_v132.py srte_50ipv6`. 11 eligible classes, op
rotation set/add/unset, 4 variants per class.

- generated **88**; yangson drops **0**; prompt dedupes **0**
- final **88**: state_reconstruction 44 / typed_edit 44;
  splits train 62 / dev 26 — exactly 11 eligible × 4 variants × 2
  (v122's 10-eligible set realized 80)
- independent verification `verify_v132_srte.py`: **88 checked,
  0 errors** (first run clean)

## Drops summary (whole build)

- yangson drops: 0 across all batches
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred to
  v133; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize (2026-12-07)

`gen_corpus_v132.py finalize` assembled the IV part (98) and the
SR/TE part (88) into `train_v132_additions.jsonl` (**133**) and
`dev_v132_additions.jsonl` (**53**) and wrote
`manifest_v132_addendum.json`. By family: train = IV 71 / SR 31 /
TE 31; dev = IV 27 / SR 13 / TE 13.

Strict coverage (v3_coverage.py accounting, file set = v131 set
+ v132 train/dev additions): **75,134 raw / 39,775 normalized**
(of 154,052 / 68,248 eligible; 75,134 raw = 97.5% of the
77,026-path 50% goal) — **flat vs v131**, the usual depth
pattern: every IV/SR/TE target leaf was already evidenced by
earlier tranches, so this tranche adds depth, not new paths.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v132 (gated in-generator; independently verified by
verify_v132_holdout.py / verify_v132_iv.py / verify_v132_srte.py,
all 0 errors). Git freeze check: the v132 commits (plan
da6a38cd, batches 4c5711c6 / 1835ba79 / 9aa22804 and this
finalize) touch only v132 files — no v1–v131 corpus file,
generator, or the scoped library was modified.

Corpus totals after v132: **train 135,942 + 133 = 136,075**;
dev 7,029 + 53 = 7,082; holdouts 20,139 + 46 = 20,185.

MILESTONE: with v132 the ipv6-under-FiftyGigabitEthernet subtree
has IV/SR/TE depth (12 classes), and with it every protocol
subtree deferred in v124 is built (ospfv3 v126/v127, isis
v128/v129, ip v130/v131, ipv6 v132). Next frontiers: RS profiles
over the ipv6-under-FiftyGig classes (v133), the other interface
list types, cross-family compositions tranche 2+, or the held
B1 library extension. Blockers unchanged (B1, VRF_DEF_MUST,
NO_RENDERER); reserved pools stay holdout-only; training held,
$0 spend.
