# Corpus v370 plan — LANE A staging (RS, early-era grounds residue: router LISP v24 + policy v26 + crypto v28, FULL pass under the CURRENT selection rule)

Status: written 2026-12-16 BEFORE any v370 generation, lane A
parallel-lane STAGING mode: all outputs land in the staging dir
`hidden_files/continuous-gen/staging/lane-a/v370/`; nothing is
written to `yang-learn/corpus/` and no git commit/push is made —
the coordinator copies the staged files in, re-runs the overlap
checker against the full on-disk corpus, and commits in version
order. Method: pyang facts only; yangson verdicts only vs
the scoped library UNMODIFIED (RS records carry
`validation: {tool: none}` per v23–v369 RS precedent — no yangson
arbitration applies to profile rules; base ranges are pyang
facts); fresh reserved holdout generated FIRST with zero prompt
overlap vs every earlier split/holdout/benchmark and vs the
v370 RS records, gated in-generator AND by an independent fresh
checker on the staged files; independent verification per
batch, 0 errors required; drops reported honestly, never
relabeled/padded. $0 spend. NO training, NO Hugging Face
publishing, NO dashboard/coverage refresh in this tranche.

WHY THESE SUPPLIES (machine-checked 2026-12-16, derive_v370.py +
derive_out.txt + selected_v370.json in hidden_files/v370probe/;
each ground generator's own class table is its RANGE_SPECS list,
parsed via AST with its P_* path constants resolved from the
same file; v24 additionally carries ONE range class outside
RANGE_SPECS, in _special_cases_train: lisp_lisplist_key_range;
every class re-verified against the pyang wide-facts cache —
fact present, type identical to the table, the leaf's own
must/when status read from the cache):

Supply 1 — router LISP ground (ground tranche v24, era RS pass
v25): the v24 RANGE_SPECS table holds 10 range classes plus the
1 special-case lisp-list key class = 11 range classes. The era
RS pass (v25) covered 8 distinct range leaf paths (parsed
machine-checked from the gen_corpus_v25.py P_* path constants;
all 8 present in the v24 table). Under the CURRENT selection
rule — single (non-union) ranges with width at least 6, not
previously RS-covered, with key-target and choice-case range
classes COUNTING as eligible (the v46/v48 precedent and the
v337–v369 derivations; the era plain-only convention is NOT
applied) — 2 of the 3 remaining range classes are eligible and
1 is excluded: the locator-set priority-and-weight decrement
leaf (int16 -255..-1) carries its OWN when-gate
(`boolean(../track-peers)` on the leaf itself, per the cached
fact), so it fails the must/when-free ground filter replicated
in every v345–v369 derivation. The 2 eligible are both
key-target classes (instance-list key and lisp-list key),
which COUNT under the current rule. The coordinator's
inventory estimate of ~2 classes is CONFIRMED.

Supply 2 — policy ground (ground tranche v26, era RS pass
v27): the v26 RANGE_SPECS table holds 19 range classes. The
era RS pass (v27) covered 15 distinct range leaf paths (parsed
machine-checked from the gen_corpus_v27.py P_* path constants;
all 15 present in the v26 table, in the table's full-schema
path form). Of the 4 remaining range classes, 0 are eligible
and 4 are excluded under the current rule: 3 are union classes
(class-map match dscp, match precedence, match vlan value)
and 1 has width < 6 (policy-map priority level, uint8 1..2).
The three string-length special classes of v26 (class-map name
1..205, class-map description 1..200, policy-map description
1..200) are NOT range classes — they are string-length classes,
not single-range numeric leaves, and their paths are absent
from the wide-facts cache — so they are not in the ground
range table and are not eligible. The coordinator's inventory
estimate of ~6 classes is NOT confirmed: this supply derives
to **0 eligible** and contributes NO records; it is NOT padded.
After this tranche the policy ground's eligible RS supply is
EXHAUSTED under the current rule (15 v27 of 15 single-range
width>=6 must/when-free range classes; the enumeration classes
keep their v26 IV/SR/TE depth only).

Supply 3 — crypto ground (ground tranche v28, era RS pass
v29): the v28 RANGE_SPECS table holds 35 range classes. The
era RS pass (v29) covered 28 distinct range leaf paths (parsed
machine-checked from the gen_corpus_v29.py P_* path constants
— 30 distinct paths in total, 2 of them enumeration leaves;
all 28 range paths present in the v28 table). Under the
current rule ALL 7 remaining range classes are eligible and 0
are excluded (no remaining class is multi-range/union, none
has width < 6, none carries its own must/when gate). The
coordinator's inventory estimate of ~9 classes is superseded
by this machine-checked count of 7.

Combined: 9 eligible classes (lisp 2 + policy 0 + crypto 7),
9 rules x 15 questions = 135 RS records, under the
~2,000-record single-tranche bound, so the pass is NOT split.
After this tranche the eligible RS supply of all three grounds
is EXHAUSTED under the current rule (lisp 8 v25 + 2 here = 10
of 10 eligible; policy 15 of 15; crypto 28 v29 + 7 here = 35
of 35 range classes). One derivation note: the RS-covered
policy bandwidth percent fact's cached type is the typedef
form `policy-percent-type range 1..100 -> uint8 range 1..100`
where the v26 table writes `uint8 range 1..100` — same range,
typedef expansion only; it is RS-covered either way and does
not affect the residue.

Baseline (per tranche brief, 2026-12-16): corpus v369
complete; train 238,849 / dev 15,545 / holdouts 50,057. This
is a DEPTH tranche over leaves already evidenced in v24/v28,
so coverage is expected to stay flat — the gain is RS depth,
reported as such (the coordinator confirms coverage at
integration; no refresh is run here).

## 1. Source paths (pyang facts, re-verified 2026-12-16)

9 range classes selected from the three ground tables, in
supply order (task order: lisp, policy, crypto) and table
order within each ground. Per-supply counts: lisp 2,
policy 0, crypto 7.

- `/native/router/lisp/instance-container/instance-list/instance-id` — uint32 range 0..16777214
- `/native/router/lisp-list/lisp` — uint16 range 1..65520
- `/native/crypto/call/admission/limit/all/in-negotiation-sa` — uint32 range 10..99999
- `/native/crypto/ikev2/cluster-options/primary/overload-limit` — uint8 range 50..99
- `/native/crypto/ikev2/cluster-options/primary/weight/crypto-load` — uint8 range 0..100
- `/native/crypto/ikev2/cluster-options/primary/weight/system-load` — uint8 range 0..100
- `/native/crypto/ikev2/cluster-options/secondary/load-normalization` — uint16 range 1..100
- `/native/crypto/ikev2/cluster-options/slave/update` — uint32 range 100..60000
- `/native/crypto/ikev2/cluster-options/slave/max-session` — uint32 range 1..100000

Excluded (5): lisp decrement — when-gated leaf (its own
when `boolean(../track-peers)`), fails the must/when-free
ground filter; policy dscp / precedence / vlan value — union
classes; policy priority level — width 1 < 6. The v26
string-length special classes are not range classes (see
WHY above).

Predicate vocabulary (v271 style): cap, floor, multiple,
exactly. Rule design (fixed BEFORE generation, deterministic):
predicate type rotates cap -> floor -> multiple -> exactly by
class index in the combined table order; cap threshold = lo +
max(1, 3*span/5), floor threshold = lo + max(1, 2*span/5),
multiple = first multiplier of [1000, 500, 100, 50, 25, 10, 5,
4, 3, 2] with >=3 multiples and >=3 non-multiples in range
(fallback to cap when none qualifies — count disclosed in the
build log), exactly target = lo + span/2; the 15 question
values per rule follow the fixed in-range patterns emitted
into gen_corpus_v370.py (threshold, threshold-1, threshold+1,
bounds, quartiles and midpoints; multiples/non-multiples
spread for multiple rules). Every tested value lies inside
the leaf's base schema range — the profile is always the
stricter constraint. No pair rules in this tranche (the v271
precedent). Every profile targets DISTINCT leaves within
itself (the v23 guard).

## 2. Profiles (fixed BEFORE any generation)

Profile ids are allocated NEW starting at P1885 per the
tranche brief (the current on-disk highest is P1884); other
lanes also allocate from P1885 in parallel — collisions are
expected and the coordinator renumbers at integration; this
lane is internally consistent, sequential, no gaps. v370
train = **P1885–P1887** (3 profiles: 4+4+1 rules = 9
rules, in §1 table order); v370 holdout = **P1888/P1889**
(reserved — never in any train/dev record; the generator
asserts this). Shape follows the supply (the v341 final-pass
precedent): no leaf is reused to pad the tranche and no
ineligible leaf is admitted to fill it.

Holdout profiles (2 x 4 rules x 15 = 120 total; generated
FIRST; every rule re-predicates one of the first 8 train
leaves (§1 items 1–8) — P1888 over items 1–4, P1889 over
items 5–8 — each with the NEXT predicate type in the rotation
from its train rule, a different threshold and different
question values (the v361 larger-supply pattern) — so holdout
prompts are disjoint from train prompts by construction as
well as by the zero-overlap gate).

## 3. Batch order

0. This plan (written before generating).
1. **Holdout-v370** — RS from P1888/P1889 only, split
   `held_out_v370`, zero prompt overlap against every v1–v369
   file, gated in-generator.
2. **RS early-era grounds residue** — profiles P1885–P1887
   (part `rs_early_residue`), prompt-deduped against ALL prior
   files + holdout-v370.
3. **Finalize (staging)** — additions assembly into the staging
   dir, manifest_v370_addendum.json, BUILD_V370_LOG.md
   completion. NO corpus write, NO git commit/push, NO
   coverage refresh.

Split quota: the v318/v341 precedent sets the RS split quota
to the rule count (9 rules -> quota 9), so the realized split
is expected to be about train 126 / dev 9 (scenario groups are
5-question blocks; the first groups in hash order fill the
dev quota).

Generator: `gen_corpus_v370.py` in hidden_files/v370probe/
(adapted from the v369 generator — same RS method — with
output paths redirected to the staging dir, version/profile/
part tokens updated, the 9 residue paths and fixed rule
specs of §1/§2 baked in as explicit literals, split quota 9,
and finalize rewritten to stage the additions + manifest
without corpus writes or coverage runs). Verifiers:
`verify_v370_common.py`, `verify_v370_rs.py`,
`verify_v370_holdout.py` in hidden_files/v370probe/ (adapted
from the v369 verifiers, re-pointed at the staged files; the
RS verifier's profile set is {P1885, P1886, P1887} and
the holdout verifier's is {P1888, P1889}).

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson
  library -> PM-only. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **PCS_PARENT_MUST**: remains in force for
  L2LISP-subinterface and MFR-subinterface — never touched
  (no LISP leaf in this tranche is a subinterface leaf; the
  two LISP classes are the instance-list key and the
  lisp-list key of the router LISP tree, and RS records build
  no instance state at all).
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).
