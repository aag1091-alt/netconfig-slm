# Corpus v146 build log — DEPTH tranche 143 (IV + SR/TE, /native/interface/FourHundredGigE/ospfv3 only)

Plan: `yang-learn/CORPUS_V146_PLAN.md` (commit 6b14eb32, committed
BEFORE any v146 generation). Built 2026-12-07 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v144/v145 completed the FourHundredGigE
interface-native subtrees; this tranche takes the first protocol
subtree v144 deferred (ospfv3, the v95/v106/v116/v126/v136 order),
mirroring v136's ospfv3-under-TwoHundredGigE tranche with the list
type changed. RS over these classes is deferred to v147. The
full-corpus training run on the corrected v143 snapshot was
launched at Avinash's word on 2026-12-07 and proceeds separately;
this tranche launches NO training, spends $0, and publishes
nothing to Hugging Face — its records land in later snapshots.

Generator: `gen_corpus_v146.py` (adapted from gen_corpus_v136.py;
disclosed adaptations: TwoHundredGigE → FourHundredGigE
in all paths, scope ospfv3 subtree unchanged, assertions
103 classes / 67 SR/TE-eligible (derivation confirmed
pre-generation 2026-12-07: exactly 103 classes, 99 range /
4 enumeration, 0 PRE_EXCLUDED — identical to the v136
TwoHundredGigE set), holdout IP 10.146.0.1 new for v146,
part names iv_400ospf/srte_400ospf, NO_GO set replaced with the
v144 generator's 61-class FourHundredGigE set (its NO_GO comment
block updated to the v144 wording: identical to the TwoHundredGigE
set after list-type normalization, verified by the v144 probe set
comparison), finalize base-file set extended with the v136–v145
additions, v146 ids/groups/origins, probe references v134 → v144
with the FourHundredGig probe numbers (364 candidates, 303 GO /
61 NO-GO / 1 PRE_EXCLUDED), RS deferral corrected to v147; the
blocker text's probe reference corrected to the v144 fresh probe.
The adapted generator was diffed against gen_corpus_v136.py
(normalizing the renamed tokens) before any generation: the only
differences are the intended version/list-type/count changes
above. No generator bring-up fixes were needed; all files passed
py_compile before any generation.)

Baseline (counted on disk 2026-12-07, manifest accounting):
train 143,647 / dev 7,583 / holdouts 22,401; coverage 75,134 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — holdout-v146 (generated FIRST)

Generator: `gen_corpus_v146.py holdout`. Reservations: interface
name 1/0/24 + holdout IP 10.146.0.1 only.

- generated **340**: IV 206 + SR 67 + TE 67
- yangson drops **8** (SR/TE only: 4 scenario pairs whose
  before/after states yangson rejected — the multi-area-id-cost
  leaf-omitted-state class of disagreement documented since v95;
  dropped, never relabeled); prompt-overlap drops **0**
- final **332**: IV 206 / SR 63 / TE 63, split held_out_v146
- independent verification `verify_v146_holdout.py`: **332
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v146.py`, `verify_v146_holdout.py`,
`verify_v146_iv.py`, `verify_v146_srte.py` and
`verify_v146_common.py` were written after the plan commit
6b14eb32 and are committed with this batch (same as v20–v145
practice); no v146 generation preceded the plan commit.

## Batch 2 — IV (`iv_400ospf`)

Generator: `gen_corpus_v146.py iv_400ospf`. All 103 classes.

- generated **903**; yangson drops **0**; prompt dedupes **0**
- final **903**: splits train 876 / dev 27; verdicts invalid
  404 / valid 499
- independent verification `verify_v146_iv.py`: **903 checked,
  0 errors** (first run clean)

## Batch 3 — SR/TE (`srte_400ospf`)

Generator: `gen_corpus_v146.py srte_400ospf`. The 67 eligible
classes only.

- generated **536**; yangson drops **32** (after 24 / before 8 —
  the multi-area-id-cost classes whose leaf-omitted SR/TE states
  yangson rejects, the v95-documented B1-adjacent behaviour;
  dropped, never relabeled); prompt dedupes **0**
- final **504**: SR 252 / TE 252; splits train 478 / dev 26
- independent verification `verify_v146_srte.py`: **504
  checked, 0 errors** (first run clean); holdout re-verified
  after the train parts landed: **332 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: 40 (holdout SR/TE 8, train SR/TE 32; IV 0)
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred to
  v147 (the v144→v145 pattern); PM breadth exhausted at v21;
  PV NO_RENDERER

## Finalize (2026-12-07)

`gen_corpus_v146.py finalize` assembled the IV + SR/TE parts
(1,407) into `train_v146_additions.jsonl` (**1,354**) and
`dev_v146_additions.jsonl` (**53**) and wrote
`manifest_v146_addendum.json`. By family: train = IV 876,
SR 239, TE 239; dev = IV 27, SR 13, TE 13.

Strict coverage (v3_coverage.py accounting, file set = v145 set
+ v146 train/dev additions): **75,134 raw / 39,775 normalized**
(of 154,052 / 68,248 eligible; 75,134 raw = 97.5% of the
77,026-path 50% goal) — **flat vs v145**, the usual depth
pattern: every ospfv3-under-FourHundredGigE leaf in scope was
already direct-evidenced by the v5–v21 interface PM breadth, so
this tranche adds IV/SR/TE depth, not new paths.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v146 (gated in-generator; independently verified by
verify_v146_holdout.py / verify_v146_iv.py /
verify_v146_srte.py, all 0 errors). Git freeze check: the v146
commits (plan 6b14eb32, batches acb8e6ea / a2ea70b7 / 26b72915
and this finalize) touch only v146 files — no v1–v145 corpus
file, generator, or the scoped library was modified. (The
tinker-v143 training logs changing in the working tree belong
to the separately launched full-corpus training run, not to
this tranche.)

Corpus totals after v146: **train 143,647 + 1,354 = 145,001**;
dev 7,583 + 53 = 7,636; holdouts 22,401 + 332 = 22,733.

MILESTONE: with v146 the ospfv3-under-FourHundredGigE subtree
has full IV/SR/TE depth (103 classes, mirroring v136's
ospfv3-under-TwoHundredGigE). Next frontiers: RS profiles
over these classes (v147), the remaining deferred
protocol-under-FourHundredGigE subtrees (isis, then ip/ipv6), the
other interface list types, cross-family compositions tranche
2+, or the held B1 library extension. Blockers unchanged (B1,
VRF_DEF_MUST, NO_RENDERER); reserved pools stay holdout-only;
no training launched by this tranche, $0 spend.
