# Corpus v156 build log — DEPTH tranche 153 (IV + SR/TE, /native/interface/FastEthernet/ospfv3 only)

Plan: `yang-learn/CORPUS_V156_PLAN.md` (commit 7792365c0, committed
BEFORE any v156 generation). Built 2026-12-08 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v154/v155 completed the FastEthernet
interface-native subtrees; this tranche takes the first protocol
subtree v154 deferred (ospfv3, the v95/v106/v116/v126/v136/v146
order), mirroring v146's ospfv3-under-FourHundredGigE tranche with
the list type changed. RS over these classes is deferred to v157.
This tranche launches NO training, spends $0, and publishes
nothing to Hugging Face — its records land in later snapshots.

Generator: `gen_corpus_v156.py` (adapted from gen_corpus_v146.py;
disclosed adaptations: FourHundredGigE → FastEthernet
in all paths, scope ospfv3 subtree unchanged, assertions
103 classes / 67 SR/TE-eligible (derivation confirmed
pre-generation 2026-12-08: exactly 103 classes, 99 range /
4 enumeration, 0 PRE_EXCLUDED — identical to the v146
FourHundredGigE set), holdout IP 10.156.0.1 new for v156,
part names iv_feospf/srte_feospf, NO_GO set replaced with the
v154 generator's 63-class FastEthernet set (its NO_GO comment
block updated to the v154 wording: the v144 61, list-type
renamed, plus cts/role-based/sgt-cache and
ipv6/ospf/process/id), finalize base-file set extended with the
v146–v155 additions, v156 ids/groups/origins, probe references
v144 → v154 with the FastEthernet probe numbers (367 candidates,
304 GO / 63 NO-GO / 1 PRE_EXCLUDED), RS deferral corrected to
v157; the blocker text's probe reference corrected to the v154
fresh probe. The adapted generator was diffed against
gen_corpus_v146.py before any generation: the only
differences are the intended version/list-type/count changes
above. No generator bring-up fixes were needed; all files passed
py_compile before any generation.)

Baseline (counted on disk 2026-12-08, manifest accounting):
train 149,158 / dev 7,980 / holdouts 24,013; coverage 75,136 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — holdout-v156 (generated FIRST)

Generator: `gen_corpus_v156.py holdout`. Reservations: interface
name 1/0/24 + holdout IP 10.156.0.1 only.

- generated **340**: IV 206 + SR 67 + TE 67
- yangson drops **8** (SR/TE only: 4 scenario pairs whose
  before/after states yangson rejected — the multi-area-id-cost
  leaf-omitted-state class of disagreement documented since v95;
  dropped, never relabeled); prompt-overlap drops **0**
- final **332**: IV 206 / SR 63 / TE 63, split held_out_v156
- independent verification `verify_v156_holdout.py`: **332
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v156.py`, `verify_v156_holdout.py`,
`verify_v156_iv.py`, `verify_v156_srte.py` and
`verify_v156_common.py` were written after the plan commit
7792365c0 and are committed with this batch (same as v20–v155
practice); no v156 generation preceded the plan commit.

## Batch 2 — IV (`iv_feospf`)

Generator: `gen_corpus_v156.py iv_feospf`. All 103 classes.

- generated **903**; yangson drops **0**; prompt dedupes **0**
- final **903**: splits train 876 / dev 27; verdicts invalid
  404 / valid 499
- independent verification `verify_v156_iv.py`: **903 checked,
  0 errors** (first run clean)

## Batch 3 — SR/TE (`srte_feospf`)

Generator: `gen_corpus_v156.py srte_feospf`. The 67 eligible
classes only.

- generated **536**; yangson drops **32** (after 24 / before 8 —
  the multi-area-id-cost classes whose leaf-omitted SR/TE states
  yangson rejects, the v95-documented B1-adjacent behaviour;
  dropped, never relabeled); prompt dedupes **0**
- final **504**: SR 252 / TE 252; splits train 478 / dev 26
- independent verification `verify_v156_srte.py`: **504
  checked, 0 errors** (first run clean); holdout re-verified
  after the train parts landed: **332 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: 40 (holdout SR/TE 8, train SR/TE 32; IV 0)
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred to
  v157 (the v154→v155 pattern); PM breadth exhausted at v21;
  PV NO_RENDERER

## Finalize (2026-12-08)

`gen_corpus_v156.py finalize` assembled the IV + SR/TE parts
(1,407) into `train_v156_additions.jsonl` (**1,354**) and
`dev_v156_additions.jsonl` (**53**) and wrote
`manifest_v156_addendum.json`. By family: train = IV 876,
SR 239, TE 239; dev = IV 27, SR 13, TE 13.

Strict coverage (v3_coverage.py accounting, file set = v155 set
+ v156 train/dev additions): **75,136 raw / 39,775 normalized**
(of 154,052 / 68,248 eligible; 75,136 raw = 97.5% of the
77,026-path 50% goal) — **flat vs v155**, the usual depth
pattern: every ospfv3-under-FastEthernet leaf in scope was
already direct-evidenced by the v5–v21 interface PM breadth, so
this tranche adds IV/SR/TE depth, not new paths.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v156 (gated in-generator; independently verified by
verify_v156_holdout.py / verify_v156_iv.py /
verify_v156_srte.py, all 0 errors). Git freeze check: the v156
commits (plan 7792365c0, batches 47c81503 / ed0c7d56d /
25e49c390 and this finalize) touch only v156 files — no
v1–v155 corpus file, generator, or the scoped library was
modified. (An unrelated docs commit 3c71296f8 — c8000v YANG
closure, parallel pilot work — landed on main between batches
1 and 2; it is not part of this tranche and touches no corpus
file. The tinker-v143 training logs changing in the working
tree belong to the separately launched full-corpus training
run, not to this tranche.)

Corpus totals after v156: **train 149,158 + 1,354 = 150,512**;
dev 7,980 + 53 = 8,033; holdouts 24,013 + 332 = 24,345.

MILESTONE: with v156 the ospfv3-under-FastEthernet subtree
has full IV/SR/TE depth (103 classes, mirroring v146's
ospfv3-under-FourHundredGigE). Next frontiers: RS profiles
over these classes (v157), the remaining deferred
protocol-under-FastEthernet subtrees (isis, then ip/ipv6), the
other interface list types, cross-family compositions tranche
2+, or the held B1 library extension. Blockers unchanged (B1,
VRF_DEF_MUST, NO_RENDERER); reserved pools stay holdout-only;
no training launched by this tranche, $0 spend.
