# Corpus v370 build log — LANE A staging (RS, early-era grounds residue: router LISP v24 + policy v26 + crypto v28, FULL pass under the CURRENT selection rule)

Plan: staging `CORPUS_V370_PLAN.md` (written BEFORE any v370
generation). RS-only tranche over three early-era grounds — the
residue pass over ALL range classes remaining after the era RS
passes (v25 LISP, v27 policy, v29 crypto), under the CURRENT
selection rule (single non-union range, width >= 6, not
previously RS-covered; key-target and choice-case classes COUNT
as eligible; a leaf carrying its own must/when gate fails the
must/when-free ground filter replicated in every v345–v369
derivation). STAGING MODE: nothing was written to
`yang-learn/corpus/` and no git commit/push was made; the
coordinator integrates, re-checks overlap vs the full corpus,
and commits.

## Derivation (machine-checked, hidden_files/v370probe/)

- derive_v370.py parses each ground generator's own class table
  (its RANGE_SPECS list, via AST, with the file's P_* path
  constants resolved), plus the ONE v24 range class outside
  RANGE_SPECS (lisp_lisplist_key_range, in _special_cases_train),
  and re-verifies every class against the pyang wide-facts cache
  (fact present, type identical to the table, the leaf's own
  must/when status read from the cache). Era RS coverage parsed
  from the RS generators' P_* constants (v25/v27/v29).
- LISP (ground v24, RS v25): 11 range classes in the ground
  table (10 RANGE_SPECS + 1 special-case lisp-list key); v25
  covered 8 distinct range paths, all present in the table.
  Remaining eligible: 2 — `/native/router/lisp/instance-container/instance-list/instance-id`
  (uint32 0..16777214, key-target) and
  `/native/router/lisp-list/lisp` (uint16 1..65520, key-target).
  Excluded: 1 — `/native/router/lisp/locator-set/ip-address/priority-and-weight/decrement`
  (int16 -255..-1) carries its OWN when-gate
  (`boolean(../track-peers)` on the leaf itself) and fails the
  must/when-free ground filter. The brief's ~2 estimate is
  CONFIRMED. After this tranche the LISP ground's eligible RS
  supply is EXHAUSTED (8 v25 + 2 here = 10 of 10 eligible).
- Policy (ground v26, RS v27): 19 range classes in the
  RANGE_SPECS table; v27 covered 15 distinct range paths, all
  present in the table. Remaining eligible: **0**. Excluded: 4 —
  class-map match dscp, match precedence and match vlan value
  are union classes; policy-map priority level (uint8 1..2) has
  width 1 < 6. The three v26 string-length special classes
  (class-map name 1..205, class-map description 1..200,
  policy-map description 1..200) are NOT range classes (string
  length, not a single-range numeric leaf; their paths are
  absent from the wide-facts cache) and are not in the ground
  range table. The brief's ~6 estimate is NOT confirmed — this
  supply derives to 0 eligible, contributes NO records, and is
  NOT padded. Its eligible RS supply is EXHAUSTED (15 v27 of 15
  single-range width>=6 must/when-free range classes).
  Derivation note: the RS-covered bandwidth percent fact's
  cached type is the typedef form `policy-percent-type range
  1..100 -> uint8 range 1..100` vs the table's `uint8 range
  1..100` — same range, typedef expansion only; RS-covered
  either way.
- Crypto (ground v28, RS v29): 35 range classes in the
  RANGE_SPECS table; v29 covered 28 distinct range paths (30
  distinct P_* paths in total, 2 of them enumeration leaves),
  all present in the table. Remaining eligible: 7 — call
  admission limit all in-negotiation-sa (uint32 10..99999),
  cluster-options primary overload-limit (uint8 50..99), primary
  weight crypto-load (uint8 0..100), primary weight system-load
  (uint8 0..100), secondary load-normalization (uint16 1..100),
  slave update (uint32 100..60000), slave max-session (uint32
  1..100000). Excluded: 0. The brief's ~9 estimate is superseded
  by this machine-checked count of 7. After this tranche the
  crypto ground's eligible RS supply is EXHAUSTED (28 v29 + 7
  here = 35 of 35 range classes).
- Combined: 9 rules x 15 = 135 RS records <= ~2,000 bound: NOT
  split.
- Profiles allocated NEW from P1885 per the tranche brief
  (on-disk highest P1884; parallel lanes also allocate from
  P1885 — coordinator renumbers at integration): train
  P1885–P1887 (3 profiles: 4+4+1 rules = 9 rules), holdout
  P1888/P1889, sequential, no gaps.
- Rule design: predicate rotates cap/floor/multiple/exactly by
  class index in the combined supply/table order (cap 3 /
  floor 2 / multiple 2 / exactly 2 realized);
  multiple->cap fallbacks: 0. Every tested value inside the
  base schema range. Train specs (kind, threshold):
  lisp instance-id cap 10066328; lisp-list lisp floor 26208;
  crypto all in-negotiation-sa multiple of 1000; crypto primary
  overload-limit exactly 74; crypto primary crypto-load cap 60;
  crypto primary system-load floor 40; crypto secondary
  load-normalization multiple of 25; crypto slave update
  exactly 30050; crypto slave max-session cap 60000. Holdout
  profiles re-predicate train classes 0–7 with the NEXT
  predicate type (P1888 over classes 0–3, P1889 over classes
  4–7), different thresholds and question values.

## Batches (in order)

1. holdout (generated FIRST): 120 records, profiles P1888/P1889
   only, split held_out_v370, overlap_dropped 0 (gated
   in-generator against every prior corpus file).
2. rs_early_residue: generated 135, deduped 0, final 135;
   verdicts allowed 82 / not_allowed 53; splits train 125 /
   dev 10 (quota 9; scenario groups are 5-question blocks, so
   the realized dev count is the first whole groups in hash
   order — 2 groups x 5 = 10).
3. finalize (staging): train_v370_additions.jsonl 125;
   dev_v370_additions.jsonl 10; manifest_v370_addendum.json.

## Drops

- Yangson drops: n/a (RS records carry validation {tool: none}
  per precedent; base ranges are pyang facts).
- Dedup drops: 0. Holdout overlap drops: 0. No record was
  relabeled or padded. The policy supply's 0-eligible outcome
  is reported as-is, with no substitute records.

## Independent verification (fresh checker code, staged files)

- verify_v370_rs.py: 135 checked, 0 errors (profile set
  {P1885, P1886, P1887}; zero prompt overlap vs every prior
  corpus file and staged holdout-v370; every verdict
  re-evaluated from the prompt text by
  verify_v370_common.evaluate_rs).
- verify_v370_holdout.py: 120 checked, 0 errors (split field,
  reservation P1888/P1889 only, zero prompt overlap vs every
  other corpus file including the staged RS part, verdicts
  re-evaluated).

## Baseline / coverage

Baseline (per tranche brief): corpus v369 complete; train
238,849 / dev 15,545 / holdouts 50,057. RS-only depth over
leaves already evidenced in v24/v28 — coverage expected flat;
NOT recomputed in this staging tranche (coordinator confirms at
integration).

## Blockers (carried, unchanged)

B1, VRF_DEF_MUST, PCS_PARENT_MUST (L2LISP-subinterface and
MFR-subinterface never touched; no LISP leaf here is a
subinterface leaf and RS records build no instance state),
NO_RENDERER. $0 spend. No training, no HF publishing, no
dashboard refresh.
