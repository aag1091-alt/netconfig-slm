# Corpus v356 build log — LANE C staging (RS, lane-C group FULL-SUPPLY final pass under the CURRENT selection rule)

Plan: staging `CORPUS_V356_PLAN.md` (written BEFORE any v356
generation). RS-only tranche taking ALL remaining supplies of
the lane-C group in one pass. STAGING MODE: nothing was
written to `yang-learn/corpus/` and no git commit/push was
made; the coordinator integrates, re-checks overlap vs the
full corpus, and commits.

## Derivation (machine-checked, hidden_files/v356probe/)

- probe_one356.py, ONE supply per process; ground tables from
  the ground tranches' own machine-checked artifacts
  (derive_out.txt for v250/v270/v272/v274/v276/v278;
  probe_v246_result.json GO list for v246); RS-covered paths
  AST-extracted from each first-pass RS generator's P_*
  constants (BASE/DI concatenation resolved) plus a text scan
  of every gen_corpus_v*.py for later-pass coverage; every
  remaining candidate re-verified against the cached pyang
  wide facts (type identical, must/when-free) and for presence
  in the ground train/dev records (the wide-facts-cache
  fallback of the v345/v349/v353 derivations, disclosed in
  the plan).
- ospfv3-under-vmi (ground v250): 99 range, 24 RS-covered
  (v251), **75 remaining eligible**, 0 rule-excluded.
- Serial all-subtrees (ground v246): 26 range, 24 RS-covered
  (v247), **2 remaining eligible** (uplink-extension/interface/
  MFR; xconnect/vcid), 0 rule-excluded. (Brief estimate was
  ~1; the machine check found 2.)
- CEM-ACR all-subtrees (ground v270): 21 range, 21 RS-covered
  (v271), **0 remaining — EXHAUSTED**.
- ATM-subinterface all-subtrees (ground v272): 29 range, 24
  RS-covered (v273), **5 remaining eligible**, 0 excluded.
- Serial-subinterface all-subtrees (ground v274): 8 range, 8
  RS-covered (v275), **0 remaining — EXHAUSTED**.
- LISP-subinterface all-subtrees (ground v276): 8 range, 8
  RS-covered (v277), **0 remaining — EXHAUSTED**. This is the
  grounded LISP-subinterface tree, NOT the blocked
  L2LISP-subinterface.
- ATM-ACRsubinterface all-subtrees (ground v278): 21 range,
  21 RS-covered (v279), **0 remaining — EXHAUSTED**.
- Total: 82 rules x 15 = 1,230 RS records. After this tranche
  the ENTIRE lane-C group is EXHAUSTED under the current rule.
- Profiles allocated from the on-disk highest committed
  profile P1680: train P1733–P1753 (21 profiles: 20 x 4 rules
  + 1 x 2 rules = 82 rules), holdout P1754/P1755.
- Rule design: predicate rotates cap/floor/multiple/exactly
  by global class index (cap 21 / floor 21 / multiple 20 /
  exactly 20 realized by rotation over 82 classes);
  multiple->cap fallbacks: 0. Every tested value inside the
  base schema range. (Generator note: multiple-candidate
  counting and value construction are arithmetic/bounded —
  several leaves span up to 0..4294967295, so no range is
  ever iterated.)

## Batches (in order)

1. holdout (generated FIRST): 120 records, profiles
   P1754/P1755 only, split held_out_v356, overlap_dropped 0
   (gated in-generator against every prior corpus file).
2. rs_lanec_residue: generated 1,230, deduped 0, final 1,230;
   verdicts allowed 760 / not_allowed 470; splits train 1,145 /
   dev 85 (quota 82; scenario groups are 5-question blocks, so
   the realized dev count is the first whole groups in hash
   order — 17 groups x 5 = 85).
3. finalize (staging): train_v356_additions.jsonl 1,145;
   dev_v356_additions.jsonl 85; manifest_v356_addendum.json.

## Drops

- Yangson drops: n/a (RS records carry validation {tool: none}
  per precedent; base ranges are pyang facts).
- Dedup drops: 0. Holdout overlap drops: 0. No record was
  relabeled or padded.

## Independent verification (fresh checker code, staged files)

- verify_v356_rs.py: 1,230 checked, 0 errors (profile set
  P1733–P1753; zero prompt overlap vs every prior corpus file
  and staged holdout-v356; every verdict re-evaluated from the
  prompt text by verify_v356_common.evaluate_rs).
- verify_v356_holdout.py: 120 checked, 0 errors (split field,
  reservation P1754/P1755 only, zero prompt overlap vs every
  other corpus file including the staged RS part, verdicts
  re-evaluated).

## Baseline / coverage

Baseline (per tranche brief, verified): v353 complete; train
229,484 / dev 14,845 / holdouts 48,257; coverage 75,194 raw /
39,780 normalized (97.6%). RS-only depth over leaves already
evidenced in v246/v250/v272 — coverage expected flat; NOT
recomputed in this staging tranche (coordinator confirms at
integration).

## Blockers (carried, unchanged)

B1, VRF_DEF_MUST, PCS_PARENT_MUST (L2LISP-subinterface and
MFR-subinterface never touched), NO_RENDERER. $0 spend. No
training, no HF publishing, no dashboard refresh.
