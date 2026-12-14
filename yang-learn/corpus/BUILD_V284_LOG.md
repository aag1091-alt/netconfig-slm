# Corpus v284 build log — DEPTH tranche 281 (RS, Port-channel-subinterface profiles, fourth pass)

Plan: `yang-learn/CORPUS_V284_PLAN.md` (commit e838de591,
committed BEFORE any v284 generation). Built 2026-12-14 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex
acts as coordinator/reviewer on the Muse Board; generation
never waits on the board. v281 supplied RS over the first 24
selected range classes of the v280 supply, v282 over the
next 24 and v283 over a further 24; this tranche is the fourth
RS pass over the next 24 distinct range classes of the same
supply (disjoint from v281's, v282's and v283's 72 by
construction), following the standard RS shape: 6 train
profiles × 4 rules × 15 questions over 24 distinct leaves,
every leaf in exactly 1 train profile, 4 distinct leaves
within every profile. Selection for this pass is the fresh
methodology call the v283 log called for (disclosed in plan
§1): in `classes()` table order, single (non-union) ranges of
width ≥6, admitting prompt nouns whose digits are
protocol-inherent (v3, md5, ipv6, l2 — spelled as in the
schema; the ospfv3 RS tranches are the precedent), excluding
the width-2 `ip/igmp/version` leaf, the 6 multi-range
private-vlan leaves and the typedef-chained cos/exp leaves at
plan time. This tranche launches NO training, spends $0, and
publishes nothing to Hugging Face — its records land in later
snapshots.

Generator: `gen_corpus_v284.py` (adapted from
gen_corpus_v283.py; disclosed adaptations in
CORPUS_V284_PLAN.md §3: version v283 → v284, profile ids
P1047–P1052/P1053/P1054 → P1055–P1060 train / P1061/P1062
holdout, part name rs_pcsub unchanged, the 24 v283 source
paths replaced with the 24 fourth-pass range-class paths and
the §2 profile design authored for those ranges, finalize
base-file set extended through v283, coverage dir v283cov →
v284cov, tranche 280 → 281, RS precedent lists extended
through v283, finalize blocker text updated for the fourth
RS pass). The adapted generator was diffed against
gen_corpus_v283.py (normalizing the renamed tokens) before
any generation; the only differences are the intended
version/profile changes above.
The class derivation was re-run pre-generation on
2026-12-14 (derive_v284.py in hidden_files/v284probe/):
exactly 285 classes (238 range / 47 enumeration), 187
SR/TE-eligible, 0 PRE_EXCLUDED, all 24 selected range paths
present in the wide facts with types identical to plan §1,
must/when-free, present in the v280 records, and none among
the 72 v281–v283 RS leaves — ALL_CLASSES_OK True. All files
passed py_compile before any generation.

Baseline (counted on disk 2026-12-14, manifest accounting):
train 202,774 / dev 12,845 / holdouts 40,367; coverage 75,194
raw / 39,780 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v284 (generated FIRST)

Generator: `gen_corpus_v284.py holdout`. Reservations: profiles
P1061/P1062 only.

- generated **120**: RS 120 (P1061 60 / P1062 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v284
- independent verification `verify_v284_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v284.py`, `verify_v284_common.py`,
`verify_v284_holdout.py` and `verify_v284_rs.py` were written
after the plan commit e838de591 and are committed with this
batch (same as v20–v283 practice); no v284 generation preceded
the plan commit.

## Batch 2 — RS (`rs_pcsub`)

Generator: `gen_corpus_v284.py rs_pcsub`. Profiles
P1055–P1060.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts
  allowed 228 / not_allowed 132
- independent verification `verify_v284_rs.py`: **360 checked,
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

- additions: train +335 / dev +25; holdout-v284 120
- corpus total after v284: **train 203,109** / dev 12,870 /
  holdouts 40,487
- coverage (strict, v3_coverage.py accounting): before v284
  75,194 raw / 39,780 normalized → after v284 additions
  **75,194 raw / 39,780 normalized** (flat — every RS
  rule-target leaf was already evidenced by v280; 97.6% of
  the 77,026 goal). This tranche's gain is RS depth over
  24 further classes, reported as such.
- manifest: `corpus/manifest_v284_addendum.json`
- git freeze check: no v1–v283 corpus file modified by this
  build (all v284 work in new files)
- MILESTONE: with v284 the Port-channel-subinterface tree has
  RS depth over 96 of the 238 v280 range classes cumulatively
  (24 each in v281, v282, v283 and here); the other 142 range
  classes and the 47 enumeration classes keep their v280
  IV/SR/TE depth. The remaining range classes are further
  passes under this tranche's selection rule (the bulk are
  ospfv3-subtree classes, now admitted), the width-2 /
  multi-range / typedef-chained leaves (excluded until a
  rule covers them), then cross-family compositions;
  L2LISP-subinterface / MFR-subinterface remain blocked
  (companion parents are reserved holdout lists).
  Blockers otherwise unchanged (B1, VRF_DEF_MUST,
  NO_RENDERER); reserved pools stay holdout-only; training
  held for this tranche, $0 spend.
