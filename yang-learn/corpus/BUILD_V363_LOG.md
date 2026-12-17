# Corpus v363 build log — LANE B staging (RS, router radius+tacacs v74/v75 supply [0 eligible] + cef/device-tracking/vlan v76/v77 residue, FULL pass under the CURRENT selection rule)

Plan: staging `CORPUS_V363_PLAN.md` (written BEFORE any v363
generation). RS-only tranche over two router-tree supplies, in
the brief's order. STAGING MODE: nothing was written to
`yang-learn/corpus/` and no git commit/push was made; the
coordinator integrates, re-checks overlap vs the full corpus,
and commits.

## Derivation (machine-checked, hidden_files/v363probe/)

- derive_v363.py replicates each ground generator's classes()
  filter over the pyang wide-facts cache (the v345/v349/v353/
  v357/v361 wide-facts-cache fallback; chain flags are not
  needed under the current rule), one supply per process.
- Supply 1 — radius + tacacs (ground v74, RS pass v75):
  33 candidates before NO_GO, NO_GO = 1
  (`/native/radius/server/attribute/policy-name/req-type`),
  32 classes = 22 range / 10 enumeration, matching the v74
  plan §1 derivation. Era RS coverage parsed from
  gen_corpus_v75.py P_* constants: 22 distinct paths, all 22
  present in the v74 table. Remaining range classes: 0.
  Eligible under the current rule: **0**. Rule-excluded: 0.
  The inventory probe estimate of ~0 is CONFIRMED — this
  supply contributes no records; its eligible RS supply is
  EXHAUSTED (22 v75 of 22 range classes).
- Supply 2 — cef + device-tracking + vlan (ground v76, RS
  pass v77): 63 candidates before NO_GO, NO_GO = 9 (all under
  `/native/vlan/configuration-entry/`), 54 classes = 46 range
  / 8 enumeration, matching the v76 plan §1 derivation (the
  ~54-class inventory figure is this ground total). Era RS
  coverage parsed from gen_corpus_v77.py P_* constants: 33
  distinct paths, all 33 present in the v76 table. Remaining
  range classes: 13. Eligible under the current rule: **13**.
  Rule-excluded: 0 — every remaining range class is a single
  non-union range with width >= 6. The 13 match exactly the
  13 leaves the v77 plan §1 disclosed as NOT covered by any
  v77 profile.
- 13 rules x 15 = 195 RS records <= ~2,000 bound: NOT split.
- After this tranche the eligible RS supplies of BOTH grounds
  are EXHAUSTED under the current rule (v74: 22 of 22 range;
  v76: 33 v77 + 13 here = 46 of 46 range classes; enumeration
  classes keep their ground IV depth only).
- Profiles allocated per the tranche brief from P1855 (the
  brief's stated current on-disk highest profile is P1844;
  parallel lanes also allocate from P1855 — the coordinator
  renumbers at integration): train P1855–P1858 (4 profiles:
  3 x 4 rules + 1 x 1 rule = 13 rules, the v358/v360
  partial-last-profile precedent), holdout P1859/P1860.
- Rule design: predicate rotates cap/floor/multiple/exactly by
  class index (cap 4 / floor 3 / multiple 3 / exactly 3
  realized); multiple->cap fallbacks: 0. Every tested value
  inside the base schema range.

## Batches (in order)

1. holdout (generated FIRST): 120 records, profiles P1859/P1860
   only, split held_out_v363, overlap_dropped 0 (gated
   in-generator against every prior corpus file).
2. rs_cefdtvlan_residue: generated 195, deduped 0, final 195;
   verdicts allowed 118 / not_allowed 77; splits train 180 /
   dev 15 (quota 13; scenario groups are 5-question blocks, so
   the realized dev count is the first whole groups in hash
   order — 3 groups x 5 = 15).
3. finalize (staging): train_v363_additions.jsonl 180;
   dev_v363_additions.jsonl 15; manifest_v363_addendum.json.

## Drops

- Yangson drops: n/a (RS records carry validation {tool: none}
  per precedent; base ranges are pyang facts).
- Dedup drops: 0. Holdout overlap drops: 0. No record was
  relabeled or padded.

## Independent verification (fresh checker code, staged files)

- verify_v363_rs.py: 195 checked, 0 errors (profile set
  P1855–P1858; zero prompt overlap vs every prior corpus file
  and staged holdout-v363; every verdict re-evaluated from the
  prompt text by verify_v363_common.evaluate_rs).
- verify_v363_holdout.py: 120 checked, 0 errors (split field,
  reservation P1859/P1860 only, zero prompt overlap vs every
  other corpus file including the staged RS part, verdicts
  re-evaluated).

## Baseline / coverage

Baseline (per tranche brief, verified): v361 complete; train
237,544 / dev 15,440 / holdouts 49,217; coverage 75,194 raw /
39,780 normalized (97.6%). RS-only depth over leaves already
evidenced in v76 — coverage expected flat; NOT recomputed in
this staging tranche (coordinator confirms at integration).

## Blockers (carried, unchanged)

B1, VRF_DEF_MUST, PCS_PARENT_MUST (L2LISP-subinterface and
MFR-subinterface never touched), NO_RENDERER. $0 spend. No
training, no HF publishing, no dashboard refresh.
