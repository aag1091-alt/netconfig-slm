# Corpus v352 plan — LANE C staging (RS, VirtualPortGroup interface-native + ucse interface-native combined small supplies, FULL pass under the CURRENT selection rule)

Status: written 2026-12-16 BEFORE any v352 generation, lane C
parallel-lane STAGING mode: all outputs land in the staging dir
`hidden_files/continuous-gen/staging/lane-c/v352/`; nothing is
written to `yang-learn/corpus/` and no git commit/push is made —
the coordinator copies the staged files in, re-runs the overlap
checker against the full on-disk corpus, and commits in version
order. Method: pyang facts only; yangson verdicts only vs the
scoped library UNMODIFIED (RS records carry
`validation: {tool: none}` per v23–v349 RS precedent — no yangson
arbitration applies to profile rules; base ranges are pyang
facts); fresh reserved holdout generated FIRST with zero prompt
overlap vs every earlier split/holdout/benchmark and vs the
v352 RS records, gated in-generator AND by an independent fresh
checker on the staged files; independent verification per
batch, 0 errors required; drops reported honestly, never
relabeled/padded. $0 spend. NO training, NO Hugging Face
publishing, NO dashboard/coverage refresh in this tranche.

WHY THESE SUPPLIES (machine-checked 2026-12-16, probe_light352.py
+ probe_vpg_out.txt + probe_ucse_out.txt + selected_v352_vpg.json
+ selected_v352_ucse.json in hidden_files/v352probe/, ONE supply
per probe process): this tranche combines TWO small supplies
(the v348 small-supply exception):
(1) VirtualPortGroup interface-native (ground IV/SR/TE v236,
first RS pass v237 over 24 of 39 range classes). The probe
replicates the ground classes() table from the v236 probe's
machine-checked GO list: exactly 57 interface-native classes
(39 range / 18 enumeration), matching the v236 plan §1;
AST extraction from gen_corpus_v237.py machine-checks 24
RS-covered paths (all present in the classes table); a text
scan of every other gen_corpus_v*.py finds no later RS pass
over the remaining candidates. 15 range classes remain; under
the CURRENT selection rule (single non-union ranges, width
>= 6, not previously RS-covered, key-target and choice-case
classes COUNTING as eligible — the v46/v48 precedent and the
v337–v349 derivations) 8 are eligible and 7 are excluded: the
plim cos-value2–cos-value8 classes, whose type text carries a
typedef chain with two range clauses
(`ios-types:cos-type range 0..7 -> uint8 range 0..7`), so they
are not single ranges (the v349 metric-type precedent).
(2) ucse interface-native (ground IV/SR/TE v242, first RS pass
v243 over 24 of 47 range classes). The probe: exactly 68
interface-native classes (47 range / 21 enumeration), matching
the v242 plan §1; AST extraction from gen_corpus_v243.py
machine-checks 24 RS-covered paths; 23 range classes remain,
of which 10 are eligible and 13 excluded (the same 7
cos-value2–8 typedef-chain classes, and the 6 private-vlan
union-range classes `uint16 range 2..1001 | 1006..4094`).
Every one of the 18 selected classes was re-verified present
in the cached wide facts with type identical to the ground
classes() table and must/when-free, and present in the ground
train/dev/holdout records (probe_light352.py:
ALL_REM_FACTS_OK True for both supplies).
INVENTORY NOTE (honest discrepancy vs the coordinator's
advance inventory of ~7 / ~14 remaining eligible): the
machine-checked derivation finds 8 / 10. For VirtualPortGroup
the estimate missed that precedence-value2–8 are plain
single ranges while cos-value2–8 are not; for ucse it did not
separate the 6 union-range private-vlan classes and the 7
typedef-chain cos classes from the eligible set. FULL-SUPPLY
takes all 18 eligible classes.
DERIVATION DISCLOSURE (wide-facts-cache fallback): the
derivation replicates the selection rule over the ground
tranches' own machine-checked probe outputs (the v236/v242
yangson arbitration result JSONs) and re-verifies every
candidate against the cached pyang wide facts — the
wide-facts-cache fallback of the v345/v348 derivations; no
full classes() chain load was run.

Combined shape: 18 rules x 15 questions = 270 RS records,
under the ~2,000-record single-tranche bound. After this
tranche the eligible RS supply of BOTH grounds is EXHAUSTED
under the current rule (VirtualPortGroup: 32 of 39 range
classes RS-covered, 24 v237 + 8 here, the 7 cos typedef-chain
classes stay rule-excluded and the 18 enumeration classes keep
their v236 IV/SR/TE depth; ucse: 34 of 47 range classes
RS-covered, 24 v243 + 10 here, the 13 excluded classes stay
rule-excluded and the 21 enumeration classes keep their v242
IV/SR/TE depth). The deferred protocol subtrees
(VirtualPortGroup ip/ipv6, ucse ipv6) are NOT in either supply
and are untouched.

Baseline (verified 2026-12-16): corpus v349 complete; train
226,454 / dev 14,620 / holdouts 47,777; coverage 75,194 raw /
39,780 normalized (97.6%). This is a DEPTH tranche over leaves
already evidenced in v236/v242, so coverage is expected to
stay flat — the gain is RS depth, reported as such (the
coordinator confirms coverage at integration; no refresh is
run here).

## 1. Source paths (pyang facts, re-verified 2026-12-16)

18 range classes, in ground classes()-table order
(VirtualPortGroup supply first, then ucse supply).

VirtualPortGroup (ground v236; prefix
`/native/interface/VirtualPortGroup`):

- A `/native/interface/VirtualPortGroup/carrier-delay/down/msec` — uint16 range 0..1000
- B `/native/interface/VirtualPortGroup/plim/qos/input/map/ip/precedence/precedence-value2` — uint8 range 0..7
- C `/native/interface/VirtualPortGroup/plim/qos/input/map/ip/precedence/precedence-value3` — uint8 range 0..7
- D `/native/interface/VirtualPortGroup/plim/qos/input/map/ip/precedence/precedence-value4` — uint8 range 0..7
- E `/native/interface/VirtualPortGroup/plim/qos/input/map/ip/precedence/precedence-value5` — uint8 range 0..7
- F `/native/interface/VirtualPortGroup/plim/qos/input/map/ip/precedence/precedence-value6` — uint8 range 0..7
- G `/native/interface/VirtualPortGroup/plim/qos/input/map/ip/precedence/precedence-value7` — uint8 range 0..7
- H `/native/interface/VirtualPortGroup/plim/qos/input/map/ip/precedence/precedence-value8` — uint8 range 0..7

ucse (ground v242; prefix `/native/interface/ucse`):

- I `/native/interface/ucse/carrier-delay/down/msec` — uint16 range 0..1000
- J `/native/interface/ucse/carrier-delay/up/seconds` — uint8 range 0..60
- K `/native/interface/ucse/plim/qos/input/map/ip/precedence/precedence-value2` — uint8 range 0..7
- L `/native/interface/ucse/plim/qos/input/map/ip/precedence/precedence-value3` — uint8 range 0..7
- M `/native/interface/ucse/plim/qos/input/map/ip/precedence/precedence-value4` — uint8 range 0..7
- N `/native/interface/ucse/plim/qos/input/map/ip/precedence/precedence-value5` — uint8 range 0..7
- O `/native/interface/ucse/plim/qos/input/map/ip/precedence/precedence-value6` — uint8 range 0..7
- P `/native/interface/ucse/plim/qos/input/map/ip/precedence/precedence-value7` — uint8 range 0..7
- Q `/native/interface/ucse/plim/qos/input/map/ip/precedence/precedence-value8` — uint8 range 0..7
- R `/native/interface/ucse/switchport-config/switchport/private-vlan/trunk/native/vlan/vlans` — uint16 range 1..4094

Excluded (20): VirtualPortGroup cos-value2–8 (7, typedef-chain
type text, not single ranges); ucse cos-value2–8 (7, same);
ucse private-vlan primary-range/secondary-range union classes
(6, `uint16 range 2..1001 | 1006..4094`).

Predicate vocabulary (v271 style): cap, floor, multiple,
exactly. Rule design (fixed BEFORE generation, deterministic,
the v345 formulas): predicate type rotates cap -> floor ->
multiple -> exactly by class index in §1 order (A=cap, B=floor,
C=multiple, D=exactly, E=cap, ...); cap threshold = lo +
max(1, 3*span/5), floor threshold = lo + max(1, 2*span/5),
multiple = first multiplier of [1000, 500, 100, 50, 25, 10, 5,
4, 3, 2] with >=3 multiples and >=3 non-multiples in range
(fallback to cap when none qualifies — for the 0..7 leaves the
first qualifying multiplier is 3: 5 and 4 have only 2 multiples
in range), exactly target = lo + span/2; the 15 question
values per rule follow the fixed in-range patterns emitted
into gen_corpus_v352.py (threshold, threshold-1, threshold+1,
bounds, quartiles and midpoints; multiples/non-multiples
spread for multiple rules). Every tested value lies inside
the leaf's base schema range — the profile is always the
stricter constraint. No pair rules in this tranche (the v271
precedent). Every profile targets DISTINCT leaves within
itself (the v23 guard).

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (highest committed
on disk = P1616, machine-checked by a corpus-wide profile-id
scan 2026-12-16). v352 train = **P1652–P1656** (5 profiles:
four 4-rule profiles + one 2-rule tail profile = 18 rules, in
§1 order — shape follows the supply, no leaf reused to pad);
v352 holdout = **P1657/P1658** (reserved — never in any
train/dev record; the generator asserts this).

Train profiles:
- **P1652 virtualportgroup combined standard 01**: (1) A cap
  600; (2) B floor 2; (3) C multiple of 3; (4) D exactly 3.
- **P1653 virtualportgroup combined standard 02**: (1) E cap
  4; (2) F floor 2; (3) G multiple of 3; (4) H exactly 3.
- **P1654 ucse combined standard 01**: (1) I cap 600;
  (2) J floor 24; (3) K multiple of 3; (4) L exactly 3.
- **P1655 ucse combined standard 02**: (1) M cap 4;
  (2) N floor 2; (3) O multiple of 3; (4) P exactly 3.
- **P1656 ucse combined standard 03**: (1) Q cap 4;
  (2) R floor 1638.

Holdout profiles (2 x 4 rules x 15 = 120 total; generated
FIRST; every rule re-predicates one of the first 8 train
leaves (A–H) with the NEXT predicate type in the rotation
from its train rule, a different threshold and different
question values — the v23 precedent — so holdout prompts are
disjoint from train prompts by construction as well as by
the zero-overlap gate):
- **P1657 virtualportgroup combined holdout standard**:
  (1) A floor 400; (2) B multiple of 3; (3) C exactly 3;
  (4) D cap 4.
- **P1658 virtualportgroup combined holdout relation
  standard**: (1) E floor 2; (2) F multiple of 3; (3) G
  exactly 3; (4) H cap 4.

Leaf accounting: train rules touch 18 leaf-slots over 18
distinct range leaves (every leaf exactly 1 slot; 8
VirtualPortGroup + 10 ucse). Holdout rules touch 8 leaf-slots
over 8 of the train leaves (the VirtualPortGroup leaves A–H),
each with a different predicate and threshold from its train
rule. No eligible range leaves remain in either supply; the
excluded classes are disclosed in §1.

## 3. Batch order

0. This plan (written before generating).
1. **Holdout-v352** — RS from P1657/P1658 only, split
   `held_out_v352`, zero prompt overlap against every
   v1–v349 file, gated in-generator.
2. **RS VPG+ucse combined** — profiles P1652–P1656 (part
   `rs_vpg_ucse`), prompt-deduped against ALL prior files +
   holdout-v352.
3. **Finalize (staging)** — additions assembly into the
   staging dir, manifest_v352_addendum.json, BUILD_V352_LOG.md
   completion. NO corpus write, NO git commit/push, NO
   coverage refresh.

Split quota: the v318 precedent sets the RS split quota to
the rule count (18 rules -> quota 18), so the realized split
is expected to be about train 250 / dev 20 (scenario groups
are 5-question blocks; the first groups in hash order fill
the dev quota).

Generator: `gen_corpus_v352.py` in hidden_files/v352probe/
(adapted from gen_corpus_v348.py — same lane/staging form —
with output paths redirected to the v352 staging dir,
version/profile/part tokens updated, the 18 combined-supply
paths and fixed rule specs of §1/§2 baked in, split quota 18,
and finalize rewritten to stage the additions + manifest
without corpus writes or coverage runs).
Verifiers: `verify_v352_common.py`, `verify_v352_rs.py`,
`verify_v352_holdout.py` in hidden_files/v352probe/ (adapted
from the v348 verifiers, re-pointed at the staged files; the
RS verifier's profile set is {P1652..P1656} and the holdout
verifier's is {P1657, P1658}).

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson
  library -> PM-only. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **PCS_PARENT_MUST**: remains in force for
  L2LISP-subinterface and MFR-subinterface — never touched.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).
