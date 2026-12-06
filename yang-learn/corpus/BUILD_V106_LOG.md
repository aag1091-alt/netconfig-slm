# Corpus v106 build log — DEPTH tranche 103 (IV + SR/TE, /native/interface/TenGigabitEthernet/ospfv3 only)

Plan: `yang-learn/CORPUS_V106_PLAN.md` (commit 6a7fd60c, committed
BEFORE any v106 generation). Built 2026-12-06 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v104/v105 completed the TenGigabitEthernet
interface-native subtrees; this tranche takes the first protocol
subtree v104 deferred (ospfv3, the v95 order), mirroring v95's
ospfv3-under-GigabitEthernet tranche with the list type changed.
RS over these classes is deferred to v107.

Generator: `gen_corpus_v106.py` (adapted from gen_corpus_v104.py;
disclosed adaptations: scope filter changed from
interface-native-only to the ospfv3 subtree only, assertions
103 classes / 67 SR/TE-eligible (derivation confirmed
pre-generation 2026-12-06: exactly 103 classes, 99 range /
4 enumeration, 0 PRE_EXCLUDED — identical to the v95
GigabitEthernet set), holdout IP 10.106.0.1 new for v106, part
names iv_tospf/srte_tospf, finalize base-file set extended with
the v104/v105 additions, v106 ids/groups/origins).

Baseline (counted on disk 2026-12-06, manifest accounting):
train 121,714 / dev 6,003 / holdouts 15,981; coverage 75,118 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — holdout-v106 (generated FIRST)

Generator: `gen_corpus_v106.py holdout`. Reservations: interface
name 1/0/24 + holdout IP 10.106.0.1 only.

- generated **340**: IV 206 + SR 67 + TE 67
- yangson drops **8** (SR/TE only: 4 scenario pairs whose
  before/after states yangson rejected — the multi-area-id-cost
  leaf-omitted-state class of disagreement documented since v95;
  dropped, never relabeled); prompt-overlap drops **0**
- final **332**: IV 206 / SR 63 / TE 63, split held_out_v106
- independent verification `verify_v106_holdout.py`: **332
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v106.py`, `verify_v106_holdout.py`,
`verify_v106_iv.py`, `verify_v106_srte.py` and
`verify_v106_common.py` were written after the plan commit
6a7fd60c and are committed with this batch (same as v20–v105
practice); no v106 generation preceded the plan commit.

## Batch 2 — IV (`iv_tospf`)

Generator: `gen_corpus_v106.py iv_tospf`. All 103 classes.

- generated **903**; yangson drops **0**; prompt dedupes **0**
- final **903**: splits train 876 / dev 27; verdicts invalid
  404 / valid 499
- independent verification `verify_v106_iv.py`: **903 checked,
  0 errors** (first run clean)

## Batch 3 — SR/TE (`srte_tospf`)

Generator: `gen_corpus_v106.py srte_tospf`. The 67 eligible
classes only.

- generated **536**; yangson drops **32** (after 24 / before 8 —
  the multi-area-id-cost classes whose leaf-omitted SR/TE states
  yangson rejects, the v95-documented B1-adjacent behaviour;
  dropped, never relabeled); prompt dedupes **0**
- final **504**: SR 252 / TE 252; splits train 478 / dev 26
- independent verification `verify_v106_srte.py`: **504
  checked, 0 errors** (first run clean); holdout re-verified
  after the train parts landed: **332 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: 40 (holdout SR/TE 8, train SR/TE 32; IV 0)
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred to
  v107 (the v104→v105 pattern); PM breadth exhausted at v21;
  PV NO_RENDERER

## Finalize (2026-12-06)

`gen_corpus_v106.py finalize` assembled the IV + SR/TE parts
(1,407) into `train_v106_additions.jsonl` (**1,354**) and
`dev_v106_additions.jsonl` (**53**) and wrote
`manifest_v106_addendum.json`. By family: train = IV 876,
SR 239, TE 239; dev = IV 27, SR 13, TE 13.

Strict coverage (v3_coverage.py accounting, file set = v105 set
+ v106 train/dev additions): **75,118 raw / 39,775 normalized**
(of 154,052 / 68,248 eligible; 75,118 raw = 97.5% of the
77,026-path 50% goal) — **flat vs v105**, the usual depth
pattern: every ospfv3-under-TenGig leaf in scope was already
direct-evidenced by the v5–v21 interface PM breadth, so this
tranche adds IV/SR/TE depth, not new paths.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v106 (gated in-generator; independently verified by
verify_v106_holdout.py / verify_v106_iv.py /
verify_v106_srte.py, all 0 errors). Git freeze check: the v106
commits (plan 6a7fd60c, batches 8f1998dc / 795fd182 / 5bcfb167
and this finalize) touch only v106 files — no v1–v105 corpus
file, generator, or the scoped library was modified.
(Interleaved parallel work on the candidate-v98 Tinker run —
its log files — touches no corpus files and was left untouched
by this job, per plan §3.)

Corpus totals after v106: **train 121,714 + 1,354 = 123,068**;
dev 6,003 + 53 = 6,056; holdouts 15,981 + 332 = 16,313.

MILESTONE: with v106 the ospfv3-under-TenGigabitEthernet subtree
has full IV/SR/TE depth (103 classes, mirroring v95's
ospfv3-under-GigabitEthernet). Next frontiers: RS profiles over
these classes (v107), the remaining deferred
protocol-under-TenGig subtrees (isis, then ip/ipv6), the other
interface list types, cross-family compositions tranche 2+, or
the held B1 library extension. Blockers unchanged (B1,
VRF_DEF_MUST, NO_RENDERER); reserved pools stay holdout-only;
training held, $0 spend.
