# Corpus v281 build log — DEPTH tranche 278 (RS, Port-channel-subinterface profiles)

Plan: `yang-learn/CORPUS_V281_PLAN.md` (commit f26a47424,
committed BEFORE any v281 generation; one §1 type correction,
packet-size uint16 → uint32, commit 24ca46d83, also before any
generation). Built 2026-12-14 by the hourly self-check
(netconfig-dataset-hourly-progress) under Avinash's standing
direction as clarified 2026-12-02: dataset generation runs
freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never
waits on the board. v280 completed the
Port-channel-subinterface IV/SR/TE depth under the
companion-state extension and deferred RS to this tranche.
This tranche supplies RS over 24 selected range classes of
the v280 supply (the other 214 range classes and the 47
enumeration classes are not RS targets here and keep their
v280 depth), following the standard RS shape: 6 train
profiles × 4 rules × 15 questions over 24 distinct leaves,
every leaf in exactly 1 train profile, 4 distinct leaves
within every profile. This tranche launches NO training,
spends $0, and publishes nothing to Hugging Face — its
records land in later snapshots.

Generator: `gen_corpus_v281.py` (adapted from
gen_corpus_v279.py; disclosed adaptations in
CORPUS_V281_PLAN.md §3: scope ATM-ACRsubinterface ATM-ACR →
Port-channel-subinterface Port-channel, version v279 → v281,
supply v278 → v280, profile ids P1023–P1028/P1029/P1030 →
P1031–P1036 train / P1037/P1038 holdout, part name
rs_atmacrsub → rs_pcsub, the 21 ATM-ACRsubinterface source
paths replaced with the 24 Port-channel-subinterface
range-class paths and the §2 profile design authored for the
Port-channel-subinterface ranges, finalize base-file set
extended through v280, coverage dir v279cov → v281cov,
tranche 276 → 278, RS precedent lists extended through
v279, finalize blocker text updated for the
Port-channel-subinterface slice of the v280 companion
probe). The adapted generator was diffed against
gen_corpus_v279.py (normalizing the renamed tokens) before
any generation: the only differences are the intended
version/scope/profile changes, the paths/profiles blocks,
the docstring and the finalize blocker text. The class
derivation was re-run pre-generation on 2026-12-14
(derive_v281.py in hidden_files/v281probe/): exactly 285
classes (238 range / 47 enumeration), 187 SR/TE-eligible,
0 PRE_EXCLUDED, all 24 selected range paths present in the
wide facts with types identical to plan §1, must/when-free,
and present in the v280 records — ALL_CLASSES_OK True. All
files passed py_compile before any generation.

Baseline (counted on disk 2026-12-14, manifest accounting):
train 201,769 / dev 12,770 / holdouts 40,007; coverage 75,194
raw / 39,780 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v281 (generated FIRST)

Generator: `gen_corpus_v281.py holdout`. Reservations: profiles
P1037/P1038 only.

- generated **120**: RS 120 (P1037 60 / P1038 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v281
- independent verification `verify_v281_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v281.py`, `verify_v281_common.py`,
`verify_v281_holdout.py` and `verify_v281_rs.py` were written
after the plan commit f26a47424 and are committed with this
batch (same as v20–v280 practice); no v281 generation preceded
the plan commit.

## Batch 2 — RS (`rs_pcsub`)

Generator: `gen_corpus_v281.py rs_pcsub`. Profiles
P1031–P1036.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts
  allowed 228 / not_allowed 132
- independent verification `verify_v281_rs.py`: **360 checked,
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

- additions: train +335 / dev +25; holdout-v281 120
- corpus total after v281: **train 202,104** / dev 12,795 /
  holdouts 40,127
- coverage (strict, v3_coverage.py accounting): before v281
  75,194 raw / 39,780 normalized → after v281 additions
  **75,194 raw / 39,780 normalized** (flat — every RS
  rule-target leaf was already evidenced by v280; 97.6% of
  the 77,026 goal). This tranche's gain is RS depth over
  24 classes, reported as such.
- manifest: `corpus/manifest_v281_addendum.json`
- git freeze check: no v1–v280 corpus file modified by this
  build (all v281 work in new files)
- MILESTONE: with v281 the Port-channel-subinterface tree has
  full IV/SR/TE/RS depth on the v280 probe map (285 GO
  classes, RS over 24 selected range classes; the other 214
  range classes and the 47 enumeration classes keep their
  v280 IV/SR/TE depth) — the twenty-ninth interface type
  completed and the first completed under the companion-state
  extension. Next frontier: cross-family compositions;
  L2LISP-subinterface / MFR-subinterface remain blocked
  (companion parents are reserved holdout lists).
  Blockers otherwise unchanged (B1, VRF_DEF_MUST,
  NO_RENDERER); reserved pools stay holdout-only; training
  held for this tranche, $0 spend.
