# Corpus v366 build log — LANE A staging (RS, router clock v82/v83 supply [0 eligible] + snmp/login/identity/user-name v84/v85 residue, FULL pass under the CURRENT selection rule)

Plan: staging `CORPUS_V366_PLAN.md` (written BEFORE any v366
generation). RS-only tranche over two router-tree supplies, in
the brief's order. STAGING MODE: nothing was written to
`yang-learn/corpus/` and no git commit/push was made; the
coordinator integrates, re-checks overlap vs the full corpus,
and commits.

## Derivation (machine-checked, hidden_files/v366probe/)

- derive_v366.py replicates each ground generator's classes()
  filter over the pyang wide-facts cache (the v345/v349/v353/
  v357/v361/v363 wide-facts-cache fallback; chain flags are not
  needed under the current rule), one supply per process.
- Supply 1 — clock (ground v82, RS pass v83): 14 candidates,
  NO_GO = 0, PRE_EXCLUDED = 0, 14 classes = 8 range / 6
  enumeration, matching the v82 plan §1 derivation. Era RS
  coverage parsed from gen_corpus_v83.py P_* constants: 8
  distinct paths, all 8 present in the v82 table. Remaining
  range classes: 0. Eligible under the current rule: **0**.
  Rule-excluded: 0. The brief's warning that this residue may
  derive to 0 is CONFIRMED — this supply contributes no
  records; its eligible RS supply is EXHAUSTED (8 v83 of 8
  range classes).
- Supply 2 — snmp + login + identity + user-name (ground v84,
  RS pass v85): 52 candidates before NO_GO, NO_GO = 5 (all
  snmp pimstdmib notification-period period leaves),
  PRE_EXCLUDED = 1 (`/native/snmp/mib/expression/delta/minimum`,
  multi-part range), 46 classes = 37 range / 9 enumeration,
  matching the v84 plan §1 derivation (the brief's ~57-class
  inventory figure is NOT confirmed — the machine-checked
  ground total is 46). Era RS coverage parsed from
  gen_corpus_v85.py P_* constants: 25 distinct paths, all 25
  present in the v84 table. Remaining range classes: 12.
  Eligible under the current rule: **11**. Rule-excluded: 1 —
  `/native/user-name/type/network-user/guest-user/lifetime/year`
  (uint8 range 0..1, width 1 < 6). The 11 match exactly the 12
  leaves the v85 plan §1 disclosed as NOT used in train, minus
  the width-excluded year leaf.
- 11 rules x 15 = 165 RS records <= ~2,000 bound: NOT split.
- After this tranche the eligible RS supplies of BOTH grounds
  are EXHAUSTED under the current rule (v82: 8 of 8 range;
  v84: 25 v85 + 11 here = 36 of 37 range classes, the 1
  remaining range class width-excluded; enumeration classes
  keep their ground IV depth only).
- Profiles allocated per the tranche brief from P1867 (the
  brief's stated current on-disk highest profile is P1860;
  parallel lanes also allocate from P1867 — the coordinator
  renumbers at integration): train P1867–P1866 (3 profiles:
  2 x 4 rules + 1 x 3 rules = 11 rules, the v358/v360
  partial-last-profile precedent), holdout P1867/P1868.
- Rule design: predicate rotates cap/floor/multiple/exactly by
  class index (cap 3 / floor 3 / multiple 3 / exactly 2
  realized); multiple->cap fallbacks: 0. Every tested value
  inside the base schema range.

## Batches (in order)

1. holdout (generated FIRST): 120 records, profiles P1867/P1868
   only, split held_out_v366, overlap_dropped 0 (gated
   in-generator against every prior corpus file).
2. rs_snmp_login_residue: generated 165, deduped 0, final 165;
   verdicts allowed 100 / not_allowed 65; splits train 150 /
   dev 15 (quota 11; scenario groups are 5-question blocks, so
   the realized dev count is the first whole groups in hash
   order — 3 groups x 5 = 15).
3. finalize (staging): train_v366_additions.jsonl 150;
   dev_v366_additions.jsonl 15; manifest_v366_addendum.json.

## Drops

- Yangson drops: n/a (RS records carry validation {tool: none}
  per precedent; base ranges are pyang facts).
- Dedup drops: 0. Holdout overlap drops: 0. No record was
  relabeled or padded.

## Independent verification (fresh checker code, staged files)

- verify_v366_rs.py: 165 checked, 0 errors (profile set
  P1867–P1866; zero prompt overlap vs every prior corpus file
  and staged holdout-v366; every verdict re-evaluated from the
  prompt text by verify_v366_common.evaluate_rs).
- verify_v366_holdout.py: 120 checked, 0 errors (split field,
  reservation P1867/P1868 only, zero prompt overlap vs every
  other corpus file including the staged RS part, verdicts
  re-evaluated).

## Baseline / coverage

Baseline (per tranche brief, verified): v363 complete; train
238,144 / dev 15,485 / holdouts 49,457; coverage 75,194 raw /
39,780 normalized (97.6%). RS-only depth over leaves already
evidenced in v84 — coverage expected flat; NOT recomputed in
this staging tranche (coordinator confirms at integration).

## Blockers (carried, unchanged)

B1, VRF_DEF_MUST, PCS_PARENT_MUST (L2LISP-subinterface and
MFR-subinterface never touched), NO_RENDERER. $0 spend. No
training, no HF publishing, no dashboard refresh.
