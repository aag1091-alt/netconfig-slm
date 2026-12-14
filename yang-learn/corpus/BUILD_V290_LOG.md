# Corpus v290 build log — DEPTH tranche 287 (RS, Port-channel-subinterface profiles, tenth pass, final partial)

Plan: `yang-learn/CORPUS_V290_PLAN.md` (commit dfd991084,
committed BEFORE any v290 generation). Built 2026-12-14 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex
acts as coordinator/reviewer on the Muse Board; generation
never waits on the board. v281 supplied RS over the first 24
selected range classes of the v280 supply, v282 over the
next 24, v283 over a further 24, v284 over a further 24, v285
over a further 24, v286 over a further 24, v287 over a
further 24, v288 over a further 24 and v289 over a further
24; this tranche is the tenth and final RS pass over the last
4 distinct range classes of the same supply (disjoint from
v281's–v289's 216 by construction), following the RS shape
reduced to the supply: 1 train profile × 4 rules × 15
questions over 4 distinct leaves, every leaf in exactly 1
train profile, 4 distinct leaves within the profile — a
smaller-than-standard shape, disclosed in the plan (no leaf
reused and no ineligible leaf admitted to pad it to the
standard 360). Selection for this pass is the v289
selection rule carried unchanged (disclosed in plan §1): in
`classes()` table order, single (non-union) ranges of width
≥6, admitting prompt nouns whose digits are schema-inherent
list-position suffixes (weight2/weight3/weight4 — spelled as
in the schema; the v289 precedence-value RS tranche is the
precedent), excluding the width-2 `ip/igmp/version` leaf, the
6 multi-range private-vlan leaves and the 11 typedef-chained
cos/exp leaves at plan time. The switchport priority extend
cos leaf (uint8 0..7) carries cap/floor/exactly rules only in
this tranche — no multiple predicate is authored over a 0..7
leaf (plan §1). This tranche launches NO training, spends
$0, and publishes nothing to Hugging Face — its records land
in later snapshots.

Generator: `gen_corpus_v290.py` (adapted from
gen_corpus_v289.py; disclosed adaptations in
CORPUS_V290_PLAN.md §3: version v289 → v290, profile ids
P1095–P1100/P1101/P1102 → P1103 train / P1104 holdout, part
name rs_pcsub unchanged, the 24 v289 source paths replaced
with the 4 tenth-pass range-class paths and the §2 profile
design authored for those ranges, RS split quota 24 → 4,
finalize base-file set extended through v289, coverage dir
v289cov → v290cov, tranche 286 → 287, RS precedent lists
extended through v289, finalize blocker text updated for
the tenth (final partial) RS pass). The adapted generator
was diffed against gen_corpus_v289.py (normalizing the
renamed tokens) before any generation; the only differences
are the intended version/profile/shape changes above.
The class derivation was re-run pre-generation on
2026-12-14 (derive_v290.py in hidden_files/v290probe/):
exactly 285 classes (238 range / 47 enumeration), 187
SR/TE-eligible, 0 PRE_EXCLUDED, all 4 selected range paths
present in the wide facts with types identical to plan §1,
must/when-free, present in the v280 records, none among
the 216 v281–v289 RS leaves, and the 4 are exactly all the
eligible classes remaining in table order after the v289
selection — ALL_CLASSES_OK True. All files passed
py_compile before any generation.

Baseline (counted on disk 2026-12-14, manifest accounting):
train 204,784 / dev 12,995 / holdouts 41,087; coverage 75,194
raw / 39,780 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v290 (generated FIRST)

Generator: `gen_corpus_v290.py holdout`. Reservations: profile
P1104 only.

- generated **60**: RS 60 (P1104 60)
- prompt-overlap drops **0**
- final **60**: split held_out_v290
- independent verification `verify_v290_holdout.py`: **60
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v290.py`, `verify_v290_common.py`,
`verify_v290_holdout.py` and `verify_v290_rs.py` were written
after the plan commit dfd991084 and are committed with this
batch (same as v20–v289 practice); no v290 generation preceded
the plan commit.

## Batch 2 — RS (`rs_pcsub`)

Generator: `gen_corpus_v290.py rs_pcsub`. Profile P1103.

- generated **60**; prompt dedupes **0**
- final **60**: splits train 55 / dev 5 (exactly the split
  predicted in plan §3 for the reduced quota 4); verdicts
  allowed 38 / not_allowed 22
- independent verification `verify_v290_rs.py`: **60 checked,
  0 errors** (first run clean)
- holdout re-verified after the train part landed:
  **60 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: **0** (RS records carry no yangson arbitration;
  base ranges are pyang facts from the v280 classes() table)
- prompt dedupes: **0** (holdout 0, RS 0)
- relabels: 0; padding: none
- IV / SR/TE / PM / PV: not generated in this tranche — RS
  only; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +55 / dev +5; holdout-v290 60
- corpus total after v290: **train 204,839** / dev 13,000 /
  holdouts 41,147
- coverage (strict, v3_coverage.py accounting): before v290
  75,194 raw / 39,780 normalized → after v290 additions
  **75,194 raw / 39,780 normalized** (flat — every RS
  rule-target leaf was already evidenced by v280; 97.6% of
  the 77,026 goal). This tranche's gain is RS depth over
  4 further classes, reported as such.
- manifest: `corpus/manifest_v290_addendum.json`
- git freeze check: no v1–v289 corpus file modified by this
  build (all v290 work in new files)
- MILESTONE: with v290 the Port-channel-subinterface tree has
  RS depth over 220 of the 238 v280 range classes cumulatively
  (24 each in v281, v282, v283, v284, v285, v286, v287, v288,
  v289 and 4 here), and the eligible RS supply under the
  established selection rule is EXHAUSTED; the other 18 range
  classes and the 47 enumeration classes keep their v280
  IV/SR/TE depth. What remains: the width-2 / multi-range /
  typedef-chained leaves (18, excluded until a rule covers
  them), then cross-family compositions;
  L2LISP-subinterface / MFR-subinterface remain blocked
  (companion parents are reserved holdout lists).
