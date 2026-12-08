# Corpus v161 build log — DEPTH tranche 158 (RS, ip-under-FastEthernet profiles)

Plan: `yang-learn/CORPUS_V161_PLAN.md` (commit f7320ab43, committed
BEFORE any v161 generation). Built 2026-12-08 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v160 completed IV/SR/TE depth over the
ip-under-FastEthernet subtree; this tranche supplies the
RS profiles deferred there, mirroring v151's
ip-under-FourHundredGigE RS tranche with the list type changed.
This tranche launches NO training, spends $0, and publishes
nothing to Hugging Face — its records land in later snapshots.

Generator: `gen_corpus_v161.py` (adapted from gen_corpus_v151.py;
disclosed adaptations: FourHundredGigE → FastEthernet in all
24 rule-leaf paths, profile ids P559–P564 train / P565/P566
holdout continuing the global sequence, part name rs_400ip →
rs_feip, scenario-group prefixes rs161/hrs161, finalize
base-file set extended with the v151–v160 additions, v161
ids/groups/origins, tranche 148 → 158, blockers text updated
with the v154 probe's 63 NO-GO FastEthernet classes and the
v158 isis-authentication repeat note, validation-method list
extended with v151–v159). Rule predicates, thresholds and
question values are carried from v151 unchanged — the 24 leaves
were re-verified in the v160 `classes()` table 2026-12-08 before
generation: all present (derivation re-run this run: exactly
35 classes, 35 range / 0 enumeration; the 24 rule-leaf paths
match the chosen set exactly), ranges identical to the v151 §1
values after list-type normalization, all range kind,
must/when-free by the v160 class filter. The adapted generator
was diffed against gen_corpus_v151.py (normalizing the renamed
tokens) before any generation: the only differences are the
intended version/scope changes above. No generator bring-up
fixes were needed; all files passed py_compile before any
generation.

Baseline (counted on disk 2026-12-08, manifest accounting):
train 152,079 / dev 8,188 / holdouts 24,839; coverage 75,136 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — holdout-v161 (generated FIRST)

Generator: `gen_corpus_v161.py holdout`. Reservations: profiles
P565/P566 only.

- generated **120**: RS 120 (2 profiles × 4 rules × 15 questions)
- prompt-overlap drops **0**
- final **120**: split held_out_v161
- independent verification `verify_v161_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v161.py`, `verify_v161_holdout.py`,
`verify_v161_rs.py` and `verify_v161_common.py` were written
after the plan commit f7320ab43 and are committed with this batch
(same as v20–v160 practice); no v161 generation preceded the plan
commit.

## Batch 2 — RS (`rs_feip`)

Generator: `gen_corpus_v161.py rs_feip`. Profiles P559–P564.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts allowed
  231 / not_allowed 129 (identical counts to v151's RS batch, as
  expected — same predicates and question values, new list type)
- independent verification `verify_v161_rs.py`: **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: 0 (RS records carry no yangson arbitration —
  profile rules, `validation: {tool: none}`, the v23–v159 RS
  precedent)
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche —
  IV/SR/TE depth over these classes landed in v160; PM breadth
  exhausted at v21; PV NO_RENDERER

## Finalize (2026-12-08)

`gen_corpus_v161.py finalize` assembled the RS part (360) into
`train_v161_additions.jsonl` (**335**) and
`dev_v161_additions.jsonl` (**25**) and wrote
`manifest_v161_addendum.json`. By family: train = RS 335;
dev = RS 25.

Strict coverage (v3_coverage.py accounting, file set = v160 set
+ v161 train/dev additions): **75,136 raw / 39,775 normalized**
(of 154,052 / 68,248 eligible; 75,136 raw = 97.5% of the
77,026-path 50% goal) — **flat vs v160**, as planned: every RS
rule-target leaf was already evidenced by v160; the tranche is
depth, not breadth.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v161 (gated in-generator; independently verified by
verify_v161_holdout.py / verify_v161_rs.py, all 0 errors). Git
freeze check: the v161 commits (plan f7320ab43, batches
2a941652b / 26747abbc and this finalize) touch only v161 files —
no v1–v160 corpus file, generator, or the scoped library was
modified. (The tinker-v143 training logs changing in the
working tree belong to the separately launched full-corpus
training run, not to this tranche.)

Corpus totals after v161: **train 152,079 + 335 = 152,414**;
dev 8,188 + 25 = 8,213; holdouts 24,839 + 120 = 24,959.

MILESTONE: with v161 the ip-under-FastEthernet subtree
has full IV/SR/TE/RS depth (RS over 24 of 35 range leaves; the
remaining 11 range leaves keep IV/SR/TE depth only). Next
frontiers: the remaining deferred protocol-under-FastEthernet
subtree (ipv6, 11 GO classes), the other interface list types,
cross-family compositions tranche 2+, or the held B1 library
extension. Blockers unchanged (B1, VRF_DEF_MUST, NO_RENDERER);
reserved pools stay holdout-only; no training launched by this
tranche, $0 spend.
