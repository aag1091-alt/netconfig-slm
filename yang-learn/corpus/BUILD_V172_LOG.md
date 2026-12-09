# Corpus v172 build log — DEPTH tranche 169 (IV + SR/TE, ipv6-under-AppGigabitEthernet)

Plan: `yang-learn/CORPUS_V172_PLAN.md` (commit 065bb56f5, committed
BEFORE any v172 generation). Built 2026-12-09 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v170/v171 completed ip-under-AppGigabitEthernet
depth; this tranche takes the fourth and last protocol subtree
v164 deferred — ipv6 under AppGigabitEthernet — mirroring v162's
ipv6-under-FastEthernet tranche with the list type changed.
RS profiles over these classes are deferred to v173. This
tranche launches NO training, spends $0, and publishes nothing
to Hugging Face — its records land in later snapshots.

Generator: `gen_corpus_v172.py` (adapted from gen_corpus_v162.py;
disclosed adaptations in CORPUS_V172_PLAN.md §3: FastEthernet →
AppGigabitEthernet in all paths, assertions carried at 11
classes / 10 SR/TE-eligible, holdout IP 10.162.0.1 → 10.172.0.1,
part names iv_feipv6/srte_feipv6 → iv_ageipv6/srte_ageipv6,
NO_GO set carried as the AppGigabitEthernet version of the v162
set (verified identical to the v164/v170 generator's 63-class
set by direct set comparison this run), finalize base-file set
extended with the v162–v171 additions, probe references
v154 → v164, probe/deferral references updated to the ipv6
scope, RS deferral corrected to v173, tranche 159 → 169). The
adapted generator was diffed against gen_corpus_v162.py
(normalizing the renamed tokens) before any generation: the only
differences are the intended version/scope/count changes above.
The class derivation was run pre-generation as a confirmation
count on 2026-12-09: exactly 11 classes (9 range / 2
enumeration), 10 SR/TE-eligible, 0 PRE_EXCLUDED — matching the
v164 probe (ipv6 11 GO; AppGigabitEthernet has no
ipv6/ospf/process/instance GO class — that leaf is process/id
under AppGigabitEthernet and arbitrated NO-GO). The generator
asserts 11 / 10. No generator bring-up fixes were needed; all
files passed py_compile before any generation.

Baseline (counted on disk 2026-12-09, manifest accounting):
train 157,915 / dev 8,603 / holdouts 26,567; coverage 75,147 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — holdout-v172 (generated FIRST)

Generator: `gen_corpus_v172.py holdout`. Reservations:
AppGigabitEthernet name 1/0/24 only, holdout IP 10.172.0.1.

- generated **42 final**: IV 22 / SR 10 / TE 10 (split
  held_out_v172)
- yangson drops: **0**; prompt-overlap drops 0
- independent verification `verify_v172_holdout.py`: **42
  checked, 0 errors** (first run clean; re-verified after the
  IV batch landed: 42 checked, 0 errors)

Note: `gen_corpus_v172.py`, `verify_v172_holdout.py`,
`verify_v172_iv.py`, `verify_v172_srte.py` and
`verify_v172_common.py` were written after the plan commit
065bb56f5 and are committed with this batch (same as v20–v171
practice); no v172 generation preceded the plan commit.

## Batch 2 — IV (`iv_ageipv6`)

Generator: `gen_corpus_v172.py iv_ageipv6`. All 11 classes.

- generated **89**; yangson drops **0**; prompt dedupes **0**
- final **89**: splits train 62 / dev 27; verdicts invalid
  40 / valid 49
- independent verification `verify_v172_iv.py`: **89 checked,
  0 errors** (first run clean)

## Batch 3 — SR/TE (`srte_ageipv6`)

Generator: `gen_corpus_v172.py srte_ageipv6`. The 10 eligible
classes only.

- generated **80**; yangson drops **0**; prompt dedupes **0**
- final **80**: SR 40 / TE 40; splits train 54 / dev 26
- independent verification `verify_v172_srte.py`: **80
  checked, 0 errors** (first run clean)

## Drops summary (whole build)

- yangson drops: 0 across all batches
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred to
  v173; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize (2026-12-09)

`gen_corpus_v172.py finalize` assembled the IV part (89) and
the SR/TE part (80) into `train_v172_additions.jsonl` (**116**)
and `dev_v172_additions.jsonl` (**53**) and wrote
`manifest_v172_addendum.json`. By family: train = IV 62 /
SR 27 / TE 27; dev = IV 27 / SR 13 / TE 13.

Strict coverage (v3_coverage.py accounting, file set = v171 set
+ v172 train/dev additions): **75,154 raw / 39,775 normalized**
(of 154,052 / 68,248 eligible; 75,154 raw = 97.5% of the
77,026-path 50% goal) — **+7 raw / flat normalized vs v171**:
seven ipv6-under-AppGigabitEthernet concrete leaves are first
direct-evidenced by these IV/SR/TE records; the tranche is
depth, not breadth.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v172 (gated in-generator; independently verified by
verify_v172_holdout.py / verify_v172_iv.py /
verify_v172_srte.py, all 0 errors). Git freeze check: the v172
commits (plan 065bb56f5, batches e422b47ac / 323ff63c8 /
1c3ff535e and this finalize) touch only v172 files — no
v1–v171 corpus file, generator, or the scoped library was
modified. (The tinker-v143 training logs changing in the
working tree belong to the separately launched full-corpus
training run, not to this tranche.)

Corpus totals after v172: **train 157,915 + 116 = 158,031**;
dev 8,603 + 53 = 8,656; holdouts 26,567 + 42 = 26,609.

MILESTONE: with v172 the ipv6-under-AppGigabitEthernet subtree
has IV/SR/TE depth (11 classes; RS deferred to v173). Next
frontiers: RS profiles over these classes (v173) — with v173
the protocol-under-AppGigabitEthernet subtrees deferred in v164
are all built and the AppGigabitEthernet interface-type map is
at full depth — then the remaining interface list types,
cross-family compositions tranche 2+, or the held B1 library
extension. Blockers unchanged (B1, VRF_DEF_MUST, NO_RENDERER);
reserved pools stay holdout-only; no training launched by this
tranche, $0 spend.
