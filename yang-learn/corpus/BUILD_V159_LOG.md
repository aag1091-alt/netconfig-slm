# Corpus v159 build log — DEPTH tranche 156 (RS, isis-under-FastEthernet profiles)

Plan: `yang-learn/CORPUS_V159_PLAN.md` (commit ceffdae98, committed
BEFORE any v159 generation). Built 2026-12-08 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v158 completed IV/SR/TE depth over the
isis-under-FastEthernet subtree; this tranche supplies the
RS profiles deferred there, mirroring v149's
isis-under-FourHundredGigE RS tranche with the list type changed.
This tranche launches NO training, spends $0, and publishes
nothing to Hugging Face — its records land in later snapshots.

Generator: `gen_corpus_v159.py` (adapted from gen_corpus_v149.py;
disclosed adaptations: FourHundredGigE → FastEthernet in all
24 rule-leaf paths, profile ids P551–P556 train / P557/P558
holdout continuing the global sequence, part name rs_400isis →
rs_feisis, scenario-group prefixes rs159/hrs159, finalize
base-file set extended with the v149–v158 additions, v159
ids/groups/origins, tranche 146 → 156, blockers text updated
with the v154 probe's 63 NO-GO FastEthernet classes and the
v156/v158 SR/TE notes, validation-method list extended with
v149–v157). Rule predicates, thresholds and question values are
carried from v149 unchanged — the 24 leaves were re-verified in
the v158 `classes()` table 2026-12-08 before generation: all
present (derivation re-run this run: exactly 42 classes, 24
range / 18 enumeration; the 24 rule-leaf paths match the range
set exactly), ranges identical to the v149 §1 values after
list-type normalization, all range kind, must/when-free by the
v158 class filter. The adapted generator was diffed against
gen_corpus_v149.py (normalizing the renamed tokens) before any
generation: the only differences are the intended
version/scope changes above. No generator bring-up fixes were
needed; all files passed py_compile before any generation.

Baseline (counted on disk 2026-12-08, manifest accounting):
train 151,268 / dev 8,110 / holdouts 24,595; coverage 75,136 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — holdout-v159 (generated FIRST)

Generator: `gen_corpus_v159.py holdout`. Reservations: profiles
P557/P558 only.

- generated **120**: RS 120 (2 profiles × 4 rules × 15 questions)
- prompt-overlap drops **0**
- final **120**: split held_out_v159
- independent verification `verify_v159_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v159.py`, `verify_v159_holdout.py`,
`verify_v159_rs.py` and `verify_v159_common.py` were written
after the plan commit ceffdae98 and are committed with this batch
(same as v20–v158 practice); no v159 generation preceded the plan
commit.

## Batch 2 — RS (`rs_feisis`)

Generator: `gen_corpus_v159.py rs_feisis`. Profiles P551–P556.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts allowed
  231 / not_allowed 129 (identical counts to v149's RS batch, as
  expected — same predicates and question values, new list type)
- independent verification `verify_v159_rs.py`: **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: 0 (RS records carry no yangson arbitration —
  profile rules, `validation: {tool: none}`, the v23–v157 RS
  precedent)
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche —
  IV/SR/TE depth over these classes landed in v158; PM breadth
  exhausted at v21; PV NO_RENDERER

## Finalize (2026-12-08)

`gen_corpus_v159.py finalize` assembled the RS part (360) into
`train_v159_additions.jsonl` (**335**) and
`dev_v159_additions.jsonl` (**25**) and wrote
`manifest_v159_addendum.json`. By family: train = RS 335;
dev = RS 25.

Strict coverage (v3_coverage.py accounting, file set = v158 set
+ v159 train/dev additions): **75,136 raw / 39,775 normalized**
(of 154,052 / 68,248 eligible; 75,136 raw = 97.5% of the
77,026-path 50% goal) — **flat vs v158**, as planned: every RS
rule-target leaf was already evidenced by v158; the tranche is
depth, not breadth.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v159 (gated in-generator; independently verified by
verify_v159_holdout.py / verify_v159_rs.py, all 0 errors). Git
freeze check: the v159 commits (plan ceffdae98, batches 78164fc7d
/ 5c24ec0fb and this finalize) touch only v159 files — no
v1–v158 corpus file, generator, or the scoped library was
modified. (The tinker-v143 training logs changing in the
working tree belong to the separately launched full-corpus
training run, not to this tranche.)

Corpus totals after v159: **train 151,268 + 335 = 151,603**;
dev 8,110 + 25 = 8,135; holdouts 24,595 + 120 = 24,715.

MILESTONE: with v159 the isis-under-FastEthernet subtree
has full IV/SR/TE/RS depth (RS over all 24 range leaves; the
18 enumeration classes keep IV/SR/TE depth only). Next
frontiers: the remaining deferred protocol-under-FastEthernet
subtrees (ip, then ipv6), the other interface list types,
cross-family compositions tranche 2+, or the held B1 library
extension. Blockers unchanged (B1, VRF_DEF_MUST, NO_RENDERER);
reserved pools stay holdout-only; no training launched by this
tranche, $0 spend.
