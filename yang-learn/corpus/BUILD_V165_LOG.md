# Corpus v165 build log — DEPTH tranche 162 (RS, /native/interface/AppGigabitEthernet interface-native profiles)

Plan: `yang-learn/CORPUS_V165_PLAN.md` (commit ceb8bdb1d, committed
BEFORE any v165 generation). Built 2026-12-08 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v164 completed IV/SR/TE depth over the
AppGigabitEthernet interface-native subtrees; this tranche supplies
the RS profiles deferred there, mirroring v155's FastEthernet RS
tranche with the list type changed. This tranche launches NO
training, spends $0, and publishes nothing to Hugging Face.

Generator: `gen_corpus_v165.py` (adapted from gen_corpus_v155.py;
disclosed adaptations: FastEthernet → AppGigabitEthernet in all
24 rule-leaf paths, profile ids P575–P580 train / P581/P582 holdout
continuing the global sequence, part name rs_fe → rs_age,
scenario-group prefixes rs165/hrs165, finalize base-file set
extended with the v155–v164 additions, v165 ids/groups/origins,
tranche 152 → 162, blockers text updated with the v164 probe's
63 NO-GO AppGigabitEthernet classes, and the validation-method
list extended with v155–v163; the cts comment updated — all 24
leaves carried from v155, `cts/manual/policy/static/sgt` present
under AppGigabitEthernet, no substitution). Rule predicates,
thresholds and question values are carried from v155 unchanged —
the 24 rule leaves were re-verified before generation, twice: in
the v164 probe result (probe_v164_result.json, checked this run:
113 interface-native GO classes, 86 range / 27 enumeration, all 24
chosen paths present, ranges as in the plan §1; the full v164
GO/NO-GO sets and every native type/range text are identical to
the v154 FastEthernet probe's after list-type normalization —
GO diff ∅, NO-GO diff ∅, type diff ∅) and by the plan §1 check
against the v155 leaf set. The adapted generator was diffed
against gen_corpus_v155.py (normalizing the renamed tokens)
before any generation: the only differences are the intended
version/scope changes above, the extended finalize base-file
set, the extended validation-method list, and the updated cts
comment. No generator bring-up fixes were needed; all files
passed py_compile before any generation.

Baseline (counted on disk 2026-12-08, manifest accounting):
train 154,325 / dev 8,344 / holdouts 25,501; coverage 75,147 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — holdout-v165 (generated FIRST)

Generator: `gen_corpus_v165.py holdout`. Reservations: profiles
P581/P582 only.

- generated **120**: RS 120 (2 profiles × 4 rules × 15 questions)
- prompt-overlap drops **0**
- final **120**: split held_out_v165
- independent verification `verify_v165_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v165.py`, `verify_v165_holdout.py`,
`verify_v165_rs.py` and `verify_v165_common.py` were written
after the plan commit ceb8bdb1d and are committed with this batch
(same as v20–v164 practice); no v165 generation preceded the plan
commit.

## Batch 2 — RS (`rs_age`)

Generator: `gen_corpus_v165.py rs_age`. Profiles P575–P580.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts allowed
  231 / not_allowed 129 (identical counts to v155's RS batch, as
  expected — same predicates and question values, new list type)
- independent verification `verify_v165_rs.py`: **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **120 checked, 0 errors**
