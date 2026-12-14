# Corpus v275 plan — DEPTH tranche 272 (RS, Serial-subinterface profiles)

Status: written 2026-12-13 BEFORE any v275 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v274 supplied IV/SR/TE depth
over the 9 GO classes of the Serial-subinterface tree and explicitly
deferred RS to this tranche (the v272→v273 pattern). This tranche
supplies that RS: hand-authored deployment profiles embedded in
the prompt, each rule a simple declarative predicate over one
v274-ground range leaf, 15 questions per rule, verdicts computed
by the predicate in the generator and re-evaluated independently
by fresh checker code that parses the rule text and the tested
value back out of the prompt. RS records carry
`validation: {tool: none}` — no yangson arbitration applies to
profile rules (v23–v273 RS precedent); the base schema facts
(ranges) come from pyang only, via `gen_corpus_v4.wide_facts` /
the v274 generator's `classes()` table, and every rule's source
path is a real constrained fact in that supply (re-verified
2026-12-13, §1 — the v274 derivation re-run this run in the RS
form: exactly 9 classes, 8 range / 1 enumeration, 3 SR/TE-eligible,
0 PRE_EXCLUDED; all 8 range paths present in the wide facts with
types identical to the §1 values, must/when-free on every leaf,
AND present in the v274 train/dev/holdout records;
derive_v275.py + derive_out in hidden_files/v275probe/,
ALL_CLASSES_OK True).
Supply note: the v274 GO set carries only **8 range classes**
(plus 1 enumeration class, which is NOT an RS target in this
tranche — numeric predicates only, the v271 convention; the
enumeration class keeps its v274 IV/SR/TE depth). The standard
6-profile × 4-rule train shape (24 rule slots) therefore runs
over the 8 distinct range leaves with each leaf used in exactly
3 train profiles (the v201/v205 reuse precedent: 24 slots over
fewer leaves), under two guards held in full: no profile reuses
the same leaf in two of its rules (the v23 guard — every profile
targets 4 DISTINCT leaves), and the three rules predicated on any
one leaf use three DIFFERENT predicates (cap/floor/multiple/
exactly all distinct per leaf across its train profiles). No
pair rules are authored in this tranche: all rules are standalone
cap/floor/multiple/exactly predicates (the v271 precedent).
Holdout profiles predicate each of the 8 leaves exactly once,
using the one predicate that leaf does NOT carry in any train
profile (so every holdout rule differs from every train rule on
the same leaf in predicate as well as in threshold and question
values — stronger than the v23 precedent), so holdout prompts are
disjoint from train prompts by construction as well as by the
zero-overlap gate. No Codex gate.
Corpus v1–v274 files are FROZEN. All v275 work lands as new
files: `gen_corpus_v275.py`, `corpus/parts_v275/`,
`corpus/train_v275_additions.jsonl`,
`corpus/dev_v275_additions.jsonl`, `corpus/holdout_v275.jsonl`,
`corpus/BUILD_V275_LOG.md`, `corpus/manifest_v275_addendum.json`,
`verify_v275_rs.py`, `verify_v275_holdout.py`,
`verify_v275_common.py`. This tranche launches NO training,
spends $0, and publishes nothing to Hugging Face — its records
land in later snapshots.

Baseline (verified 2026-12-13 by line count / manifest
accounting): corpus total **196,699 train**, dev 12,539,
holdouts total 38,611. Coverage after v274 (strict,
v3_coverage.py): **75,189 raw / 39,775 normalized** of
154,052 / 68,250 eligible (goal 77,026 raw = 50%; 75,189 =
97.6% of the goal).
This is a DEPTH tranche over leaves already evidenced in v274,
so coverage is expected to stay flat — the gain is RS depth,
reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-13)

All 8 range classes of the v274 `classes()` table (the v274
derivation re-run 2026-12-13: exactly 9 classes, 8 range /
1 enumeration, 3 SR/TE-eligible, 0 PRE_EXCLUDED; every path
present in transparent form, type/range identical to the values
below, `must=[]` / `when=[]` on every leaf by the v274 class
filter, all 8 present in the v274 records). Prompt nouns are
digit-free shorthands (the v271 lesson): the ipv6 leaf is spelled
"ipv-six" in nouns and rule texts, never with a digit. All paths
are under the nested list prefix
`/native/interface/Serial-subinterface/Serial`.

- `backup/interface/CEM-ACR` — uint8 0..255
- `backup/interface/Loopback` — uint32 0..2147483647
- `backup/interface/MFR` — uint32 0..2147483647
- `ipv6/nd/ra/interval/interval_sec` — uint16 4..65535
- `ipv6/nd/ra/specific-route/lifetime` — uint32 0..4294967295
- `uplink-extension/interface/CEM-ACR` — uint8 0..255
- `uplink-extension/interface/Loopback` — uint32 0..2147483647
- `uplink-extension/interface/MFR` — uint32 0..2147483647

NOT an RS target in this tranche: the 1 enumeration class
(`ipv6/nd/ra/specific-route/preference` {High, Medium, Low}) —
it keeps its v274 IV/SR/TE depth. The 3 NO-GO classes of the
v272 probe round's Serial slice stay excluded at plan time.

Predicate vocabulary (v271 style): cap, floor, multiple,
exactly. Every tested value lies inside the leaf's base schema
range — the profile is always the stricter constraint.

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (…P1005/P1006 v273
holdout; v274 authored no RS profiles — verified by a
corpus-wide profile-id scan this run, highest in use = P1006).
v275 train = **P1007–P1012**; v275 holdout = **P1013/P1014**
(reserved — never in any train/dev record; the generator
asserts this).
Train profiles (4 rules × 15 = 60 each, 360 total). Leaf
letters: A = backup CEM-ACR, B = backup Loopback, C = backup
MFR, D = ipv-six interval-sec, E = ipv-six lifetime,
F = uplink CEM-ACR, G = uplink Loopback, H = uplink MFR.

- **P1007 Serial-subinterface backup standard**: (1) A cap 200;
  (2) B floor 1000; (3) C multiple of 5; (4) D exactly 3600.
- **P1008 Serial-subinterface uplink standard**: (1) E cap
  1000000; (2) F floor 10; (3) G multiple of 5; (4) H exactly
  1000.
- **P1009 Serial-subinterface backup second standard**: (1) D
  cap 10000; (2) A floor 10; (3) B multiple of 10; (4) C
  exactly 1000.
- **P1010 Serial-subinterface uplink second standard**: (1) H
  cap 1000000; (2) E floor 1000; (3) F multiple of 5; (4) G
  exactly 5000.
- **P1011 Serial-subinterface backup third standard**: (1) B
  cap 500000; (2) C floor 100; (3) D multiple of 5; (4) A
  exactly 100.
- **P1012 Serial-subinterface uplink third standard**: (1) G
  cap 2000000; (2) H floor 500; (3) E multiple of 10; (4) F
  exactly 50.

Holdout profiles (4 rules × 15 = 60 each, 120 total; generated
FIRST; every rule uses the one predicate its leaf does not
carry in any train profile):

- **P1013 Serial-subinterface holdout standard**: (1) A
  multiple of 5; (2) B exactly 2000; (3) C cap 500000; (4) D
  floor 100.
- **P1014 Serial-subinterface holdout second standard**: (1) E
  exactly 100000; (2) F cap 200; (3) G floor 100; (4) H
  multiple of 10.

Leaf accounting: train rules touch 24 leaf-slots over the 8
distinct range leaves (each leaf exactly 3 slots, three distinct
predicates per leaf, 4 distinct leaves within every profile).
Holdout rules touch 8 further leaf-slots over the same 8
leaves, each with the leaf's one unused predicate. No range
leaf is left without RS depth in this tranche; the enumeration
class is disclosed above as not an RS target.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v275** — RS from P1013/P1014 only, split
   `held_out_v275`, zero prompt overlap against every v1–v274
   file, gated in-generator.
2. **RS Serial-subinterface** — profiles P1007–P1012 (part
   `rs_serialsub`).
3. **Finalize** — additions assembly, manifest_v275_addendum
   with strict coverage before/after, BUILD_V275_LOG
   completion, git freeze check on v1–v274 files.

Split quota: RS tranches v23–v273 used quota 24 for the
360-record RS part (realized train 335 / dev 25); carried
unchanged.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V275_LOG.md entry → commit,
direct to main. No "Co-Authored-By: Muse" trailer. Publishing:
push to origin + coverage Pages refresh is authorized (Avinash,
2026-12-02); the slm.aag1091.com public-log clone is NOT touched
in this tranche. Hugging Face publishing still waits.

Generator: `gen_corpus_v275.py` (adapted from
gen_corpus_v273.py; disclosed adaptations: scope
ATM-subinterface ATM → Serial-subinterface Serial throughout,
version v273 → v275 throughout, supply v272 → v274, profile ids
P999–P1004/P1005/P1006 → P1007–P1012 train / P1013/P1014
holdout, part name rs_atmsub → rs_serialsub, profile functions
_rs_profiles273/_rs_profiles_holdout273 → _rs_profiles275/
_rs_profiles_holdout275, the 24 ATM-subinterface source paths
replaced with the 8 Serial-subinterface range-class paths of
§1 and all profile rules/question values authored fresh for the
Serial-subinterface ranges and the §2 reuse design, finalize
base-file set extended through v274, coverage dir v273cov →
v275cov, tranche 270 → 272, RS precedent lists extended through
v273, and the finalize blocker text updated for the
Serial-subinterface slice (9 GO classes built for IV/SR/TE in
v274, all 8 range classes RS-targeted here, the 1 enumeration
class not an RS target; the remaining v272-round subinterface
types LISP-subinterface 9 GO and ATM-ACRsubinterface 24 GO
deferred to their own tranches)). The adapted generator is
diffed against gen_corpus_v273.py (normalizing the renamed
tokens) before any generation; the only differences are the
intended version/scope/profile changes above.
Verifiers: `verify_v275_common.py`, `verify_v275_holdout.py`,
`verify_v275_rs.py` (adapted from the v273 verifiers, same token
changes; part name updated).

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson
  library → PM-only. The same absence holds for the
  modules/classes documented in v61/v65/v72/v76/v78/v80/v84/
  v86/v88/v90/v92/v93, the 21 NO-GO classes of the v270 probe,
  and the 34 NO-GO classes of the v272 probe. Library
  unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **PCS_PARENT_MUST** (v235): Port-channel-subinterface ground
  stays blocked under the chain-only method; the v272 round
  verified the same key-must mechanism on L2LISP-subinterface
  and MFR-subinterface, which join it pending the
  companion-state methodology extension, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v275

With v275 the Serial-subinterface tree has full IV/SR/TE/RS
depth on the v272 probe map (9 GO classes; RS over all 8 range
classes, the 1 enumeration class keeping its v274 IV/SR/TE
depth) — the twenty-sixth interface type completed and the
second nested two-level subinterface type completed. What
remains: the other newly arbitrable subinterface types on the
v272 probe map (LISP-subinterface 9 GO, ATM-ACRsubinterface
24 GO), then cross-family compositions, or a planned
companion-state methodology extension for the
Port-channel-subinterface / L2LISP-subinterface /
MFR-subinterface ground. This tranche launches NO training;
v275 records land in later snapshots.
