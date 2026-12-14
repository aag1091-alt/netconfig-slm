# Corpus v271 plan — DEPTH tranche 268 (RS, CEM-ACR profiles)

Status: written 2026-12-13 BEFORE any v271 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v270 supplied IV/SR/TE depth
over the 24 GO classes of the CEM-ACR interface subtree and
explicitly deferred RS to this tranche (the v270 plan §5 / build log
pattern). This tranche supplies that RS: hand-authored deployment
profiles embedded in the prompt, each rule a simple declarative
predicate over one v270-ground range leaf, 15 questions per rule,
verdicts computed by the predicate in the generator and re-evaluated
independently by fresh checker code that parses the rule text and
the tested value back out of the prompt. RS records carry
`validation: {tool: none}` — no yangson arbitration applies to
profile rules (v23–v269 RS precedent); the base schema facts
(ranges) come from pyang only, via `gen_corpus_v4.wide_facts` / the
v270 generator's `classes()` table, and every rule's source path is
a real constrained fact in that supply (re-verified 2026-12-13, §1 —
the v270 derivation re-run this run: exactly 24 classes, 21 range /
3 enumeration, 12 SR/TE-eligible, 0 PRE_EXCLUDED; all 24 paths
present in the wide facts with types identical to the §1 values,
must/when-free on every leaf, AND present in the v270
train/dev/holdout records; derive_v271.py + derive_out in
hidden_files/v271probe/, ALL_CLASSES_OK True).
Supply note: the v270 GO set carries **21 range classes** (plus 3
enumeration classes, which are NOT RS targets in this tranche —
the tasking for v271 scopes RS to the range classes; the
single-member enumeration atm/bandwidth could not carry a
meaningful one-of predicate in any case). The standard 6-profile ×
4-rule train shape (24 rule slots) therefore runs over the 21
distinct range leaves: the first five profiles are leaf-disjoint
(20 leaves), the sixth covers the last new leaf plus 3 reuses —
every reuse is across profiles with a DIFFERENT predicate
(different predicate kind, or the same kind at a different
threshold), and no profile reuses the same leaf in two of its rules
(the v23 guard, held in full). No pair rules are authored in this
tranche: all rules are standalone cap/floor/multiple/exactly
predicates (the v267/v261/v255 precedent). Holdout profiles
re-predicate train leaves with different predicates, thresholds
and question values (the v23 precedent), so holdout prompts are
disjoint from train prompts by construction as well as by the
zero-overlap gate. No Codex gate.
DISCLOSED CORRECTION: the v270 plan §1 scope line and the v270
build log describe the GO set as "19 range / 5 enumeration"; the
v270 derivation itself (derive_out.txt, re-run this run) shows
21 range / 3 enumeration — the §1 path list in the v270 plan is
itself 21 range + 3 enumeration. The derivation is authoritative;
this plan uses 21 range classes. No v270 file is modified.
Corpus v1–v270 files are FROZEN. All v271 work lands as new
files: `gen_corpus_v271.py`, `corpus/parts_v271/`,
`corpus/train_v271_additions.jsonl`,
`corpus/dev_v271_additions.jsonl`, `corpus/holdout_v271.jsonl`,
`corpus/BUILD_V271_LOG.md`, `corpus/manifest_v271_addendum.json`,
`verify_v271_rs.py`, `verify_v271_holdout.py`,
`verify_v271_common.py`. This tranche launches NO training,
spends $0, and publishes nothing to Hugging Face — its records
land in later snapshots.

Baseline (verified 2026-12-13 by line count / manifest
accounting): corpus total **195,642 train**, dev 12,380,
holdouts total 38,251. Coverage after v270 (strict,
v3_coverage.py): **75,189 raw / 39,775 normalized** of
154,052 / 68,250 eligible (goal 77,026 raw = 50%; 75,189 =
97.6% of the goal).
This is a DEPTH tranche over leaves already evidenced in v270,
so coverage is expected to stay flat — the gain is RS depth,
reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-13)

All 21 RS-targeted range classes of the v270 `classes()` table
(the v270 derivation re-run 2026-12-13: exactly 24 classes,
21 range / 3 enumeration, 12 SR/TE-eligible, 0 PRE_EXCLUDED;
every path present in transparent form, type/range identical to
the values below, `must=[]` / `when=[]` on every leaf by the
v270 class filter, all 21 present in the v270 records).
Prompt nouns are digit-free shorthands (the v267 lesson): the
bridge-dot1q leaf is spelled "bridge dot-one-q" and the aal5
leaves "aal-five" in nouns and rule texts, never with a digit.

- `/native/interface/CEM-ACR/pvc/bridge-dot1q/encap` — uint32 1..4094
- `/native/interface/CEM-ACR/pvc/dialer/pool-member` — uint16 1..255
- `/native/interface/CEM-ACR/pvc/encapsulation-pvc/aal5autoppp/Virtual-Template` — uint32 0..4095
- `/native/interface/CEM-ACR/pvc/encapsulation-pvc/aal5ciscoppp/Virtual-Template` — uint32 0..4095
- `/native/interface/CEM-ACR/pvc/encapsulation-pvc/aal5mux/ppp/Virtual-Template` — uint32 0..4095
- `/native/interface/CEM-ACR/pvc/oam-pvc/loopback-frequency` — uint32 0..600
- `/native/interface/CEM-ACR/pvc/oam-pvc/manage/loopback-freq` — uint32 0..600
- `/native/interface/CEM-ACR/pvc/oam/retry/retry-count-DOWN` — uint32 1..600
- `/native/interface/CEM-ACR/pvc/oam/retry/retry-count-UP` — uint32 1..600
- `/native/interface/CEM-ACR/pvc/oam/retry/retry-poll-freq` — uint32 1..1000
- `/native/interface/CEM-ACR/pvc/pvc-encapsulation/aal5autoppp/Virtual-Template` — uint32 0..4095
- `/native/interface/CEM-ACR/pvc/pvc-encapsulation/aal5ciscoppp/Virtual-Template` — uint32 0..4095
- `/native/interface/CEM-ACR/pvc/pvc-encapsulation/aal5mux/ppp/Virtual-Template` — uint32 0..4095
- `/native/interface/CEM-ACR/pvc/vbr-nrt/MCR` — uint32 1..65535
- `/native/interface/CEM-ACR/pvc/vbr-nrt/PCR` — uint32 48..25000
- `/native/interface/CEM-ACR/pvc/vbr-rt/Burst-cell-size` — uint32 1..65535
- `/native/interface/CEM-ACR/pvc/vbr-rt/PCR` — uint32 48..25000
- `/native/interface/CEM-ACR/pvc/xconnect-pw-class/xconnect/vcid` — uint32 1..4294967295
- `/native/interface/CEM-ACR/pvc/xconnect/backup/peer/priority` — uint8 1..10
- `/native/interface/CEM-ACR/pvc/xconnect/backup/peer/vcid` — uint32 1..4294967295
- `/native/interface/CEM-ACR/pvc/xconnect/vcid` — uint32 1..4294967295

NOT RS targets: the 3 enumeration classes of the v270 supply
(atm/bandwidth {dynamic}, atm/route-bridged {ip, ipv6},
pvc/xconnect/encapsulation {mpls, l2tpv3}) — out of this
tranche's range-class scope per the v271 tasking; they keep
their v270 IV/SR/TE depth. The 21 NO-GO classes of the v270
probe stay excluded at plan time.

Predicate vocabulary (v267 style): cap, floor, multiple,
exactly. Every tested value lies inside the leaf's base schema
range — the profile is always the stricter constraint.

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (…P989/P990 v269
holdout; v270 authored no RS profiles — verified by a
corpus-wide profile-id scan this run, highest in use = P990).
v271 train = **P991–P996**; v271 holdout = **P997/P998**
(reserved — never in any train/dev record; the generator
asserts this).
Train profiles (4 rules × 15 = 60 each, 360 total):

- **P991 CEM-ACR pvc encap standard**: (1) bridge dot-one-q
  encap cap 2000; (2) dialer pool-member floor 10; (3)
  encapsulation aal-five autoppp Virtual-Template multiple
  of 5; (4) encapsulation aal-five ciscoppp Virtual-Template
  exactly 100.
- **P992 CEM-ACR pvc template standard**: (1) encapsulation
  aal-five mux ppp Virtual-Template cap 2000; (2) oam
  loopback-frequency floor 10; (3) oam manage loopback-freq
  multiple of 5; (4) oam retry-count-DOWN exactly 100.
- **P993 CEM-ACR pvc oam standard**: (1) oam retry-count-UP
  cap 300; (2) oam retry-poll-freq floor 100; (3)
  pvc-encapsulation aal-five autoppp Virtual-Template
  multiple of 5; (4) pvc-encapsulation aal-five ciscoppp
  Virtual-Template exactly 100.
- **P994 CEM-ACR pvc vbr standard**: (1) pvc-encapsulation
  aal-five mux ppp Virtual-Template cap 2000; (2) vbr-nrt
  MCR floor 1000; (3) vbr-nrt PCR multiple of 10; (4) vbr-rt
  Burst-cell-size exactly 1000.
- **P995 CEM-ACR pvc rate standard**: (1) vbr-rt PCR cap
  10000; (2) xconnect-pw-class vcid floor 1000; (3) xconnect
  backup peer priority multiple of 2; (4) xconnect backup
  peer vcid exactly 5000.
- **P996 CEM-ACR pvc xconnect standard**: (1) xconnect vcid
  cap 1000000; (2) bridge dot-one-q encap floor 100 (reuse
  of the P991 leaf, different predicate); (3) oam
  loopback-frequency multiple of 10 (reuse of the P992 leaf,
  different predicate); (4) vbr-nrt MCR exactly 5000 (reuse
  of the P994 leaf, different predicate).

Holdout profiles (4 rules × 15 = 60 each, 120 total; generated
FIRST; every rule re-predicates a train leaf with a different
predicate/threshold from every train rule — the v23
precedent):

- **P997 CEM-ACR pvc holdout standard**: (1) dialer
  pool-member cap 200; (2) oam retry-count-DOWN floor 50;
  (3) vbr-nrt PCR exactly 5000; (4) xconnect backup peer
  priority cap 8.
- **P998 CEM-ACR pvc holdout second standard**: (1) oam
  retry-poll-freq cap 500; (2) vbr-rt PCR floor 1000; (3)
  xconnect vcid multiple of 1000; (4) oam manage
  loopback-freq exactly 300.

Leaf accounting: train rules touch 24 leaf-slots over the 21
distinct range leaves; 18 leaves appear once, 3 leaves appear
twice (bridge dot-one-q encap, oam loopback-frequency, vbr-nrt
MCR), every time with a different predicate. Holdout rules
touch 8 further leaf-slots over 8 distinct leaves, each with a
different predicate and threshold from its train rules.
Within-profile leaf-disjointness holds for all eight profiles
(4 distinct leaves each; no pair rules in this tranche).

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v271** — RS from P997/P998 only, split
   `held_out_v271`, zero prompt overlap against every v1–v270
   file, gated in-generator.
2. **RS CEM-ACR** — profiles P991–P996 (part `rs_cemacr`).
3. **Finalize** — additions assembly, manifest_v271_addendum
   with strict coverage before/after, BUILD_V271_LOG
   completion, git freeze check on v1–v270 files.

Split quota: RS tranches v23–v269 used quota 24 for the
360-record RS part (realized train 335 / dev 25); carried
unchanged.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V271_LOG.md entry → commit,
direct to main. No "Co-Authored-By: Muse" trailer. Publishing:
push to origin + coverage Pages refresh is authorized (Avinash,
2026-12-02); the slm.aag1091.com public-log clone is NOT touched
in this tranche. Hugging Face publishing still waits.

Generator: `gen_corpus_v271.py` (adapted from
gen_corpus_v267.py; disclosed adaptations: scope Vif ip →
CEM-ACR pvc throughout, version v267 → v271 throughout, supply
v266 → v270, profile ids P975–P980/P981/P982 → P991–P996 train /
P997/P998 holdout, part name rs_vifip → rs_cemacr, profile
functions _rs_profiles267/_rs_profiles_holdout267 →
_rs_profiles271/_rs_profiles_holdout271, the 18 Vif ip source
paths replaced with the 21 CEM-ACR range-class paths of §1 and
all profile rules/question values authored fresh for the
CEM-ACR ranges, finalize base-file set extended through v270,
coverage dir v267cov → v271cov, tranche 264 → 268, RS precedent
lists extended through v269, and the finalize blocker text
updated for the v270 probe round (CEM-ACR 45 candidates,
24 GO / 21 NO-GO; overlay 0/63, pseudowire 0/1, ATM-ACR 0/45,
CEM 0/45, TwentyFiveGigabitEthernet 0 candidates)).
The adapted generator is diffed against gen_corpus_v267.py
(normalizing the renamed tokens) before any generation; the
only differences are the intended version/scope/profile changes
above.
Verifiers: `verify_v271_common.py`, `verify_v271_holdout.py`,
`verify_v271_rs.py` (adapted from the v267 verifiers, same token
changes; part name updated).

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson
  library → PM-only. The same absence holds for the
  modules/classes documented in v61/v65/v72/v76/v78/v80/v84/
  v86/v88/v90/v92/v93, the 5 NO-GO classes of the v264 probe,
  the whole overlay slice (63/63 NO-GO), the pseudowire slice
  (1/1), ATM-ACR (45/45) and CEM (45/45) of the v270 probe
  round, and the 21 NO-GO CEM-ACR classes. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **PCS_PARENT_MUST** (v235): Port-channel-subinterface ground
  stays blocked under the chain-only method, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v271

With v271 the CEM-ACR tree has full IV/SR/TE/RS depth on the
v270 probe map (24 GO classes; RS over the 21 range classes) —
the twenty-fourth interface type completed, and the LAST
single-level interface list type with arbitrable ground on the
current probe map. What remains: cross-family compositions, or
a planned companion-state methodology extension for the
Port-channel-subinterface ground. This tranche launches NO
training; v271 records land in later snapshots.
