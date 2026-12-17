# Corpus v371 build log — LANE B staging (RS, early-era grounds residue: AAA v32 + AAA second subtree v35 + crypto rest v37 + crypto headroom v39, FULL pass under the CURRENT selection rule)

Plan: staging `CORPUS_V371_PLAN.md` (written BEFORE any v371
generation). RS-only tranche over four early-era grounds — the
residue pass over ALL range classes remaining after each ground's
era RS pass (v32→v33, v35→v36, v37→v38, v39→v40), under the
CURRENT selection rule (single non-union range, width >= 6, not
previously RS-covered; key-target and choice-case classes COUNT
as eligible — the era plain-only conventions NOT applied).
STAGING MODE: nothing was written to `yang-learn/corpus/` and no
git commit/push was made; the coordinator integrates, re-checks
overlap vs the full corpus, and commits.

## Derivation (machine-checked, hidden_files/v371probe/)

- derive_v371.py ast-parses each ground generator's RANGE_SPECS
  (paths resolved via the file's own P_* constants) and each era
  RS generator's P_* constants, counting as RS-covered only the
  constants actually REFERENCED by the RS generator's rules,
  canonicalized to transparent-path form via the pyang wide-facts
  cache. Every ground class was re-verified present in the
  cached wide facts with type identical to its RANGE_SPECS entry
  and must/when-free.
- AAA ground (v32): 24 range classes; v33 referenced 31 leaf
  paths covering 21. Remaining eligible: 1
  (`/native/aaa/accounting/update/periodic`, uint32 1..71582).
  Rule-excluded: 2, both width < 6 (accounting delay-start
  extended-delay 1..2; common-criteria character-repetition
  2..5). Inventory estimate ~1 confirmed.
- AAA second subtree (v35): 20 range classes; v36 referenced 29
  leaf paths covering ALL 20. Remaining eligible: **0** — the
  supply derives to zero and contributes NO records (not
  padded). Inventory estimate ~1 superseded by the
  machine-checked count.
- Crypto rest (v37): 30 range classes; v38 defines 26 P_* path
  constants but only 25 are referenced by rules — the v38 plan
  §1 itself lists ipsec profile `set/reverse-route/distance`
  1..255 as "(unused here, headroom)", and the constant P_IPRR
  is defined but never used in gen_corpus_v38.py (verified by
  grep as well as by the AST reference check). Covered: 25.
  Remaining eligible: 5 — ipsec profile reverse-route distance
  (uint8 1..255), dynamic-map sa lifetime seconds (uint64
  120..2592000), dynamic-map `sequence` (uint16 1..65535, the
  list KEY leaf), gdoi rekey lifetime seconds (uint64
  300..2592000), map ipv6 `seq` (uint32 1..65535, the second
  list KEY leaf).
- Crypto headroom (v39): 40 range classes; v40 referenced 34
  leaf paths covering 33 (one referenced path is not a v39
  class). One canonicalization was required: v40's P_EXTEND
  carries the full path
  `/native/crypto/pki/trustpoint/crl/cache/cache-choice/extend/extend`,
  whose transp form is `/native/crypto/pki/trustpoint/crl/cache/extend`
  — with canonicalization, extend counts as covered (v40 rule:
  crl extend cap 720). Remaining eligible: 6 — exactly the six
  classes the v40 plan §1 lists as NOT used as rule targets in
  v40: ipsec profile sa dummy pps (uint8 0..25), ssl-authorization
  timeout disconnect (int32 60..86400), pki server auto-rollover
  hours (uint8 0..23), pki trustpoint crl delete-after (uint16
  1..43200), gdoi identifier value (uint8 0..127), gdoi rekey
  retransmit seconds (uint8 10..60). Inventory estimate ~6
  confirmed.
- Total remaining eligible: 12 (AAA 1, AAA-2 0, crypto rest 5,
  crypto headroom 6); rule-excluded 2 (width < 6); multi-range/
  union exclusions 0. 12 rules x 15 = 180 RS records <= ~2,000
  bound: NOT split. After this tranche the eligible RS supply
  of all four grounds is EXHAUSTED under the current rule.
- No remaining class is an L2LISP- or MFR-subinterface leaf;
  PCS_PARENT_MUST is untouched and RS records build no instance
  state.
- Profiles allocated NEW from P1890 per the tranche brief
  (on-disk highest P1884; parallel lanes also allocate from
  P1890 — coordinator renumbers at integration): train
  P1890–P1892 (3 profiles x 4 rules = 12 rules), holdout
  P1893/P1894, sequential, no gaps.
- Rule design: predicate rotates cap/floor/multiple/exactly by
  class index (cap 3 / floor 3 / multiple 3 / exactly 3
  realized); multiple->cap fallbacks: 0. Every tested value
  inside the base schema range. Train specs (kind, threshold):
  aaa accounting update periodic cap 42949; ipsec profile
  reverse-route distance floor 102; dynamic-map sa lifetime
  seconds multiple of 1000; dynamic-map sequence exactly 32768;
  gdoi rekey lifetime seconds cap 1555320; map ipv6 seq floor
  26214; ipsec profile sa dummy pps multiple of 10; ssl-auth
  timeout disconnect exactly 43230; pki server auto-rollover
  hours cap 13; pki trustpoint crl delete-after floor 17280;
  gdoi identifier value multiple of 50; gdoi rekey retransmit
  seconds exactly 35. Holdout profiles re-predicate train
  classes 0–7 with the NEXT predicate type (P1893 over classes
  0–3, P1894 over classes 4–7), different thresholds and
  question values.

## Batches (in order)

1. holdout (generated FIRST): 120 records, profiles P1893/P1894
   only, split held_out_v371, overlap_dropped 0 (gated
   in-generator against every prior corpus file).
2. rs_early_residue: generated 180, deduped 0, final 180;
   verdicts allowed 108 / not_allowed 72; splits train 165 /
   dev 15 (quota 12; scenario groups are 5-question blocks, so
   the realized dev count is the first whole groups in hash
   order — 3 groups x 5 = 15).
3. finalize (staging): train_v371_additions.jsonl 165;
   dev_v371_additions.jsonl 15; manifest_v371_addendum.json.

## Drops

- Yangson drops: n/a (RS records carry validation {tool: none}
  per precedent; base ranges are pyang facts).
- Dedup drops: 0. Holdout overlap drops: 0. No record was
  relabeled or padded. The AAA second-subtree supply (v35)
  contributed 0 records by derivation, not by dropping.

## Independent verification (fresh checker code, staged files)

- verify_v371_rs.py: 180 checked, 0 errors (profile set
  {P1890, P1891, P1892}; zero prompt overlap vs every prior
  corpus file and staged holdout-v371; every verdict
  re-evaluated from the prompt text by
  verify_v371_common.evaluate_rs).
- verify_v371_holdout.py: 120 checked, 0 errors (split field,
  reservation P1893/P1894 only, zero prompt overlap vs every
  other corpus file including the staged RS part, verdicts
  re-evaluated).

## Baseline / coverage

Baseline (per tranche brief): corpus v369 complete; train
238,849 / dev 15,545 / holdouts 50,057. RS-only depth over
leaves already evidenced in v32/v35/v37/v39 — coverage expected
flat; NOT recomputed in this staging tranche (coordinator
confirms at integration).

## Blockers (carried, unchanged)

B1, VRF_DEF_MUST, PCS_PARENT_MUST (L2LISP-subinterface and
MFR-subinterface never touched), NO_RENDERER. $0 spend. No
training, no HF publishing, no dashboard refresh.
