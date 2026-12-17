# Corpus v360 build log — LANE C staging (RS, router mpls v65 ground residue, FULL pass under the CURRENT selection rule)

Plan: staging `CORPUS_V360_PLAN.md` (written BEFORE any v360
generation). RS-only tranche over the v65 mpls ground — the
residue pass over ALL range classes remaining after the era RS
pass (v66), under the CURRENT selection rule (single non-union
range, width >= 6, not previously RS-covered; key-target and
choice-case classes COUNT as eligible — the era plain-only
convention NOT applied). STAGING MODE: nothing was written to
`yang-learn/corpus/` and no git commit/push was made; the
coordinator integrates, re-checks overlap vs the full corpus,
and commits.

## Derivation (machine-checked, hidden_files/v360probe/)

- derive_v360.py replicates the gen_corpus_v65.classes() filter
  over the pyang wide-facts cache (the v345/v349/v353/v357
  wide-facts-cache fallback; chain flags are not needed under
  the current rule): 106 classes = 93 range / 13 enumeration,
  matching the v65 plan §1 derivation (106 GO, NO_GO 10).
- Era RS coverage parsed from gen_corpus_v66.py P_* constants:
  34 distinct paths, all 34 present in the v65 table.
- Remaining range classes: 59. Eligible under the current rule:
  58. Rule-excluded: 1 —
  `/native/mpls/traffic-eng/ds-te/te-classes/te-class/class-type/type`
  (uint8 range 0..1, width 1 < 6).
- 58 rules x 15 = 870 RS records <= ~2,000 bound: NOT split.
- After this tranche the v65 mpls eligible RS supply is
  EXHAUSTED under the current rule (34 + 58 = 92 of 93 range
  classes; the 1 width-excluded range class and the 13
  enumeration classes keep v65 IV/SR/TE depth only).
- Profiles allocated from the on-disk highest committed profile
  P1786: train P1818–P1832 (15 profiles: 14 x 4 rules + 1 x 2
  rules = 58 rules), holdout P1833/P1834.
- Rule design: predicate rotates cap/floor/multiple/exactly by
  class index (cap 15 / floor 15 / multiple 14 / exactly 14
  realized); multiple->cap fallbacks: 0. Every tested value
  inside the base schema range.

## Batches (in order)

1. holdout (generated FIRST): 120 records, profiles P1833/P1834
   only, split held_out_v360, overlap_dropped 0 (gated
   in-generator against every prior corpus file).
2. rs_mpls_residue: generated 870, deduped 0, final 870;
   verdicts allowed 524 / not_allowed 346; splits train 810 /
   dev 60 (quota 58; scenario groups are 5-question blocks, so
   the realized dev count is the first whole groups in hash
   order — 12 groups x 5 = 60).
3. finalize (staging): train_v360_additions.jsonl 810;
   dev_v360_additions.jsonl 60; manifest_v360_addendum.json.

## Drops

- Yangson drops: n/a (RS records carry validation {tool: none}
  per precedent; base ranges are pyang facts).
- Dedup drops: 0. Holdout overlap drops: 0. No record was
  relabeled or padded.

## Independent verification (fresh checker code, staged files)

- verify_v360_rs.py: 870 checked, 0 errors (profile set
  P1818–P1832; zero prompt overlap vs every prior corpus file
  and staged holdout-v360; every verdict re-evaluated from the
  prompt text by verify_v360_common.evaluate_rs).
- verify_v360_holdout.py: 120 checked, 0 errors (split field,
  reservation P1833/P1834 only, zero prompt overlap vs every
  other corpus file including the staged RS part, verdicts
  re-evaluated).

## Baseline / coverage

Baseline (per tranche brief, verified): v357 complete; train
234,869 / dev 15,235 / holdouts 48,737; coverage 75,194 raw /
39,780 normalized (97.6%). RS-only depth over leaves already
evidenced in v65 — coverage expected flat; NOT recomputed in
this staging tranche (coordinator confirms at integration).

## Blockers (carried, unchanged)

B1, VRF_DEF_MUST, PCS_PARENT_MUST (L2LISP-subinterface and
MFR-subinterface never touched), NO_RENDERER. $0 spend. No
training, no HF publishing, no dashboard refresh.
