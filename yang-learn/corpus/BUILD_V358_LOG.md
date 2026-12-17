# Corpus v358 build log — LANE A staging (RS, TWO supplies: ip-under-Port-channel v192-ground residue + parameter-map v61-ground residue, FULL passes under the CURRENT selection rule)

Plan: staging `CORPUS_V358_PLAN.md` (written BEFORE any v358
generation). RS-only tranche over TWO grounds — the residue
passes over ALL range classes remaining after the era RS passes
(v193 over the v192 ground; v62 over the v61 ground), under the
CURRENT selection rule (single non-union range, width >= 6, not
previously RS-covered; key-target and choice-case classes COUNT
as eligible — the era plain-only convention NOT applied).
STAGING MODE: nothing was written to `yang-learn/corpus/` and
no git commit/push was made; the coordinator integrates,
re-checks overlap vs the full corpus, and commits.

## Derivation (machine-checked, hidden_files/v358probe/, one supply per probe process)

- derive_v358a.py calls gen_corpus_v192.classes() itself
  (document-exact; the wide-facts-cache fallback was tried first
  and over-counted — 117 cache candidates vs the 35 classes()
  classes — because the chain/scoped-module gates do not reduce
  to the cache filter on the interface tree; disclosed in the
  plan): 35 classes, all range (35 range / 0 enumeration),
  0 PRE_EXCLUDED, matching the v192 plan §1 derivation.
- Era RS coverage A parsed from gen_corpus_v193.py P_* constants
  (BASE-resolved): 24 distinct paths, all 24 present in the
  v192 table.
- Remaining A: 11 range classes. Eligible under the current
  rule: 11. Rule-excluded: 0 — the two narrowest remaining
  classes are the ospf auth-type leaves at uint8 range 0..7
  (width 7 >= 6). DISCREPANCY vs the tranche brief (which stated
  10 eligible + 1 width<6 excluded): the only width<6 class in
  the v192 table, igmp/version uint8 1..3, was already covered
  by v193, so no width<6 class remains; all 11 were taken and
  the v192-ground eligible RS supply is EXHAUSTED (24 + 11 = 35
  of 35 range classes).
- derive_v358b.py calls gen_corpus_v61.classes() itself: 88
  classes = 83 range / 5 enumeration, matching the v61 plan §1
  derivation (88 GO).
- Era RS coverage B parsed from gen_corpus_v62.py P_* constants:
  34 distinct paths, all 34 present in the v61 table.
- Remaining B: 49 range classes. Eligible under the current
  rule: 49. Rule-excluded: 0. The v61-ground eligible RS supply
  is EXHAUSTED (34 + 49 = 83 of 83 range classes; the 5
  enumeration classes keep v61 IV depth only).
- Combined: 60 rules x 15 = 900 RS records <= ~2,000 bound:
  NOT split by size; the two supplies ship as two parts.
- Profiles allocated from the on-disk highest committed profile
  P1786: supply A train P1787–P1789 (3 profiles: 4+4+3 rules),
  supply B train P1790–P1802 (13 profiles: 12 x 4 rules + 1 x 1
  rule), holdout P1803 (supply A leaves 1–4) / P1804 (supply B
  leaves 1–4).
- Rule design: predicate rotates cap/floor/multiple/exactly by
  class index within each supply (A realized cap 3 / floor 3 /
  multiple 3 / exactly 2; B realized cap 13 / floor 12 /
  multiple 12 / exactly 12); multiple->cap fallbacks: 0. Every
  tested value inside the base schema range.

## Batches (in order)

1. holdout (generated FIRST): 120 records, profiles P1803/P1804
   only, split held_out_v358, overlap_dropped 0 (gated
   in-generator against every prior corpus file).
2. rs_portchannelip_residue: generated 165, deduped 0, final
   165; verdicts allowed 100 / not_allowed 65; splits train 150
   / dev 15 (quota 11; scenario groups are 5-question blocks, so
   the realized dev count is the first whole groups in hash
   order — 3 groups x 5 = 15).
3. rs_parammap_residue: generated 735, deduped 0, final 735;
   verdicts allowed 442 / not_allowed 293; splits train 685 /
   dev 50 (quota 49; realized dev = 10 groups x 5 = 50).
4. finalize (staging): train_v358_additions.jsonl 835;
   dev_v358_additions.jsonl 65; manifest_v358_addendum.json.

## Drops

- Yangson drops: n/a (RS records carry validation {tool: none}
  per precedent; base ranges are pyang facts).
- Dedup drops: 0. Holdout overlap drops: 0. No record was
  relabeled or padded.

## Independent verification (fresh checker code, staged files)

- verify_v358_rs.py: rs_v358_a 165 checked, 0 errors;
  rs_v358_b 735 checked, 0 errors (profile sets P1787–P1789 /
  P1790–P1802; zero prompt overlap vs every prior corpus file
  and staged holdout-v358; every verdict re-evaluated from the
  prompt text by verify_v358_common.evaluate_rs).
- verify_v358_holdout.py: 120 checked, 0 errors (split field,
  reservation P1803/P1804 only, zero prompt overlap vs every
  other corpus file including both staged RS parts, verdicts
  re-evaluated).

## Baseline / coverage

Baseline (per tranche brief, verified): v357 complete; train
234,869 / dev 15,235 / holdouts 48,737; coverage 75,194 raw /
39,780 normalized (97.6%). RS-only depth over leaves already
evidenced in v192/v61 — coverage expected flat; NOT recomputed
in this staging tranche (coordinator confirms at integration).

## Blockers (carried, unchanged)

B1, VRF_DEF_MUST, PCS_PARENT_MUST (L2LISP-subinterface and
MFR-subinterface never touched), NO_RENDERER. $0 spend. No
training, no HF publishing, no dashboard refresh.
