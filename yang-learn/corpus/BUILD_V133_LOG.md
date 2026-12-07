# Corpus v133 build log — DEPTH tranche 130 (RS, ipv6-under-FiftyGigabitEthernet profiles)

Plan: `yang-learn/CORPUS_V133_PLAN.md` (commit bcca93db, committed
BEFORE any v133 generation). Built 2026-12-07 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v132 completed IV/SR/TE depth over the
ipv6-under-FiftyGigabitEthernet subtree; this tranche supplies
the RS profiles deferred there, mirroring v123's
ipv6-under-FortyGigabitEthernet RS tranche with the list type
changed.

Generator: `gen_corpus_v133.py` (adapted from gen_corpus_v123.py;
disclosed adaptations: FortyGigabitEthernet → FiftyGigabitEthernet
in all rule-leaf paths, profile ids P447–P452 train / P453/P454
holdout continuing the global sequence, part name rs_50ipv6,
finalize base-file set extended with the v123–v132 additions,
v133 ids/groups/origins, blockers text updated with the v124
probe's 62 NO-GO FiftyGigabitEthernet classes). Rule predicates,
thresholds and question values are carried from v123 unchanged
where the leaf matches — the 10 range leaves were re-verified in
the v132 `classes()` table 2026-12-07 before generation: exactly
12 classes (10 range / 2 enumeration), all present, ranges as in
the plan §1, must/when-free by the v132 class filter (10 range
leaves used as RS rules under the v83/v103/v123 small-supply
pattern — leaves reused across profiles with different
predicates, never within one profile; the remaining 2 enumeration
classes keep v132 IV/SR/TE depth only). Instance incorporation
(disclosed in the plan §1/§2): the v132 supply adds one range
leaf with no v122 counterpart, `ospf/process/instance` (0..31);
P448 rule (4) (exactly 1, replacing transmit-delay exactly 5),
P451 rule (2) (at least 2, replacing retransmit-interval at
least 5) and holdout P453 rule (3) (multiple of 5, replacing
priority multiple of 5) are re-targeted to it, all values inside
0..31, within-profile leaf-disjointness preserved. The adapted
generator was diffed against gen_corpus_v123.py (normalizing the
renamed tokens) before any generation: the only differences are
the intended version/scope/count changes above, the new P_J leaf,
and the three disclosed instance re-targets. No generator
bring-up fixes were needed; all files passed py_compile before
any generation.

Baseline (counted on disk 2026-12-07, manifest accounting):
train 136,075 / dev 7,082 / holdouts 20,185; coverage 75,134 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — holdout-v133 (generated FIRST)

Generator: `gen_corpus_v133.py holdout`. Reservations: profiles
P453/P454 only.

- generated **120**: RS 120 (2 profiles × 4 rules × 15 questions)
- prompt-overlap drops **0**
- final **120**: split held_out_v133
- independent verification `verify_v133_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v133.py`, `verify_v133_holdout.py`,
`verify_v133_rs.py` and `verify_v133_common.py` were written
after the plan commit bcca93db and are committed with this batch
(same as v20–v132 practice); no v133 generation preceded the plan
commit.

## Batch 2 — RS (`rs_50ipv6`)

Generator: `gen_corpus_v133.py rs_50ipv6`. Profiles P447–P452.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts allowed
  228 / not_allowed 132 (v123: 227 / 133 — the delta is the
  three disclosed process/instance re-targets)
- independent verification `verify_v133_rs.py`: **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: 0 (RS records carry no yangson arbitration —
  profile rules, `validation: {tool: none}`, the v23–v132 RS
  precedent)
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche — IV/SR/TE
  depth over these classes landed in v132; PM breadth exhausted
  at v21; PV NO_RENDERER

## Finalize (2026-12-07)

`gen_corpus_v133.py finalize` assembled the RS part (360) into
`train_v133_additions.jsonl` (**335**) and
`dev_v133_additions.jsonl` (**25**) and wrote
`manifest_v133_addendum.json`. By family: train = RS 335;
dev = RS 25.

Strict coverage (v3_coverage.py accounting, file set = v132 set
+ v133 train/dev additions): **75,134 raw / 39,775 normalized**
(of 154,052 / 68,248 eligible; 75,134 raw = 97.5% of the
77,026-path 50% goal) — **flat vs v132**, as planned: every RS
rule-target leaf was already evidenced by v132; the tranche is
depth, not breadth.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v133 (gated in-generator; independently verified by
verify_v133_holdout.py / verify_v133_rs.py, all 0 errors). Git
freeze check: the v133 commits (plan bcca93db, batches e368d514
/ 9a5960f8 and this finalize) touch only v133 files — no
v1–v132 corpus file, generator, or the scoped library was
modified.

Corpus totals after v133: **train 136,075 + 335 = 136,410**;
dev 7,082 + 25 = 7,107; holdouts 20,185 + 120 = 20,305.

MILESTONE: with v133 the ipv6-under-FiftyGigabitEthernet subtree
has full IV/SR/TE/RS depth (RS over all 10 range leaves,
including the new process/instance leaf; the 2 enumeration
classes keep IV/SR/TE depth only), and with it every protocol
subtree deferred in v124 has full depth (ospfv3 v126/v127, isis
v128/v129, ip v130/v131, ipv6 v132/v133). Next frontiers: the
other interface list types, cross-family compositions tranche
2+, or the held B1 library extension. Blockers unchanged (B1,
VRF_DEF_MUST, NO_RENDERER); reserved pools stay holdout-only;
training held, $0 spend.
