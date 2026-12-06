# Corpus v103 build log — DEPTH tranche 100 (RS, /native/interface/GigabitEthernet/ipv6)

Plan: `yang-learn/CORPUS_V103_PLAN.md` (commit fef52efd, committed
BEFORE any v103 generation). Built 2026-12-06 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v102 supplied IV/SR/TE over the ipv6-under-Gi
subtree (the last protocol subtree deferred in v93) and deferred
RS to this tranche (the v95→v96 / v100→v101 pattern).

Generator: `gen_corpus_v103.py` (adapted from gen_corpus_v101.py;
disclosed adaptations: class supply switched to the 9 range leaves
of the v102 ipv6 subtree, profiles P327–P332 train / P333/P334
holdout authored per plan §2, v103 ids/groups/origins, finalize
base-file set extended with the v101/v102 additions; the RS record
builders, per-part dev quota of 24 and the holdout-first batch
order are unchanged from v101). Supply note (plan §0/§1): only 9
range classes exist in the v102 GO supply, so the v83
small-supply pattern applies — leaves reused ACROSS profiles with
different predicates, never within one profile.

Baseline (counted on disk 2026-12-06, manifest accounting):
train 119,589 / dev 5,895 / holdouts 15,361; coverage 75,118 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Probe basis (plan §1, reused — no fresh yangson probe)

- The v102 `classes()` table was re-derived 2026-12-06 with the
  repo venv python: **exactly 11 classes (9 range / 2
  enumeration)** — matching the v102 plan §1 yangson-probed
  counts; every chosen path present in transparent form,
  type/range identical, must/when-free by the v102 class filter.
  The 2 enumeration classes are NOT RS targets (numeric
  predicates only).

## Batch 1 — holdout-v103 (generated FIRST)

Generator: `gen_corpus_v103.py holdout`. Reservations: profiles
P333/P334 only.

- RS **120** records, split held_out_v103
- prompt-overlap drops **0**
- independent verification `verify_v103_holdout.py` (fresh code:
  split field, reservation profiles, zero overlap vs prior files,
  verdict re-evaluation from prompt text): **120 checked,
  0 errors** (first run clean)

Note: `gen_corpus_v103.py`, `verify_v103_holdout.py`,
`verify_v103_rs.py` and `verify_v103_common.py` were written after
the plan commit fef52efd and are committed with this batch (same
as v93–v102 practice); no v103 generation preceded the plan
commit. One disclosed generator-build fix: a blanket v101→v103
rename during adaptation briefly corrupted three question values
(101→103) in two value lists; caught on review and restored
before any generation ran — no records were produced from the
corrupted lists.

## Batch 2 — RS (`rs_gi`)

Generator: `gen_corpus_v103.py rs_gi`. Profiles P327–P332.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25 (quota 24, the
  established RS pattern); verdicts allowed 227 / not_allowed 133
- independent verification `verify_v103_rs.py`: **360 checked,
  0 errors** (first run clean); holdout re-verified after this
  batch landed: **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: n/a (RS records carry `validation: {tool: none}`
  — profile rules, v23–v101 precedent)
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche — IV/SR/TE
  landed in v102; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize (2026-12-06)

`gen_corpus_v103.py finalize` assembled the RS part (360) into
`train_v103_additions.jsonl` (**335**) and
`dev_v103_additions.jsonl` (**25**) and wrote
`manifest_v103_addendum.json`. By family: train = RS 335;
dev = RS 25.

Strict coverage (v3_coverage.py accounting, file set = v102 set +
v103 train/dev additions): **75,118 raw / 39,775 normalized**
(of 154,052 / 68,248 eligible; 75,118 raw = 97.5% of the
77,026-path 50% goal) — **flat vs v102**, as planned: every RS
rule-target leaf was already evidenced by v102; this tranche is
depth, not breadth.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v103 (gated in-generator; independently verified by
verify_v103_holdout.py / verify_v103_rs.py, all 0 errors). Git
freeze check: the v103 commits (plan fef52efd, batches 820ce580 /
7ac234f2 and this finalize) touch only v103 files — no v1–v102
corpus file, generator, or the scoped library was modified.
(Interleaved parallel work on the tinker-candidate-v98 snapshot
— its log files — touches no corpus files.)

Corpus totals after v103: **train 119,589 + 335 = 119,924**;
dev 5,895 + 25 = 5,920; holdouts 15,361 + 120 = 15,481.

MILESTONE: with v103 the ipv6-under-GigabitEthernet subtree has
full IV/SR/TE/RS depth, and with it every protocol subtree
deferred in v93 (ospfv3 v95/v96, isis v97/v99, ip v100/v101, ipv6
v102/v103 — plus the interface-native classes v93/v94) is
complete on the GigabitEthernet probe map. Next frontiers: the
other interface list types (same subtrees under
TenGigabitEthernet etc.), cross-family compositions tranche 2+,
or the held B1 library extension. Blockers unchanged (B1,
VRF_DEF_MUST, NO_RENDERER); reserved pools stay holdout-only;
training held, $0 spend.
