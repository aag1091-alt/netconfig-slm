# Corpus v286 build log — DEPTH tranche 283 (RS, Port-channel-subinterface profiles, sixth pass)

Plan: `yang-learn/CORPUS_V286_PLAN.md` (commit d8957a8fa,
committed BEFORE any v286 generation). Built 2026-12-14 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex
acts as coordinator/reviewer on the Muse Board; generation
never waits on the board. v281 supplied RS over the first 24
selected range classes of the v280 supply, v282 over the
next 24, v283 over a further 24, v284 over a further 24 and
v285 over a further 24; this tranche is the sixth RS pass over
the next 24 distinct range classes of the same supply (disjoint
from v281's, v282's, v283's, v284's and v285's 120 by
construction), following the standard RS shape: 6 train
profiles × 4 rules × 15 questions over 24 distinct leaves,
every leaf in exactly 1 train profile, 4 distinct leaves
within every profile. Selection for this pass is the v285
selection rule carried unchanged (disclosed in plan §1): in
`classes()` table order, single (non-union) ranges of width ≥6,
admitting prompt nouns whose digits are protocol-inherent
(v3, md5, ipv6, l2 — spelled as in the schema; the ospfv3 RS
tranches are the precedent), excluding the width-2
`ip/igmp/version` leaf, the 6 multi-range private-vlan leaves
and the typedef-chained cos/exp leaves at plan time. This
tranche launches NO training, spends $0, and publishes nothing
to Hugging Face — its records land in later snapshots.

Generator: `gen_corpus_v286.py` (adapted from
gen_corpus_v285.py; disclosed adaptations in
CORPUS_V286_PLAN.md §3: version v285 → v286, profile ids
P1063–P1068/P1069/P1070 → P1071–P1076 train / P1077/P1078
holdout, part name rs_pcsub unchanged, the 24 v285 source
paths replaced with the 24 sixth-pass range-class paths and
the §2 profile design authored for those ranges, finalize
base-file set extended through v285, coverage dir v285cov →
v286cov, tranche 282 → 283, RS precedent lists extended
through v285, finalize blocker text updated for the sixth
RS pass). The adapted generator was diffed against
gen_corpus_v285.py (normalizing the renamed tokens) before
any generation; the only differences are the intended
version/profile changes above.
The class derivation was re-run pre-generation on
2026-12-14 (derive_v286.py in hidden_files/v286probe/):
exactly 285 classes (238 range / 47 enumeration), 187
SR/TE-eligible, 0 PRE_EXCLUDED, all 24 selected range paths
present in the wide facts with types identical to plan §1,
must/when-free, present in the v280 records, none among
the 120 v281–v285 RS leaves, and the 24 are exactly the next
24 eligible classes in table order after the v285 selection
— ALL_CLASSES_OK True. All files passed py_compile before
any generation.

Baseline (counted on disk 2026-12-14, manifest accounting):
train 203,444 / dev 12,895 / holdouts 40,607; coverage 75,194
raw / 39,780 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v286 (generated FIRST)

Generator: `gen_corpus_v286.py holdout`. Reservations: profiles
P1077/P1078 only.

- generated **120**: RS 120 (P1077 60 / P1078 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v286
- independent verification `verify_v286_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v286.py`, `verify_v286_common.py`,
`verify_v286_holdout.py` and `verify_v286_rs.py` were written
after the plan commit d8957a8fa and are committed with this
batch (same as v20–v285 practice); no v286 generation preceded
the plan commit.

## Batch 2 — RS (`rs_pcsub`)

Generator: `gen_corpus_v286.py rs_pcsub`. Profiles
P1071–P1076.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts
  allowed 228 / not_allowed 132
- independent verification `verify_v286_rs.py`: **360 checked,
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

- additions: train +335 / dev +25; holdout-v286 120
- corpus total after v286: **train 203,779** / dev 12,920 /
  holdouts 40,727
- coverage (strict, v3_coverage.py accounting): before v286
  75,194 raw / 39,780 normalized → after v286 additions
  **75,194 raw / 39,780 normalized** (flat — every RS
  rule-target leaf was already evidenced by v280; 97.6% of
  the 77,026 goal). This tranche's gain is RS depth over
  24 further classes, reported as such.
- manifest: `corpus/manifest_v286_addendum.json`
- git freeze check: no v1–v285 corpus file modified by this
  build (all v286 work in new files)
- MILESTONE: with v286 the Port-channel-subinterface tree has
  RS depth over 144 of the 238 v280 range classes cumulatively
  (24 each in v281, v282, v283, v284, v285 and here); the other
  94 range classes and the 47 enumeration classes keep their
  v280 IV/SR/TE depth. The remaining range classes are further
  passes under this tranche's selection rule (the bulk are
  ospfv3-subtree classes, now admitted), the width-2 /
  multi-range / typedef-chained leaves (excluded until a
  rule covers them), then cross-family compositions;
  L2LISP-subinterface / MFR-subinterface remain blocked
  (companion parents are reserved holdout lists).
