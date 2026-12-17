# Corpus v361 build log — LANE D staging (RS, segment-routing v67 ground residue, FULL pass under the CURRENT selection rule)

Plan: staging `CORPUS_V361_PLAN.md` (written BEFORE any v361
generation). RS-only tranche over the v67 segment-routing
ground — the residue pass over ALL range classes remaining after
the era RS pass (v68), under the CURRENT selection rule (single
non-union range, width >= 6, not previously RS-covered;
key-target and choice-case classes COUNT as eligible — the era
plain-only convention NOT applied). STAGING MODE: nothing was
written to `yang-learn/corpus/` and no git commit/push was made;
the coordinator integrates, re-checks overlap vs the full corpus,
and commits.

## Derivation (machine-checked, hidden_files/v361probe/)

- derive_v361.py replicates the gen_corpus_v67.classes() filter
  over the pyang wide-facts cache (the v345/v349/v353/v357
  wide-facts-cache fallback; chain flags are not needed under the
  current rule): 77 candidates before NO_GO, NO_GO = 1
  (`/native/segment-routing/traffic-eng/interface/metric`), 76
  classes = 66 range / 10 enumeration, matching the v67 plan §1
  derivation (77 probed, 76 GO / 1 NO-GO).
- Era RS coverage parsed from gen_corpus_v68.py P_* constants:
  34 distinct paths, all 34 present in the v67 table.
- Remaining range classes: 32. Eligible under the current rule:
  32. Rule-excluded: 0 — every remaining range class is a single
  non-union range with width >= 6.
- 32 rules x 15 = 480 RS records <= ~2,000 bound: NOT split.
- After this tranche the v67 segment-routing eligible RS supply
  is EXHAUSTED under the current rule (34 + 32 = 66 of 66 range
  classes; 10 enumeration classes keep v67 IV depth only).
- Profiles allocated from the on-disk highest committed profile
  P1786 (v357 as integrated by the coordinator): train
  P1835–P1842 (8 profiles x 4 rules = 32 rules), holdout
  P1843/P1844.
- Rule design: predicate rotates cap/floor/multiple/exactly by
  class index (cap 8 / floor 8 / multiple 8 / exactly 8
  realized); multiple->cap fallbacks: 0. Every tested value
  inside the base schema range.
- Supply-forced method note: class idx 26
  (`.../policy/autoroute/metric/relative`, int32 -10..10, multiple
  of 10) — multiples enumerated as explicit in-range lists in
  emit_v361.py (the v357 mult_at/non_at arithmetic enumerates
  out-of-range values for a negative lo; the arithmetic
  replacement was brute-force-verified on 5,000 random ranges
  incl. negatives, and in-range for all 32 classes x all
  multipliers), and verify_v361_common.py value regexes accept
  negative values.

## Batches (in order)

1. holdout (generated FIRST): 120 records, profiles P1843/P1844
   only, split held_out_v361, overlap_dropped 0 (gated
   in-generator against every prior corpus file).
2. rs_segrout_residue: generated 480, deduped 0, final 480;
   verdicts allowed 288 / not_allowed 192; splits train 445 /
   dev 35 (quota 32; scenario groups are 5-question blocks, so
   the realized dev count is the first whole groups in hash
   order — 7 groups x 5 = 35).
3. finalize (staging): train_v361_additions.jsonl 445;
   dev_v361_additions.jsonl 35; manifest_v361_addendum.json.

## Drops

- Yangson drops: n/a (RS records carry validation {tool: none}
  per precedent; base ranges are pyang facts).
- Dedup drops: 0. Holdout overlap drops: 0. No record was
  relabeled or padded.

## Independent verification (fresh checker code, staged files)

- verify_v361_rs.py: 480 checked, 0 errors (profile set
  P1835–P1842; zero prompt overlap vs every prior corpus file
  and staged holdout-v361; every verdict re-evaluated from the
  prompt text by verify_v361_common.evaluate_rs).
- verify_v361_holdout.py: 120 checked, 0 errors (split field,
  reservation P1843/P1844 only, zero prompt overlap vs every
  other corpus file including the staged RS part, verdicts
  re-evaluated).

## Baseline / coverage

Baseline (per tranche brief, verified): v357 complete; train
234,869 / dev 15,235 / holdouts 48,737; coverage 75,194 raw /
39,780 normalized (97.6%). RS-only depth over leaves already
evidenced in v67 — coverage expected flat; NOT recomputed in
this staging tranche (coordinator confirms at integration).

## Blockers (carried, unchanged)

B1, VRF_DEF_MUST, PCS_PARENT_MUST (L2LISP-subinterface and
MFR-subinterface never touched), NO_RENDERER. $0 spend. No
training, no HF publishing, no dashboard refresh.
