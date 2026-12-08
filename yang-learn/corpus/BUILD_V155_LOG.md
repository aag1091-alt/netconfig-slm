# Corpus v155 build log — DEPTH tranche 152 (RS, /native/interface/FastEthernet interface-native profiles)

Plan: `yang-learn/CORPUS_V155_PLAN.md` (commit 79cc44ab5, committed
BEFORE any v155 generation). Built 2026-12-08 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v154 completed IV/SR/TE depth over the
FastEthernet interface-native subtrees; this tranche supplies
the RS profiles deferred there, mirroring v145's
FourHundredGigE RS tranche with the list type changed and the
cts leaf restored (present under FastEthernet). This tranche
launches NO training, spends $0, and publishes nothing to
Hugging Face.

Generator: `gen_corpus_v155.py` (adapted from gen_corpus_v145.py;
disclosed adaptations: FourHundredGigE → FastEthernet in all
rule-leaf paths, profile ids P535–P540 train / P541/P542 holdout
continuing the global sequence, part name rs_fe, finalize
base-file set extended with the v145–v154 additions, v155
ids/groups/origins, blockers text updated with the v154 probe's
63 NO-GO FastEthernet classes, and the validation-method list
extended with v145–v153; the ONE disclosed leaf restoration:
the v145 rule leaf `mpls/traffic-eng/administrative-weight`
was itself a substitution for `cts/manual/policy/static/sgt`,
absent under FourHundredGigE — under FastEthernet the cts
subtree EXISTS (v154 plan §1), so P536 rule (1) is re-targeted
BACK to `cts/manual/policy/static/sgt` (uint16 2..65521)
keeping the cap-32768 predicate and question values, all inside
the leaf's range). Rule predicates, thresholds and question
values are otherwise carried from v145 unchanged — the 24 rule
leaves were re-verified before generation, twice: in the v154
probe result (probe_v154_result.json, checked this run: 113
interface-native GO classes, 86 range / 27 enumeration, all 24
chosen paths present, ranges as in the plan §1) and by re-running
the v154 generator's `classes()` derivation this run (exactly
113 classes, 86 range / 27 enumeration, matching). The adapted
generator was diffed against gen_corpus_v145.py (normalizing the
renamed tokens) before any generation: the only differences are
the intended version/scope changes above and the disclosed
restoration. Two string-literal repairs were made during
bring-up (manifest text edits before any generation; no rule
logic touched). All files passed py_compile before any
generation.

Baseline (counted on disk 2026-12-08, manifest accounting):
train 148,823 / dev 7,955 / holdouts 23,893; coverage 75,136 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — holdout-v155 (generated FIRST)

Generator: `gen_corpus_v155.py holdout`. Reservations: profiles
P541/P542 only.

- generated **120**: RS 120 (2 profiles × 4 rules × 15 questions)
- prompt-overlap drops **0**
- final **120**: split held_out_v155
- independent verification `verify_v155_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v155.py`, `verify_v155_holdout.py`,
`verify_v155_rs.py` and `verify_v155_common.py` were written
after the plan commit 79cc44ab5 and are committed with this batch
(same as v20–v154 practice); no v155 generation preceded the plan
commit.

## Batch 2 — RS (`rs_fe`)

Generator: `gen_corpus_v155.py rs_fe`. Profiles P535–P540.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts allowed
  231 / not_allowed 129 (identical counts to v145's RS batch, as
  expected — same predicates and question values, new list type)
- independent verification `verify_v155_rs.py`: **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: 0 (RS records carry no yangson arbitration —
  profile rules, `validation: {tool: none}`, the v23–v153 RS
  precedent)
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche —
  IV/SR/TE depth over these classes landed in v154; PM breadth
  exhausted at v21; PV NO_RENDERER

## Finalize (2026-12-08)

`gen_corpus_v155.py finalize` assembled the RS part (360) into
`train_v155_additions.jsonl` (**335**) and
`dev_v155_additions.jsonl` (**25**) and wrote
`manifest_v155_addendum.json`. By family: train = RS 335;
dev = RS 25.

Strict coverage (v3_coverage.py accounting, file set = v154 set
+ v155 train/dev additions): **75,136 raw / 39,775 normalized**
(of 154,052 / 68,248 eligible; 75,136 raw = 97.5% of the
77,026-path 50% goal) — **flat vs v154**, as planned: every RS
rule-target leaf was already evidenced by v154; the tranche is
depth, not breadth.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v155 (gated in-generator; independently verified by
verify_v155_holdout.py / verify_v155_rs.py, all 0 errors;
holdout re-verified after finalize: 120 checked, 0 errors). Git
freeze check: the v155 commits (plan 79cc44ab5, batches b2d23942
/ ee090280 and this finalize) touch only v155 files — no
v1–v154 corpus file, generator, or the scoped library was
modified. (The tinker-v143 training logs changing in the
working tree belong to the separately launched full-corpus
training run, not to this tranche.)

Corpus totals after v155: **train 148,823 + 335 = 149,158**;
dev 7,955 + 25 = 7,980; holdouts 23,893 + 120 = 24,013.

MILESTONE: with v155 the FastEthernet interface-native
subtrees have full IV/SR/TE/RS depth (RS over 24 of the 86
range leaves; the remaining 62 range leaves and the enumeration
classes keep IV/SR/TE depth only). Next frontiers: the deferred
protocol-under-FastEthernet subtrees (ospfv3 first), the
remaining interface list types, cross-family compositions
tranche 2+, or the held B1 library extension. Blockers
unchanged (B1, VRF_DEF_MUST, NO_RENDERER); reserved pools stay
holdout-only; no training launched by this tranche, $0 spend.
