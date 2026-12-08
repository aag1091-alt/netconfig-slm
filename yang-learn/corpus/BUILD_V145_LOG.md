# Corpus v145 build log — DEPTH tranche 142 (RS, /native/interface/FourHundredGigE interface-native profiles)

Plan: `yang-learn/CORPUS_V145_PLAN.md` (commit 6e7f9032, committed
BEFORE any v145 generation). Built 2026-12-07 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v144 completed IV/SR/TE depth over the
FourHundredGigE interface-native subtrees; this tranche supplies
the RS profiles deferred there, mirroring v135's
TwoHundredGigE RS tranche with the list type changed. The
full-corpus training run on the corrected v143 snapshot was
launched at Avinash's word on 2026-12-07 and proceeds
separately; this tranche launches NO training, spends $0, and
publishes nothing to Hugging Face.

Generator: `gen_corpus_v145.py` (adapted from gen_corpus_v135.py;
disclosed adaptations: TwoHundredGigE → FourHundredGigE in all
rule-leaf paths, profile ids P495–P500 train / P501/P502 holdout
continuing the global sequence, part name rs_400g, finalize
base-file set extended with the v135–v144 additions, v145
ids/groups/origins, blockers text updated with the v144 probe's
61 NO-GO FourHundredGigE classes, and the validation-method list
extended with v135–v143; the ONE disclosed leaf substitution is
carried from v135 unchanged: the v125 rule leaf
`cts/manual/policy/static/sgt` does not exist under
FourHundredGigE (the whole cts subtree is absent, v144 plan §1),
so P496 rule (1) stays re-targeted to
`mpls/traffic-eng/administrative-weight` (uint32 0..4294967295)
keeping the cap-32768 predicate and question values, all inside
the leaf's range). Rule predicates, thresholds and question
values are otherwise carried from v135 unchanged — the 24 rule
leaves were re-verified before generation, twice: in the v144
probe result (probe_v144_result.json, checked this run: 111
interface-native GO classes, 84 range / 27 enumeration, all 24
chosen paths present, ranges as in the plan §1) and by re-running
the v144 generator's `classes()` derivation this run (exactly
111 classes, 84 range / 27 enumeration, matching). The adapted
generator was diffed against gen_corpus_v135.py (normalizing the
renamed tokens) before any generation: the only differences are
the intended version/scope changes above and the disclosed
substitution. No generator bring-up fixes were needed; all files
passed py_compile before any generation.

Baseline (counted on disk 2026-12-07, manifest accounting):
train 143,312 / dev 7,558 / holdouts 22,281; coverage 75,134 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — holdout-v145 (generated FIRST)

Generator: `gen_corpus_v145.py holdout`. Reservations: profiles
P501/P502 only.

- generated **120**: RS 120 (2 profiles × 4 rules × 15 questions)
- prompt-overlap drops **0**
- final **120**: split held_out_v145
- independent verification `verify_v145_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v145.py`, `verify_v145_holdout.py`,
`verify_v145_rs.py` and `verify_v145_common.py` were written
after the plan commit 6e7f9032 and are committed with this batch
(same as v20–v144 practice); no v145 generation preceded the plan
commit.

## Batch 2 — RS (`rs_400g`)

Generator: `gen_corpus_v145.py rs_400g`. Profiles P495–P500.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts allowed
  231 / not_allowed 129 (identical counts to v135's RS batch, as
  expected — same predicates and question values, new list type)
- independent verification `verify_v145_rs.py`: **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: 0 (RS records carry no yangson arbitration —
  profile rules, `validation: {tool: none}`, the v23–v143 RS
  precedent)
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche —
  IV/SR/TE depth over these classes landed in v144; PM breadth
  exhausted at v21; PV NO_RENDERER

## Finalize (2026-12-07)

`gen_corpus_v145.py finalize` assembled the RS part (360) into
`train_v145_additions.jsonl` (**335**) and
`dev_v145_additions.jsonl` (**25**) and wrote
`manifest_v145_addendum.json`. By family: train = RS 335;
dev = RS 25.

Strict coverage (v3_coverage.py accounting, file set = v144 set
+ v145 train/dev additions): **75,134 raw / 39,775 normalized**
(of 154,052 / 68,248 eligible; 75,134 raw = 97.5% of the
77,026-path 50% goal) — **flat vs v144**, as planned: every RS
rule-target leaf was already evidenced by v144; the tranche is
depth, not breadth.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v145 (gated in-generator; independently verified by
verify_v145_holdout.py / verify_v145_rs.py, all 0 errors). Git
freeze check: the v145 commits (plan 6e7f9032, batches cd684b5d
/ b6765034 and this finalize) touch only v145 files — no
v1–v144 corpus file, generator, or the scoped library was
modified. (The tinker-v143 training logs changing in the
working tree belong to the separately launched full-corpus
training run, not to this tranche.)

Corpus totals after v145: **train 143,312 + 335 = 143,647**;
dev 7,558 + 25 = 7,583; holdouts 22,281 + 120 = 22,401.

MILESTONE: with v145 the FourHundredGigE interface-native
subtrees have full IV/SR/TE/RS depth (RS over 24 of the 84
range leaves, incl. the substituted mpls traffic-eng
administrative-weight leaf; the remaining 60 range leaves and
the enumeration classes keep IV/SR/TE depth only). Next
frontiers: the deferred protocol-under-FourHundredGigE
subtrees (ospfv3 first, the v95/v106/v116/v126/v136 order),
the remaining interface list types, cross-family compositions
tranche 2+, or the held B1 library extension. Blockers
unchanged (B1, VRF_DEF_MUST, NO_RENDERER); reserved pools stay
holdout-only; no training launched by this tranche, $0 spend.
