# Corpus v371 plan — LANE B staging (RS, early-era grounds residue: AAA v32 + AAA second subtree v35 + crypto rest v37 + crypto headroom v39, FULL pass under the CURRENT selection rule)

Status: written 2026-12-16 BEFORE any v371 generation, lane B
parallel-lane STAGING mode: all outputs land in the staging dir
`hidden_files/continuous-gen/staging/lane-b/v371/`; nothing is
written to `yang-learn/corpus/` and no git commit/push is made —
the coordinator copies the staged files in, re-runs the overlap
checker against the full on-disk corpus, and commits in version
order. Method: pyang facts only; yangson verdicts only vs
the scoped library UNMODIFIED (RS records carry
`validation: {tool: none}` per v23–v369 RS precedent — no yangson
arbitration applies to profile rules; base ranges are pyang
facts); fresh reserved holdout generated FIRST with zero prompt
overlap vs every earlier split/holdout/benchmark and vs the
v371 RS records, gated in-generator AND by an independent fresh
checker on the staged files; independent verification per
batch, 0 errors required; drops reported honestly, never
relabeled/padded. $0 spend. NO training, NO Hugging Face
publishing, NO dashboard/coverage refresh in this tranche.

WHY THESE SUPPLIES (machine-checked 2026-12-16, derive_v371.py
+ derive_out.txt + selected_v371.json in
hidden_files/v371probe/; each ground's class table is its own
generator's RANGE_SPECS, ast-parsed with paths resolved via the
file's own P_* constants; era RS coverage parsed from the RS
generator's P_* constants that are actually referenced by its
rules, canonicalized to transparent-path form via the pyang
wide-facts cache — v40's P_EXTEND carries the full path
`.../crl/cache/cache-choice/extend/extend` whose transp form is
`.../crl/cache/extend`; every ground class re-verified present
in the cached wide facts with type identical to its RANGE_SPECS
entry and must/when-free):

1. **AAA ground (v32)** — RANGE_SPECS holds 24 range classes.
   Era RS pass v33 referenced 31 leaf paths, covering 21 of the
   24. Remaining: 1 eligible (accounting update periodic,
   uint32 1..71582); 2 rule-excluded by width < 6
   (accounting delay-start extended-delay 1..2 and
   common-criteria character-repetition 2..5). The
   coordinator's inventory estimate (~1) is confirmed.
2. **AAA second subtree (v35)** — RANGE_SPECS holds 20 range
   classes. Era RS pass v36 referenced 29 leaf paths, covering
   ALL 20. Remaining eligible: **0** — this supply derives to
   zero and contributes NO records (not padded). The inventory
   estimate (~1) is superseded by this machine-checked count.
3. **Crypto rest (v37)** — RANGE_SPECS holds 30 range classes.
   Era RS pass v38 has 26 P_* path constants but only 25 are
   referenced by rules: the v38 plan §1 itself lists ipsec
   profile `set/reverse-route/distance` 1..255 as '(unused
   here, headroom)'. Covered: 25. Remaining eligible: 5 — that
   headroom class plus dynamic-map sa lifetime seconds
   (uint64), dynamic-map `sequence` (the list KEY leaf), gdoi
   rekey lifetime seconds (uint64) and map ipv6 `seq` (the
   second list KEY leaf). Key-target classes COUNT as eligible
   under the current rule.
4. **Crypto headroom (v39)** — RANGE_SPECS holds 40 range
   classes. Era RS pass v40 referenced 34 leaf paths covering
   33 of the 40 (one referenced path is not a v39 class).
   Remaining eligible: 6 — exactly the six classes the v40
   plan §1 lists as NOT used as rule targets in v40 (ipsec
   profile dummy pps, ssl-authorization timeout disconnect,
   pki server auto-rollover hours, pki trustpoint crl
   delete-after, gdoi identifier value, gdoi rekey retransmit
   seconds). The inventory estimate (~6) is confirmed.

Under the CURRENT selection rule — single (non-union) ranges
with width at least 6, not previously RS-covered, with
key-target and choice-case range classes COUNTING as eligible
(the v46/v48 precedent and the v337–v369 derivations; the era
plain-only conventions are NOT applied) — the total remaining
eligible count across all four supplies is **12** (AAA 1, AAA
second subtree 0, crypto rest 5, crypto headroom 6), with 2
rule-excluded (both width < 6, both in the AAA ground) and 0
multi-range/union exclusions. 12 rules x 15 questions = 180 RS
records, under the ~2,000-record single-tranche bound, so the
pass is NOT split. After this tranche the eligible RS supply
of all four grounds is EXHAUSTED under the current rule (the
enumeration/pattern/duplicate-key classes of these grounds
keep their era IV/SR/TE depth only). No remaining class is an
L2LISP- or MFR-subinterface leaf; RS records build no instance
state at all, and PCS_PARENT_MUST is untouched.

Baseline (per tranche brief, 2026-12-16): corpus v369
complete; train 238,849 / dev 15,545 / holdouts 50,057. This
is a DEPTH tranche over leaves already evidenced in
v32/v35/v37/v39, so coverage is expected to stay flat — the
gain is RS depth, reported as such (the coordinator confirms
coverage at integration; no refresh is run here).

## 1. Source paths (pyang facts, re-verified 2026-12-16)

12 range classes selected from the four grounds' RANGE_SPECS
tables, in supply order (AAA, crypto rest, crypto headroom;
the AAA second subtree contributes none):

- `/native/aaa/accounting/update/periodic` — uint32 range 1..71582 [aaa_v32]
- `/native/crypto/ipsec/profile/set/reverse-route/distance` — uint8 range 1..255 [crypto_v37]
- `/native/crypto/dynamic-map/set/security-association/lifetime/seconds` — uint64 range 120..2592000 [crypto_v37]
- `/native/crypto/dynamic-map/sequence` — uint16 range 1..65535 [crypto_v37]
- `/native/crypto/gdoi/group/server/local/rekey/lifetime/seconds` — uint64 range 300..2592000 [crypto_v37]
- `/native/crypto/map/ipv6/map-seq/map/seq` — uint32 range 1..65535 [crypto_v37]
- `/native/crypto/ipsec/profile/set/security-association/dummy/pps` — uint8 range 0..25 [crypto_headroom_v39]
- `/native/crypto/ssl/ssl-authorization/policy/timeout/disconnect` — int32 range 60..86400 [crypto_headroom_v39]
- `/native/crypto/pki/server/auto-rollover/hours` — uint8 range 0..23 [crypto_headroom_v39]
- `/native/crypto/pki/trustpoint/crl/cache/delete-after` — uint16 range 1..43200 [crypto_headroom_v39]
- `/native/crypto/gdoi/group/server/local/identifier/value` — uint8 range 0..127 [crypto_headroom_v39]
- `/native/crypto/gdoi/group/server/local/rekey/retransmit/seconds` — uint8 range 10..60 [crypto_headroom_v39]

Excluded (2, both width < 6, AAA ground):

- `/native/aaa/accounting/delay-start/extended-delay` — uint8 range 1..2 (width<6)
- `/native/aaa/common-criteria/character-repetition` — uint8 range 2..5 (width<6)

Excluded (0) multi-range/union across all supplies. The AAA
second subtree (v35) contributes 0 classes: all 20 of its
range classes were RS-covered by v36.

Predicate vocabulary (v271 style): cap, floor, multiple,
exactly. Rule design (fixed BEFORE generation, deterministic):
predicate type rotates cap -> floor -> multiple -> exactly by
class index in table order; cap threshold = lo +
max(1, 3*span/5), floor threshold = lo + max(1, 2*span/5),
multiple = first multiplier of [1000, 500, 100, 50, 25, 10, 5,
4, 3, 2] with >=3 multiples and >=3 non-multiples in range
(fallback to cap when none qualifies — count disclosed in the
build log), exactly target = lo + span/2; the 15 question
values per rule follow the fixed in-range patterns emitted
into gen_corpus_v371.py (threshold, threshold-1, threshold+1,
bounds, quartiles and midpoints; multiples/non-multiples
spread for multiple rules). Every tested value lies inside
the leaf's base schema range — the profile is always the
stricter constraint. No pair rules in this tranche (the v271
precedent). Every profile targets DISTINCT leaves within
itself (the v23 guard).

## 2. Profiles (fixed BEFORE any generation)

Profile ids are allocated NEW starting at P1890 per the
tranche brief (the current on-disk highest is P1884); other
lanes also allocate from P1890 in parallel — collisions are
expected and the coordinator renumbers at integration; this
lane is internally consistent, sequential, no gaps. v371
train = **P1890–P1892** (3 profiles x 4 rules = 12 rules, in
§1 table order); v371 holdout = **P1893/P1894** (reserved —
never in any train/dev record; the generator asserts this).
Shape follows the supply (the v341 final-pass precedent): no
leaf is reused to pad the tranche and no ineligible leaf is
admitted to fill it.

Holdout profiles (2 x 4 rules x 15 = 120 total; generated
FIRST; every rule re-predicates one of the first 8 train
leaves (§1 items 1–8) — P1893 over items 1–4, P1894 over
items 5–8 — each with the NEXT predicate type in the rotation
from its train rule, a different threshold and different
question values (the v361 larger-supply pattern) — so holdout
prompts are disjoint from train prompts by construction as
well as by the zero-overlap gate).

## 3. Batch order

0. This plan (written before generating).
1. **Holdout-v371** — RS from P1893/P1894 only, split
   `held_out_v371`, zero prompt overlap against every v1–v369
   file, gated in-generator.
2. **RS early-era residue** — profiles P1890–P1892 (part
   `rs_early_residue`), prompt-deduped against ALL prior files
   + holdout-v371.
3. **Finalize (staging)** — additions assembly into the staging
   dir, manifest_v371_addendum.json, BUILD_V371_LOG.md
   completion. NO corpus write, NO git commit/push, NO
   coverage refresh.

Split quota: the v318/v341 precedent sets the RS split quota
to the rule count (12 rules -> quota 12), so the realized
split is expected to be about train 168 / dev 12 (scenario
groups are 5-question blocks; the first groups in hash order
fill the dev quota).

Generator: `gen_corpus_v371.py` in hidden_files/v371probe/
(adapted from the v369 generator — same RS method — with
output paths redirected to the staging dir, version/profile/
part tokens updated, the 12 residue paths and fixed rule
specs of §1/§2 baked in as explicit literals, split quota 12,
and finalize rewritten to stage the additions + manifest
without corpus writes or coverage runs). Verifiers:
`verify_v371_common.py`, `verify_v371_rs.py`,
`verify_v371_holdout.py` in hidden_files/v371probe/ (adapted
from the v369 verifiers, re-pointed at the staged files; the
RS verifier's profile set is {P1890, P1891, P1892} and
the holdout verifier's is {P1893, P1894}).

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson
  library -> PM-only. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **PCS_PARENT_MUST**: remains in force for
  L2LISP-subinterface and MFR-subinterface — never touched.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).
