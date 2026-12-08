# Corpus v147 build log — DEPTH tranche 144 (RS, ospfv3-under-FourHundredGigE profiles)

Plan: `yang-learn/CORPUS_V147_PLAN.md` (commit 0981fb6a, committed
BEFORE any v147 generation). Built 2026-12-07 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v146 completed IV/SR/TE depth over the
ospfv3-under-FourHundredGigE subtree; this tranche supplies
the RS profiles deferred there, mirroring v137's
ospfv3-under-TwoHundredGigE RS tranche with the list type
changed. The full-corpus training run on the corrected v143
snapshot was launched at Avinash's word on 2026-12-07 and
proceeds separately; this tranche launches NO training, spends
$0, and publishes nothing to Hugging Face — its records land
in later snapshots.

Generator: `gen_corpus_v147.py` (adapted from gen_corpus_v137.py;
disclosed adaptations: TwoHundredGigE → FourHundredGigE in all
24 rule-leaf paths, profile ids P503–P508 train / P509/P510
holdout continuing the global sequence, part name rs_200ospf →
rs_400ospf, scenario-group prefixes rs147/hrs147 (v137's
generator had carried its template's rs127/hrs127 prefixes
unchanged; corrected per the v139+ practice), finalize
base-file set extended with the v137–v146 additions, v147
ids/groups/origins, blockers text updated with the v144 probe's
61 NO-GO FourHundredGigE classes and the v146
multi-area-id-cost note, validation-method list extended with
v137–v145). Rule predicates, thresholds and question values are
carried from v137 unchanged — the 24 leaves were re-verified in
the v146 `classes()` table 2026-12-07 before generation: all
present (derivation re-run this run: exactly 103 classes, 99
range / 4 enumeration), ranges identical to the v137 §1 values
after list-type normalization, all range kind, must/when-free
by the v146 class filter. The adapted generator was diffed
against gen_corpus_v137.py (normalizing the renamed tokens)
before any generation: the only differences are the intended
version/scope changes above. No generator bring-up fixes were
needed; all files passed py_compile before any generation.

Baseline (counted on disk 2026-12-07, manifest accounting):
train 145,001 / dev 7,636 / holdouts 22,733; coverage 75,134 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — holdout-v147 (generated FIRST)

Generator: `gen_corpus_v147.py holdout`. Reservations: profiles
P509/P510 only.

- generated **120**: RS 120 (2 profiles × 4 rules × 15 questions)
- prompt-overlap drops **0**
- final **120**: split held_out_v147
- independent verification `verify_v147_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v147.py`, `verify_v147_holdout.py`,
`verify_v147_rs.py` and `verify_v147_common.py` were written
after the plan commit 0981fb6a and are committed with this batch
(same as v20–v146 practice); no v147 generation preceded the plan
commit.

## Batch 2 — RS (`rs_400ospf`)

Generator: `gen_corpus_v147.py rs_400ospf`. Profiles P503–P508.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts allowed
  233 / not_allowed 127 (identical counts to v137's RS batch, as
  expected — same predicates and question values, new list type)
- independent verification `verify_v147_rs.py`: **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: 0 (RS records carry no yangson arbitration —
  profile rules, `validation: {tool: none}`, the v23–v145 RS
  precedent)
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche —
  IV/SR/TE depth over these classes landed in v146; PM breadth
  exhausted at v21; PV NO_RENDERER

## Finalize (2026-12-07)

`gen_corpus_v147.py finalize` assembled the RS part (360) into
`train_v147_additions.jsonl` (**335**) and
`dev_v147_additions.jsonl` (**25**) and wrote
`manifest_v147_addendum.json`. By family: train = RS 335;
dev = RS 25.

Strict coverage (v3_coverage.py accounting, file set = v146 set
+ v147 train/dev additions): **75,134 raw / 39,775 normalized**
(of 154,052 / 68,248 eligible; 75,134 raw = 97.5% of the
77,026-path 50% goal) — **flat vs v146**, as planned: every RS
rule-target leaf was already evidenced by v146; the tranche is
depth, not breadth.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v147 (gated in-generator; independently verified by
verify_v147_holdout.py / verify_v147_rs.py, all 0 errors). Git
freeze check: the v147 commits (plan 0981fb6a, batches 7cb55114
/ 2016fdd2 and this finalize) touch only v147 files — no
v1–v146 corpus file, generator, or the scoped library was
modified. (The tinker-v143 training logs changing in the
working tree belong to the separately launched full-corpus
training run, not to this tranche.)

Corpus totals after v147: **train 145,001 + 335 = 145,336**;
dev 7,636 + 25 = 7,661; holdouts 22,733 + 120 = 22,853.

MILESTONE: with v147 the ospfv3-under-FourHundredGigE subtree
has full IV/SR/TE/RS depth (RS over 24 of the 99 range leaves;
the remaining 75 range leaves and the enumeration classes keep
IV/SR/TE depth only). Next frontiers: the remaining deferred
protocol-under-FourHundredGigE subtrees (isis, then ip/ipv6),
the other interface list types, cross-family compositions
tranche 2+, or the held B1 library extension. Blockers
unchanged (B1, VRF_DEF_MUST, NO_RENDERER); reserved pools stay
holdout-only; no training launched by this tranche, $0 spend.
