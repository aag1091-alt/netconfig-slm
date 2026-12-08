# Corpus v151 build log — DEPTH tranche 148 (RS, ip-under-FourHundredGigE profiles)

Plan: `yang-learn/CORPUS_V151_PLAN.md` (commit 46962f10, committed
BEFORE any v151 generation). Built 2026-12-08 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v150 completed IV/SR/TE depth over the
ip-under-FourHundredGigE subtree; this tranche supplies
the RS profiles deferred there, mirroring v141's
ip-under-TwoHundredGigE RS tranche with the list type
changed.

Generator: `gen_corpus_v151.py` (adapted from gen_corpus_v141.py;
disclosed adaptations: list type
TwoHundredGigE → FourHundredGigE in all 24 rule-leaf
paths, profile ids P479–P484 → P519–P524 train / P485/P486 →
P525/P526 holdout continuing the global sequence, part name
rs_200ip → rs_400ip, id prefixes rs141/hrs141 → rs151/hrs151,
finalize base-file set extended with the v141–v150
additions, blocker text updated to the v144 probe's 61 NO-GO
FourHundredGigE classes and the v146/v148 SR/TE notes,
validation-method list extended with
v141–v149). The adapted generator was diffed
against gen_corpus_v141.py (normalizing the renamed tokens)
before any generation: the only differences are the intended
version/list-type/profile/count changes above. Rule predicates,
thresholds and question values are carried from v141 unchanged —
the 24 leaves were re-verified in the v150 `classes()` table
2026-12-08 before generation: all present, ranges identical to
v141 §1, all range kind, must/when-free by the v150 class filter
(35 classes, 35 range / 0 enumeration in the v150 GO supply,
0 PRE_EXCLUDED).

Baseline (counted on disk 2026-12-08, manifest accounting):
train 146,563 / dev 7,796 / holdouts 23,227; coverage 75,134 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — holdout-v151 (generated FIRST)

Generator: `gen_corpus_v151.py holdout`. Reservations: profiles
P525/P526 only.

- generated **120**: RS 120 (2 profiles × 4 rules × 15 questions)
- prompt-overlap drops **0**
- final **120**: split held_out_v151
- independent verification `verify_v151_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v151.py`, `verify_v151_holdout.py`,
`verify_v151_rs.py` and `verify_v151_common.py` were written
after the plan commit 46962f10 and are committed with this batch
(same as v20–v150 practice); no v151 generation preceded the plan
commit.

## Batch 2 — RS (`rs_400ip`)

Generator: `gen_corpus_v151.py rs_400ip`. Profiles P519–P524.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts allowed
  231 / not_allowed 129 (identical counts to v141's RS batch, as
  expected — same predicates and question values, new list type)
- independent verification `verify_v151_rs.py`: **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: 0 (RS records carry no yangson arbitration —
  profile rules, `validation: {tool: none}`, the v23–v149 RS
  precedent)
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche —
  IV/SR/TE depth over these classes landed in v150; PM breadth
  exhausted at v21; PV NO_RENDERER

## Finalize (2026-12-08)

`gen_corpus_v151.py finalize` assembled the RS part (360) into
`train_v151_additions.jsonl` (**335**) and
`dev_v151_additions.jsonl` (**25**) and wrote
`manifest_v151_addendum.json`. By family: train = RS 335;
dev = RS 25.

Strict coverage (v3_coverage.py accounting, file set = v150 set
+ v151 train/dev additions): **75,134 raw / 39,775 normalized**
(of 154,052 / 68,248 eligible; 75,134 raw = 97.5% of the
77,026-path 50% goal) — **flat vs v150**, as planned: every RS
rule-target leaf was already evidenced by v150; the tranche is
depth, not breadth.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v151 (gated in-generator; independently verified by
verify_v151_holdout.py / verify_v151_rs.py, all 0 errors). Git
freeze check: the v151 commits (plan 46962f10, batches a58a3ea6
/ c1d1ad9d and this finalize) touch only v151 files — no
v1–v150 corpus file, generator, or the scoped library was
modified. (The tinker-v143 training logs changing in the
working tree belong to the separately launched full-corpus
training run, not to this tranche.)

Corpus totals after v151: **train 146,563 + 335 = 146,898**;
dev 7,796 + 25 = 7,821; holdouts 23,227 + 120 = 23,347.

MILESTONE: with v151 the ip-under-FourHundredGigE subtree has
full IV/SR/TE/RS depth (35 classes; RS over 24 of 35 range
leaves, mirroring v140/v141's ip-under-TwoHundredGigE).
Next frontiers: the last deferred protocol-under-FourHundredGigE
subtree (ipv6 under FourHundredGigE, 12 GO classes), the other
interface list types, cross-family compositions tranche 2+, or
the held B1 library extension. Blockers unchanged (B1,
VRF_DEF_MUST, NO_RENDERER); reserved pools stay holdout-only;
no training launched by this tranche, $0 spend.
