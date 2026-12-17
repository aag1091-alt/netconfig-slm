# Corpus v341 plan — DEPTH tranche 338 (RS, ip-under-AppGigabitEthernet profiles, SECOND pass, FULL-SUPPLY / FINAL pass over the eligible supply)

Status: written 2026-12-16 BEFORE any v341 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. Supplies are revisited in
first-pass order. WHY THIS SUPPLY (machine-checked 2026-12-16,
probe_one.py + derive_v341.py in hidden_files/v341probe/, one
supply probed per process): the assigned supply for this tranche,
isis-under-AppGigabitEthernet (ground IV/SR/TE v168, first RS pass
v169), was probed FIRST this run and is already EXHAUSTED — the
probe reports exactly 42 classes, 24 range / 18 enumeration, 24
SR/TE-eligible, 0 PRE_EXCLUDED, matching the v168 derivation; v169
RS used all 24 range classes; REMAINING_ELIGIBLE 0 with 0 classes
excluded under the selection rule (v169 was a full-supply first
pass over that supply's 24 range leaves). Per the tranche
instruction, this tranche therefore moves to the NEXT
AppGigabitEthernet supply in version order,
ip-under-AppGigabitEthernet (ground IV/SR/TE v170, first RS pass
v171), probed in its own separate process this run: exactly 35
classes, 35 range / 0 enumeration, 27 SR/TE-eligible, 0
PRE_EXCLUDED, matching the v170 derivation; v171 RS used 24 range
classes; REMAINING_ELIGIBLE 10 with 1 class excluded under the
selection rule (the width<6 `igmp/version` uint8 1..3 leaf). This
tranche is the SECOND and FINAL RS pass over that supply,
FULL-SUPPLY: it RS-targets ALL 10 eligible range classes
remaining after v171, disjoint from the v171 leaves by
construction (machine-checked in the derivation, §1). 10 rules ×
15 questions = 150 RS records (under the ~2,000-record
single-tranche bound, so no split of the pass is needed). After
this tranche the eligible RS supply of the v170
ip-under-AppGigabitEthernet tree is EXHAUSTED under the
selection rule (34 of 35 range classes RS-covered; the width<6
`igmp/version` class keeps its v170 IV/SR/TE depth; there are no
enumeration classes in this supply).
RS-only: hand-authored deployment profiles embedded in the
prompt, each rule a declarative predicate over one v170-ground
range leaf, 15 questions per rule, verdicts computed by the
predicate in the generator and re-evaluated independently by
fresh checker code that parses the rule text and the tested
value back out of the prompt. RS records carry
`validation: {tool: none}` — no yangson arbitration applies to
profile rules (v23–v340 RS precedent); the base schema facts
(ranges) come from pyang only, via `gen_corpus_v4.wide_facts` /
the v170 generator's `classes()` table, and every rule's source
path is a real constrained fact in that supply (re-verified
2026-12-16, §1 — the v170 derivation re-run this run in the RS
form: exactly 35 classes, 35 range / 0 enumeration, 27
SR/TE-eligible, 0 PRE_EXCLUDED, matching the v170 derivation; all
10 selected range paths present in the wide facts with types
identical to the §1 values, must/when-free on every leaf, AND
present in the v170 train/dev/holdout records, none among the 24
v171 RS leaves, and the 10 are exactly ALL the eligible classes
remaining in table order after the v171 selection under the
selection rule — machine-checked in derive_v341.py +
derive_out.txt in hidden_files/v341probe/, ALL_CLASSES_OK True;
the relative selection is identical, in order, to the v338
selection over the FastEthernet counterpart supply).
Selection rule for this pass (unchanged from v281–v340): in
`classes()` table order, single (non-union) ranges with width
at least 6, admitting prompt nouns whose digits are
protocol-inherent or schema-inherent (the L2-factor leaves are
spelled as in the schema; the v297/v289/v292 precedents). Of the
11 range classes remaining after v171, 10 are eligible under
this rule and 1 is excluded (width<6, disclosed in §1).
SHAPE (disclosed, following the v318/v325/v332/v338 final-pass
precedent — the shape follows the supply, no leaf is reused to
pad the tranche to the standard 360 and no ineligible leaf is
admitted to fill it): 10 distinct leaves fill two standard
4-rule train profiles (8 leaves) plus one final 2-rule train
profile, so this tranche is 10 rules × 15 questions = 150 RS
records, and the holdout keeps the standard shape, 2 profiles ×
4 rules × 15 = 120 records. Every profile targets DISTINCT
leaves within itself (the v23 guard); the 2-rule profile
trivially does. No pair rules are authored in this tranche: all
rules are standalone cap/floor/multiple/exactly predicates (the
v271 precedent). The holdout profiles re-predicate 8 of the
train leaves with different predicates, thresholds and question
values (the v23 precedent), so holdout prompts are disjoint
from train prompts by construction as well as by the
zero-overlap gate. No Codex gate.
Corpus v1–v340 files are FROZEN. All v341 work lands as new
files: `gen_corpus_v341.py`, `corpus/parts_v341/`,
`corpus/train_v341_additions.jsonl`,
`corpus/dev_v341_additions.jsonl`, `corpus/holdout_v341.jsonl`,
`corpus/BUILD_V341_LOG.md`, `corpus/manifest_v341_addendum.json`,
`verify_v341_rs.py`, `verify_v341_holdout.py`,
`verify_v341_common.py`. This tranche launches NO training,
spends $0, and publishes nothing to Hugging Face — its records
land in later snapshots. The public coverage data / dashboard
refresh IS done in this tranche (it is batched every 5 tranches
by the coordinator and v341 is due; it follows the tranche's
finalize commit, per the v336 coverage-refresh precedent).

Baseline (verified 2026-12-16 by line count / manifest
accounting): corpus total **219,129 train**, dev 14,085,
holdouts total 46,697. Coverage after v340 (strict,
v3_coverage.py, last refresh): **75,194 raw / 39,780 normalized** of
154,052 / 68,248 eligible (goal 77,026 raw = 50%; 75,194 =
97.6% of the goal).
This is a DEPTH tranche over leaves already evidenced in v170,
so coverage is expected to stay flat — the gain is RS depth,
reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-16)

10 range classes selected from the v170 `classes()` table (the
v170 derivation re-run 2026-12-16: exactly 35 classes, 35
range / 0 enumeration, 27 SR/TE-eligible, 0 PRE_EXCLUDED;
every selected path present in transparent form, type/range
identical to the values below, `must=[]` / `when=[]` on every
leaf by the v170 class filter, all 10 present in the v170
records, none among the 24 v171 RS leaves, and the 10 are
exactly all the eligible classes remaining in table order
after the v171 selection under the selection rule above —
machine-checked in derive_v341.py). Prompt nouns spell
schema-inherent digits as in the schema (see the selection
rule above). All paths are under
`/native/interface/AppGigabitEthernet/ip`.

- `igmp/helper-address/udl/MFR` — uint32 range 0..2147483647
- `igmp/mroute-proxy/MFR` — uint32 range 0..2147483647
- `igmp/tcn/query/count` — uint16 range 1..10
- `igmp/tcn/query/interval` — uint16 range 1..255
- `igmp/v3-query-max-response-time` — uint16 range 1..3175
- `router-ospf/ospf/message-digest-key/id` — uint8 range 1..255
- `router-ospf/ospf/message-digest-key/md5/auth-type` — uint8 range 0..7
- `router-ospf/ospf/multi-area/multi-area-id-cost/cost` — uint32 range 1..65535
- `router-ospf/ospf/multi-area/multi-area-id-delay/delay/normalize/interval` — uint32 range 1..16777215
- `router-ospf/ospf/multi-area/multi-area-id-delay/delay/normalize/offset` — uint32 range 0..16777215

NOT RS targets in this tranche: the one remaining range class
of the v170 supply — the width<6 `igmp/version` leaf (uint8
1..3), excluded at plan time under this rule, unchanged from
v281–v340 — it keeps its v170 IV/SR/TE depth. There are no
enumeration classes in the v170 GO set. The
isis-under-AppGigabitEthernet supply (v168/v169) is likewise
not a target in this tranche: its eligible RS supply was
exhausted by v169 itself (probe evidence above).

Predicate vocabulary (v271 style): cap, floor, multiple,
exactly. Every tested value lies inside the leaf's base schema
range — the profile is always the stricter constraint.

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (…P1463/P1464 v340
holdout — verified by a corpus-wide profile-id scan in
derive_v341.py, highest in use = P1464).
v341 train = **P1465–P1467**; v341 holdout = **P1468/P1469**
(reserved — never in any train/dev record; the generator
asserts this).
Train profiles (3 profiles, 10 rules × 15 = 150 total). Leaf
letters in §1 order: A = igmp helper-address MFR, B = igmp
mroute-proxy MFR, C = igmp tcn query count, D = igmp tcn query
interval, E = igmp v3-query-max-response-time, F = ospf
message-digest-key id, G = ospf message-digest-key md5
auth-type, H = ospf multi-area cost, I = ospf multi-area
delay-normalize interval, J = ospf multi-area delay-normalize
offset. Rule design carried from v338 (the identical
FastEthernet supply second/final pass) unchanged — predicates,
thresholds and question values are the v338 second-pass design
applied to the AppGigabitEthernet leaves (the ranges are
identical; only the interface list type in the paths, the
profile ids and the profile titles' pass wording change, so no
prompt can collide with a v338 record — gated by the dedupe
check against every earlier file).

- **P1465 ip igmp helper proxy second pass standard**: (1) A cap
  1000000000; (2) B floor 1000000; (3) C cap 8; (4) D multiple
  of 5.
- **P1466 ip ospf key second pass standard**: (1) E floor 500;
  (2) F cap 200; (3) G exactly 3; (4) H multiple of 1000.
- **P1467 ip ospf multi-area second pass standard**: (1) I cap
  10000000; (2) J floor 1000000.

Holdout profiles (2 × 4 rules × 15 = 120 total; generated
FIRST; every rule re-predicates a train leaf with a different
predicate/threshold from its train rule — the v23 precedent;
rule design carried from the v338 holdout):

- **P1468 ip holdout second pass standard**: (1) A floor
  500000000; (2) B cap 2000000000; (3) D floor 100; (4) E cap
  2000.
- **P1469 ip holdout second pass relation standard**: (1) F
  multiple of 10; (2) G cap 5; (3) H floor 10000; (4) I
  multiple of 100000.

Leaf accounting: train rules touch 10 leaf-slots over 10
distinct range leaves (every leaf exactly 1 slot). Holdout
rules touch 8 further leaf-slots over 8 of the train leaves,
each with a different predicate and threshold from its train
rule. The width<6 igmp/version class is disclosed above as
not an RS target.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v341** — RS from P1468/P1469 only, split
   `held_out_v341`, zero prompt overlap against every v1–v340
   file, gated in-generator.
2. **RS ip-under-AppGigabitEthernet** — profiles P1465–P1467
   (part `rs_ageip`).
3. **Finalize** — additions assembly, manifest_v341_addendum
   with strict coverage before/after, BUILD_V341_LOG
   completion, git freeze check on v1–v340 files.
4. **Coverage refresh** — regenerate the coverage data +
   dashboard through v341 (the every-5-tranches batch, due at
   v341; the v336 precedent commit 89ca2220f), run the coverage
   tests, push main + gh-pages, verify.

Split quota: the v318 precedent sets the RS split quota to the
rule count (10 rules → quota 10), so the realized split is
expected to be train 140 / dev 10 regardless of hash order
(scenario groups are 5-question blocks; the first groups in
hash order fill the dev quota).

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V341_LOG.md entry → commit,
direct to main. No "Co-Authored-By: Muse" trailer. Publishing:
push to origin is authorized (Avinash, 2026-12-02); the coverage
Pages / dashboard refresh IS done in this tranche (see batch 4
above), and the slm.aag1091.com public-log clone is NOT touched
in this tranche. Hugging Face publishing still waits.

Generator: `gen_corpus_v341.py` (adapted from
gen_corpus_v338.py; disclosed adaptations: version v338 → v341
throughout, profile ids P1425-P1427/P1428/P1429 → P1465-P1467 train /
P1468/P1469 holdout, interface list type
FastEthernet → AppGigabitEthernet in all 10 source paths,
supply v170 (first pass v171) replacing the FastEthernet
counterpart supply v160/v161, part name rs_feip → rs_ageip,
split quota unchanged at 10, finalize base-file set extended
through v340, coverage dir v338cov → v341cov and the carried
coverage output names before332/after332 → before341/after341,
tranche 335 → 338, RS precedent lists extended through v340,
the carried `_rs_profiles318` / `_rs_profiles_holdout318`
function names renamed to `_rs_profiles341` /
`_rs_profiles_holdout341`, the finalize blocker text updated
for the ip-under-AppGigabitEthernet second/final full-supply
RS pass: the B1 tail now cites the 63 NO-GO
AppGigabitEthernet classes of the v164 probe and the ospfv3
multi-area-id-cost rejection list extended with v166).
The adapted generator is diffed against gen_corpus_v338.py
(normalizing the renamed tokens) before any generation; the
only differences are the intended version/profile/supply/shape
changes above.
Verifiers: `verify_v341_common.py`, `verify_v341_holdout.py`,
`verify_v341_rs.py` (adapted from the v338 verifiers, same
token changes, with the RS verifier's profile set
{P1465, P1466, P1467} and the holdout verifier's
{P1468, P1469}).

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson
  library → PM-only. The same absence holds for the
  modules/classes documented in v61/v65/v72/v76/v78/v80/v84/
  v86/v88/v90/v92/v93, the 21 NO-GO classes of the v270 probe,
  the 34 NO-GO classes of the v272 probe, and the 55 NO-GO
  classes of the v280 companion probe. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **PCS_PARENT_MUST** (v235): RESOLVED for
  Port-channel-subinterface by the v280 companion-state
  extension; remains in force for L2LISP-subinterface and
  MFR-subinterface, whose companion parents are reserved
  holdout lists, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).
