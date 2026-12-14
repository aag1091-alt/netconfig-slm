# Corpus v289 build log — DEPTH tranche 286 (RS, Port-channel-subinterface profiles, ninth pass)

Plan: `yang-learn/CORPUS_V289_PLAN.md` (commit e8efda495,
committed BEFORE any v289 generation). Built 2026-12-14 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex
acts as coordinator/reviewer on the Muse Board; generation
never waits on the board. v281 supplied RS over the first 24
selected range classes of the v280 supply, v282 over the
next 24, v283 over a further 24, v284 over a further 24, v285
over a further 24, v286 over a further 24, v287 over a
further 24 and v288 over a further 24; this tranche is the ninth RS pass over the next
24 distinct range classes of the same supply (disjoint from
v281's, v282's, v283's, v284's, v285's, v286's, v287's and v288's 192
by construction), following the standard RS shape: 6 train
profiles × 4 rules × 15 questions over 24 distinct leaves,
every leaf in exactly 1 train profile, 4 distinct leaves
within every profile. Selection for this pass is the v288
selection rule carried unchanged (disclosed in plan §1): in
`classes()` table order, single (non-union) ranges of width
≥6, admitting prompt nouns whose digits are protocol-inherent
or schema-inherent list-position suffixes (v3, md5, ipv6, l2,
precedence-value1..8 — spelled as in the schema; the ospfv3 RS
tranches are the precedent), excluding the width-2
`ip/igmp/version` leaf, the 6 multi-range private-vlan leaves
and the typedef-chained cos/exp leaves at plan time. The
eight precedence-value leaves (uint8 0..7) carry cap/floor/
exactly rules only in this tranche — no multiple predicate is
authored over a 0..7 leaf (plan §1). This
tranche launches NO training, spends $0, and publishes
nothing to Hugging Face — its records land in later snapshots.

Generator: `gen_corpus_v289.py` (adapted from
gen_corpus_v288.py; disclosed adaptations in
CORPUS_V289_PLAN.md §3: version v288 → v289, profile ids
P1087–P1092/P1093/P1094 → P1095–P1100 train / P1101/P1102
holdout, part name rs_pcsub unchanged, the 24 v288 source
paths replaced with the 24 ninth-pass range-class paths
and the §2 profile design authored for those ranges,
finalize base-file set extended through v288, coverage dir
v288cov → v289cov, tranche 285 → 286, RS precedent lists
extended through v288, finalize blocker text updated for
the ninth RS pass). The adapted generator was diffed
against gen_corpus_v288.py (normalizing the renamed tokens)
before any generation; the only differences are the intended
version/profile changes above.
The class derivation was re-run pre-generation on
2026-12-14 (derive_v289.py in hidden_files/v289probe/):
exactly 285 classes (238 range / 47 enumeration), 187
SR/TE-eligible, 0 PRE_EXCLUDED, all 24 selected range paths
present in the wide facts with types identical to plan §1,
must/when-free, present in the v280 records, none among
the 192 v281–v288 RS leaves, and the 24 are exactly the next
24 eligible classes in table order after the v288 selection
— ALL_CLASSES_OK True. All files passed py_compile before
any generation.

Baseline (counted on disk 2026-12-14, manifest accounting):
train 204,449 / dev 12,970 / holdouts 40,967; coverage 75,194
raw / 39,780 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v289 (generated FIRST)

Generator: `gen_corpus_v289.py holdout`. Reservations: profiles
P1101/P1102 only.

- generated **120**: RS 120 (P1101 60 / P1102 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v289
- independent verification `verify_v289_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v289.py`, `verify_v289_common.py`,
`verify_v289_holdout.py` and `verify_v289_rs.py` were written
after the plan commit e8efda495 and are committed with this
batch (same as v20–v288 practice); no v289 generation preceded
the plan commit.

## Batch 2 — RS (`rs_pcsub`)

Generator: `gen_corpus_v289.py rs_pcsub`. Profiles
P1095–P1100.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts
  allowed 226 / not_allowed 134
- independent verification `verify_v289_rs.py`: **360 checked,
  0 errors** (first run clean)
- holdout re-verified after the train part landed:
  **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: **0** (RS records carry no yangson arbitration;
  base ranges are pyang facts from the v280 classes() table)
- prompt dedupes: **0** (holdout 0, RS 0)
- relabels: 0; padding: none
- IV / SR/TE / PM / PV: not generated in this tranche — RS
  only; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +335 / dev +25; holdout-v289 120
- corpus total after v289: **train 204,784** / dev 12,995 /
  holdouts 41,087
- coverage (strict, v3_coverage.py accounting): before v289
  75,194 raw / 39,780 normalized → after v289 additions
  **75,194 raw / 39,780 normalized** (flat — every RS
  rule-target leaf was already evidenced by v280; 97.6% of
  the 77,026 goal). This tranche's gain is RS depth over
  24 further classes, reported as such.
- manifest: `corpus/manifest_v289_addendum.json`
- git freeze check: no v1–v288 corpus file modified by this
  build (all v289 work in new files)
- MILESTONE: with v289 the Port-channel-subinterface tree has
  RS depth over 216 of the 238 v280 range classes cumulatively
  (24 each in v281, v282, v283, v284, v285, v286, v287, v288 and
  here); the other 22 range classes and the 47 enumeration
  classes keep their v280 IV/SR/TE depth. The remaining range
  classes are one further partial pass under this tranche's
  selection rule (4 remain eligible — srr-queue share
  weight2/weight3/weight4 and the switchport priority extend
  cos leaf, a smaller-than-standard tranche shape), the
  width-2 / multi-range / typedef-chained leaves (18, excluded
  until a rule covers them), then cross-family compositions;
  L2LISP-subinterface / MFR-subinterface remain blocked
  (companion parents are reserved holdout lists).
