# Corpus v369 plan — LANE C staging (RS, router-tree tail v90 ground residue, FULL pass under the CURRENT selection rule)

Status: written 2026-12-16 BEFORE any v369 generation, lane C
parallel-lane STAGING mode: all outputs land in the staging dir
`hidden_files/continuous-gen/staging/lane-c/v369/`; nothing is
written to `yang-learn/corpus/` and no git commit/push is made —
the coordinator copies the staged files in, re-runs the overlap
checker against the full on-disk corpus, and commits in version
order. Method: pyang facts only; yangson verdicts only vs
the scoped library UNMODIFIED (RS records carry
`validation: {tool: none}` per v23–v364 RS precedent — no yangson
arbitration applies to profile rules; base ranges are pyang
facts); fresh reserved holdout generated FIRST with zero prompt
overlap vs every earlier split/holdout/benchmark and vs the
v369 RS records, gated in-generator AND by an independent fresh
checker on the staged files; independent verification per
batch, 0 errors required; drops reported honestly, never
relabeled/padded. $0 spend. NO training, NO Hugging Face
publishing, NO dashboard/coverage refresh in this tranche.

WHY THIS SUPPLY (machine-checked 2026-12-16, derive_v369.py +
derive_out.txt + selected_v369.json in hidden_files/v369probe/;
the derivation replicates the gen_corpus_v90.classes() filter
over the pyang wide-facts cache — the wide-facts-cache fallback
of the v345/v349/v353/v357/v361/v364 derivations, since the chain
flags are not needed under the current rule — including the v90
plan §1 scoped-module filter, applied via each cached fact's
source (defining) module against scoped-library.json): the v90
ground generator's classes() table holds exactly 65 classes —
40 range / 25 enumeration — matching the v90 plan §1 derivation
(85 scoped candidates in the 36 chosen tail trees, 65 GO / 18
NO-GO, plus 2 PRE_EXCLUDED whose range forms the established
_values_for derivation cannot build: l2tp-class cookie size and
mab groupsize size). The coordinator's inventory estimate of
~54 classes for this supply is superseded by this machine-
checked count of 65 ground classes. The era RS pass (v91)
covered 25 distinct range leaf paths (parsed machine-checked
from the gen_corpus_v91.py P_* path constants — 24 rules, the
P292 pair rule counting both of its leaves; all 25 present in
the v90 table). Under the CURRENT selection rule — single
(non-union) ranges with width at least 6, not previously
RS-covered, with key-target and choice-case range classes
COUNTING as eligible (the v46/v48 precedent and the v337–v364
derivations; the v90/v91-era plain-only convention is NOT
applied) — ALL 15 remaining range classes are eligible and 0
are excluded (no remaining class is multi-range/union and none
has width < 6). Each of the 15 was re-verified present in the
cached wide facts with type identical to the classes() table
and must/when-free. 15 rules x 15 questions = 225 RS records,
under the ~2,000-record single-tranche bound, so the pass is
NOT split. After this tranche the eligible RS supply of the
v90 tail-tree ground is EXHAUSTED under the current rule
(25 v91 + 15 here = 40 of 40 range classes RS-covered; the 25
enumeration classes keep their v90 IV/SR/TE depth only).

Note on the two network-clock MFR leaves (§1 items 9 and 11):
these are numeric choice-case leaves of the network-clock tree
(the interface-name case leaf whose value is an interface
number), already IV-covered in v90 — NOT MFR-subinterface
leaves. The PCS_PARENT_MUST blocker concerns L2LISP- and
MFR-subinterface leaves under the interface trees; none is
touched here, and RS records build no instance state at all.

Baseline (per tranche brief, 2026-12-16): corpus v364
complete; train 238,199 / dev 15,490 / holdouts 49,577. This
is a DEPTH tranche over leaves already evidenced in v90, so
coverage is expected to stay flat — the gain is RS depth,
reported as such (the coordinator confirms coverage at
integration; no refresh is run here).

## 1. Source paths (pyang facts, re-verified 2026-12-16)

15 range classes selected from the v90 classes() table, in
table order (the derivation's sorted-facts order is the
classes() order). Per-tree counts: boot 1, eap 1, energywise 1,
fabric 1, iox 1, l2vpn-config 1, network-clock 5,
network-policy-v2 2, sampler 1, switch 1.

- `/native/boot/enable-break-per-switch/enable-break/switch` — uint8 range 1..16
- `/native/eap/method/fast/profile/pac-ttl` — uint32 range 1..700000000
- `/native/energywise/domain/security/shared-secret/zero/protocol/udp/port` — uint16 range 1..65000
- `/native/fabric/switching-mode/allow/truncated/threshold` — uint8 range 1..9
- `/native/iox/switch` — uint8 range 1..16
- `/native/l2vpn-config/connect/connect-config/source-interface/source-service-instance-id/destination-interface/destination-service-instance-id` — uint16 range 1..8000
- `/native/network-clock/input-source-list/interface/CEM-ACR` — uint8 range 0..255
- `/native/network-clock/input-source-list/interface/Loopback` — uint32 range 0..2147483647
- `/native/network-clock/input-source-list/interface/MFR` — uint32 range 0..2147483647
- `/native/network-clock/input-source/interface/CEM-ACR` — uint8 range 0..255
- `/native/network-clock/input-source/interface/MFR` — uint32 range 0..2147483647
- `/native/network-policy-v2/profile-v2/voice-signaling/vlan/dot1p/cos` — uint8 range 0..7
- `/native/network-policy-v2/profile-v2/voice-signaling/vlan/vlan-id-parameters/vlan-id` — uint16 range 1..4094
- `/native/sampler/mode/random/out-of` — uint16 range 2..32768
- `/native/switch/number` — uint8 range 1..16

Excluded (0): every remaining range class is single-range
with width >= 6. No remaining class is multi-range/union.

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
into gen_corpus_v369.py (threshold, threshold-1, threshold+1,
bounds, quartiles and midpoints; multiples/non-multiples
spread for multiple rules). Every tested value lies inside
the leaf's base schema range — the profile is always the
stricter constraint. No pair rules in this tranche (the v271
precedent). Every profile targets DISTINCT leaves within
itself (the v23 guard).

## 2. Profiles (fixed BEFORE any generation)

Profile ids are allocated NEW starting at P1879 per the
tranche brief (the current on-disk highest is P1863); other
lanes also allocate from P1861 in parallel — collisions are
expected and the coordinator renumbers at integration; this
lane is internally consistent, sequential, no gaps. v369
train = **P1879–P1882** (4 profiles: 4+4+4+3 rules = 15
rules, in §1 table order); v369 holdout = **P1883/P1884**
(reserved — never in any train/dev record; the generator
asserts this). Shape follows the supply (the v341 final-pass
precedent): no leaf is reused to pad the tranche and no
ineligible leaf is admitted to fill it.

Holdout profiles (2 x 4 rules x 15 = 120 total; generated
FIRST; every rule re-predicates one of the first 8 train
leaves (§1 items 1–8) — P1883 over items 1–4, P1884 over
items 5–8 — each with the NEXT predicate type in the rotation
from its train rule, a different threshold and different
question values (the v361 larger-supply pattern) — so holdout
prompts are disjoint from train prompts by construction as
well as by the zero-overlap gate).

## 3. Batch order

0. This plan (written before generating).
1. **Holdout-v369** — RS from P1883/P1884 only, split
   `held_out_v369`, zero prompt overlap against every v1–v364
   file, gated in-generator.
2. **RS tail-tree v90 residue** — profiles P1879–P1882 (part
   `rs_tail_residue`), prompt-deduped against ALL prior files
   + holdout-v369.
3. **Finalize (staging)** — additions assembly into the staging
   dir, manifest_v369_addendum.json, BUILD_V369_LOG.md
   completion. NO corpus write, NO git commit/push, NO
   coverage refresh.

Split quota: the v318/v341 precedent sets the RS split quota
to the rule count (15 rules -> quota 15), so the realized
split is expected to be about train 210 / dev 15 (scenario
groups are 5-question blocks; the first groups in hash order
fill the dev quota).

Generator: `gen_corpus_v369.py` in hidden_files/v369probe/
(adapted from the v364 generator — same RS method — with
output paths redirected to the staging dir, version/profile/
part tokens updated, the 15 residue paths and fixed rule
specs of §1/§2 baked in as explicit literals, split quota 15,
and finalize rewritten to stage the additions + manifest
without corpus writes or coverage runs). Verifiers:
`verify_v369_common.py`, `verify_v369_rs.py`,
`verify_v369_holdout.py` in hidden_files/v369probe/ (adapted
from the v364 verifiers, re-pointed at the staged files; the
RS verifier's profile set is {P1879, P1880, P1881, P1882} and
the holdout verifier's is {P1883, P1884}).

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson
  library -> PM-only. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **PCS_PARENT_MUST**: remains in force for
  L2LISP-subinterface and MFR-subinterface — never touched.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).
