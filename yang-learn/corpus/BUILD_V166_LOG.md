# Corpus v166 build log — DEPTH tranche 163 (IV + SR/TE, /native/interface/AppGigabitEthernet/ospfv3 only)

Plan: `yang-learn/CORPUS_V166_PLAN.md` (commit ee3b98f00, committed
BEFORE any v166 generation). Built 2026-12-08 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v164/v165 completed the AppGigabitEthernet
interface-native subtrees; this tranche takes the first protocol
subtree v164 deferred (ospfv3, the v95/v106/v116/v126/v136/v146
order), mirroring v156's ospfv3-under-FastEthernet tranche with
the list type changed. RS over these classes is deferred to v167.
This tranche launches NO training, spends $0, and publishes
nothing to Hugging Face — its records land in later snapshots.

Generator: `gen_corpus_v166.py` (adapted from gen_corpus_v156.py;
disclosed adaptations: FastEthernet → AppGigabitEthernet
in all paths, scope ospfv3 subtree unchanged, assertions
103 classes / 67 SR/TE-eligible (probe check confirmed
pre-generation 2026-12-08 against probe_v164_result.json:
exactly 103 classes, 99 range / 4 enumeration, 0 PRE_EXCLUDED
in scope — identical to the v156 FastEthernet set; the
generator's own classes() derivation also asserted 103 / 67
on its first run this tranche), holdout IP 10.166.0.1 new for v166,
part names iv_ageospf/srte_ageospf, NO_GO set replaced with the
v164 generator's 63-class AppGigabitEthernet set (its NO_GO comment
block updated to the v164 wording: IDENTICAL to the v154
FastEthernet set after list-type renaming, verified by direct
set comparison of probe_v164_result.json against
probe_v154_result.json), finalize base-file set extended with the
v156–v165 additions, v166 ids/groups/origins, probe references
v154 → v164 with the AppGigabitEthernet probe numbers (367 candidates,
304 GO / 63 NO-GO / 1 PRE_EXCLUDED), RS deferral corrected to
v167, tranche 153 → 163, coverage dir v156cov → v166cov; the blocker
text's probe reference corrected to the v164
fresh probe. The adapted generator was diffed against
gen_corpus_v156.py (normalizing the renamed tokens) before any
generation: the only differences are the intended
version/list-type/count changes above. No generator bring-up
fixes were needed; all files passed py_compile before any
generation.)

Baseline (counted on disk 2026-12-08, manifest accounting):
train 154,660 / dev 8,369 / holdouts 25,621; coverage 75,147 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — holdout-v166 (generated FIRST)

Generator: `gen_corpus_v166.py holdout`. Reservations: interface
name 1/0/24 + holdout IP 10.166.0.1 only.

- generated **340**: IV 206 + SR 67 + TE 67
- yangson drops **8** (SR/TE only: 4 scenario pairs whose
  before/after states yangson rejected — the multi-area-id-cost
  leaf-omitted-state class of disagreement documented since v95;
  dropped, never relabeled); prompt-overlap drops **0**
- final **332**: IV 206 / SR 63 / TE 63, split held_out_v166
- independent verification `verify_v166_holdout.py`: **332
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v166.py`, `verify_v166_holdout.py`,
`verify_v166_iv.py`, `verify_v166_srte.py` and
`verify_v166_common.py` were written after the plan commit
ee3b98f00 and are committed with this batch (same as v20–v165
practice); no v166 generation preceded the plan commit.

## Batch 2 — IV (`iv_ageospf`)

Generator: `gen_corpus_v166.py iv_ageospf`. All 103 classes.

- generated **903**; yangson drops **0**; prompt dedupes **0**
- final **903**: splits train 876 / dev 27; verdicts invalid
  404 / valid 499
- independent verification `verify_v166_iv.py`: **903 checked,
  0 errors** (first run clean)

## Batch 3 — SR/TE (`srte_ageospf`)

Generator: `gen_corpus_v166.py srte_ageospf`. The 67 eligible
classes only.

- generated **536**; yangson drops **32** (after 24 / before 8 —
  the multi-area-id-cost classes whose leaf-omitted SR/TE states
  yangson rejects, the v95-documented B1-adjacent behaviour;
  dropped, never relabeled); prompt dedupes **0**
- final **504**: SR 252 / TE 252; splits train 478 / dev 26
- independent verification `verify_v166_srte.py`: **504
  checked, 0 errors** (first run clean); holdout re-verified
  after the train parts landed: **332 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: 40 (holdout SR/TE 8, train SR/TE 32; IV 0)
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred to
  v167 (the v164→v165 pattern); PM breadth exhausted at v21;
  PV NO_RENDERER

## Finalize (2026-12-08)

`gen_corpus_v166.py finalize` assembled the IV + SR/TE parts
(1,407) into `train_v166_additions.jsonl` (**1,354**) and
`dev_v166_additions.jsonl` (**53**) and wrote
`manifest_v166_addendum.json`. By family: train = IV 876,
SR 239, TE 239; dev = IV 27, SR 13, TE 13.

Strict coverage (v3_coverage.py accounting, file set = v165 set
+ v166 train/dev additions): **75,147 raw / 39,775 normalized**
(of 154,052 / 68,248 eligible; 75,147 raw = 97.5% of the
77,026-path 50% goal) — **flat vs v165**, the usual depth
pattern: every ospfv3-under-AppGigabitEthernet leaf in scope was
already direct-evidenced by the v5–v21 interface PM breadth, so
this tranche adds IV/SR/TE depth, not new paths.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v166 (gated in-generator; independently verified by
verify_v166_holdout.py / verify_v166_iv.py /
verify_v166_srte.py, all 0 errors; holdout re-verified after
the train parts landed: 332 checked, 0 errors). Git freeze check: the v166
commits (plan ee3b98f00, batches 16f80030a / 91fb024df /
676be35c6 and this finalize) touch only v166 files — no
v1–v165 corpus file, generator, or the scoped library was
modified. (The tinker-v143 training logs changing in the working
tree belong to the separately launched full-corpus training
run, not to this tranche.)

Corpus totals after v166: **train 154,660 + 1,354 = 156,014**;
dev 8,369 + 53 = 8,422; holdouts 25,621 + 332 = 25,953.

MILESTONE: with v166 the ospfv3-under-AppGigabitEthernet subtree
has full IV/SR/TE depth (103 classes, mirroring v156's
ospfv3-under-FastEthernet). Next frontiers: RS profiles
over these classes (v167), the remaining deferred
protocol-under-AppGigabitEthernet subtrees (isis, then ip/ipv6), the
other interface list types, cross-family compositions tranche
2+, or the held B1 library extension. Blockers unchanged (B1,
VRF_DEF_MUST, NO_RENDERER); reserved pools stay holdout-only;
no training launched by this tranche, $0 spend.
