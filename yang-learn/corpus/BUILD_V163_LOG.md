# Corpus v163 build log — DEPTH tranche 160 (RS, ipv6-under-FastEthernet profiles)

Plan: `yang-learn/CORPUS_V163_PLAN.md` (commit bf06ef5ac, committed
BEFORE any v163 generation). Built 2026-12-08 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v162 completed IV/SR/TE depth over the
ipv6-under-FastEthernet subtree; this tranche supplies the
RS profiles deferred there, mirroring v113's
ipv6-under-TenGigabitEthernet RS tranche with the list type changed.
This tranche launches NO training, spends $0, and publishes
nothing to Hugging Face — its records land in later snapshots.

Generator: `gen_corpus_v163.py` (adapted from gen_corpus_v113.py;
disclosed adaptations: TenGigabitEthernet → FastEthernet in all
9 rule-leaf paths, profile ids P567–P572 train / P573/P574
holdout continuing the global sequence, part name rs_tipv6 →
rs_feipv6, scenario-group prefixes rs163/hrs163, finalize
base-file set extended with the v114–v162 additions, v163
ids/groups/origins, tranche 110 → 160, blockers text updated
with the v154 probe's 63 NO-GO FastEthernet classes and the
ospfv3/isis repeat notes, validation-method list extended with
v113–v161). Rule predicates, thresholds and question values are
carried from v113 unchanged — the 9 leaves were re-verified in
the v162 `classes()` table 2026-12-08 before generation: all
present (derivation re-run this run: exactly 11 classes, 9 range
/ 2 enumeration; the 9 rule-leaf paths match the chosen set
exactly), ranges identical to the v113 §1 values after list-type
normalization, all range kind, must/when-free by the v162 class
filter. The adapted generator was diffed against
gen_corpus_v113.py (normalizing the renamed tokens) before any
generation: the only differences are the intended
version/scope/count changes above. No generator bring-up fixes
were needed; all files passed py_compile before any generation.

Baseline (counted on disk 2026-12-08, manifest accounting):
train 152,530 / dev 8,266 / holdouts 25,001; coverage 75,143 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — holdout-v163 (generated FIRST)

Generator: `gen_corpus_v163.py holdout`. Reservations: profiles
P573/P574 only.

- generated **120**: RS 120 (2 profiles × 4 rules × 15 questions)
- prompt-overlap drops **0**
- final **120**: split held_out_v163
- independent verification `verify_v163_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v163.py`, `verify_v163_holdout.py`,
`verify_v163_rs.py` and `verify_v163_common.py` were written
after the plan commit bf06ef5ac and are committed with this batch
(same as v20–v162 practice); no v163 generation preceded the plan
commit.

## Batch 2 — RS (`rs_feipv6`)

Generator: `gen_corpus_v163.py rs_feipv6`. Profiles P567–P572.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts allowed
  227 / not_allowed 133
- independent verification `verify_v163_rs.py`: **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: 0 (RS records carry no yangson arbitration —
  profile rules, `validation: {tool: none}`, the v23–v161 RS
  precedent)
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche —
  IV/SR/TE depth over these classes landed in v162; PM breadth
  exhausted at v21; PV NO_RENDERER

## Finalize (2026-12-08)

`gen_corpus_v163.py finalize` assembled the RS part (360) into
`train_v163_additions.jsonl` (**335**) and
`dev_v163_additions.jsonl` (**25**) and wrote
`manifest_v163_addendum.json`. By family: train = RS 335;
dev = RS 25.

Strict coverage (v3_coverage.py accounting, file set = v162 set
+ v163 train/dev additions): **75,143 raw / 39,775 normalized**
(of 154,052 / 68,248 eligible; 75,143 raw = 97.5% of the
77,026-path 50% goal) — **flat vs v162**, as planned: every RS
rule-target leaf was already evidenced by v162; the tranche is
depth, not breadth.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v163 (gated in-generator; independently verified by
verify_v163_holdout.py / verify_v163_rs.py, all 0 errors). Git
freeze check: the v163 commits (plan bf06ef5ac, batches
fd7c7dc83 / de831cfef and this finalize) touch only v163 files —
no v1–v162 corpus file, generator, or the scoped library was
modified. (The tinker-v143 training logs changing in the
working tree belong to the separately launched full-corpus
training run, not to this tranche.)

Corpus totals after v163: **train 152,530 + 335 = 152,865**;
dev 8,266 + 25 = 8,291; holdouts 25,001 + 120 = 25,121.

MILESTONE: with v163 the ipv6-under-FastEthernet subtree
has full IV/SR/TE/RS depth (RS over all 9 range leaves; the
remaining 2 enumeration classes keep IV/SR/TE depth only), and
with it every protocol subtree deferred in v154 (ospfv3, isis,
ip, ipv6 under FastEthernet) is complete — the FastEthernet
interface-type map is at full depth. Next frontiers: the
remaining interface list types, cross-family compositions
tranche 2+, or the held B1 library extension. Blockers
unchanged (B1, VRF_DEF_MUST, NO_RENDERER); reserved pools stay
holdout-only; no training launched by this tranche, $0 spend.
