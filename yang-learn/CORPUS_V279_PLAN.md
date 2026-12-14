# Corpus v279 plan — DEPTH tranche 276 (RS, ATM-ACRsubinterface profiles)

Status: written 2026-12-14 BEFORE any v279 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v278 supplied IV/SR/TE depth
over the 24 GO classes of the ATM-ACRsubinterface tree and explicitly
deferred RS to this tranche (the v276→v277 pattern). This tranche
supplies that RS: hand-authored deployment profiles embedded in
the prompt, each rule a simple declarative predicate over one
v278-ground range leaf, 15 questions per rule, verdicts computed
by the predicate in the generator and re-evaluated independently
by fresh checker code that parses the rule text and the tested
value back out of the prompt. RS records carry
`validation: {tool: none}` — no yangson arbitration applies to
profile rules (v23–v277 RS precedent); the base schema facts
(ranges) come from pyang only, via `gen_corpus_v4.wide_facts` /
the v278 generator's `classes()` table, and every rule's source
path is a real constrained fact in that supply (re-verified
2026-12-14, §1 — the v278 derivation re-run this run in the RS
form: exactly 24 classes, 21 range / 3 enumeration, 12 SR/TE-eligible,
0 PRE_EXCLUDED; all 21 range paths present in the wide facts with
types identical to the §1 values, must/when-free on every leaf,
AND present in the v278 train/dev/holdout records;
derive_v279.py + derive_out in hidden_files/v279probe/,
ALL_CLASSES_OK True).
COUNT CORRECTION (disclosed): the v278 plan/build-log text's
"22 range / 2 enumeration" split was a miscount — the v278
`classes()` derivation itself gives 21 range / 3 enumeration
(the three enumerations are atm/bandwidth {dynamic},
atm/route-bridged {ip, ipv6} and pvc/xconnect/encapsulation
{mpls, l2tpv3}). The class set is unchanged; this tranche uses
the correct 21/3 split throughout.
Supply note: the v278 GO set carries **21 range classes** (plus
3 enumeration classes, which are NOT RS targets in this
tranche — numeric predicates only, the v271 convention; the
enumeration classes keep their v278 IV/SR/TE depth). The standard
6-profile × 4-rule train shape (24 rule slots) therefore runs
over the 21 distinct range leaves with three leaves
(bridge-dot1q encap, dialer pool-member, encapsulation-pvc
aal5autoppp Virtual-Template) used in exactly 2 train profiles
each (the v201/v205/v277 reuse precedent: 24 slots over fewer
leaves), under two guards held in full: no profile reuses
the same leaf in two of its rules (the v23 guard — every profile
targets 4 DISTINCT leaves), and the two rules predicated on any
reused leaf use two DIFFERENT predicates (cap/floor/multiple/
exactly all distinct per leaf across its train profiles). No
pair rules are authored in this tranche: all rules are standalone
cap/floor/multiple/exactly predicates (the v271 precedent).
Holdout profiles re-predicate single-use train leaves with
different predicates, thresholds and question values (the v23
precedent), so holdout prompts are disjoint from train prompts
by construction as well as by the zero-overlap gate. No Codex gate.
Corpus v1–v278 files are FROZEN. All v279 work lands as new
files: `gen_corpus_v279.py`, `corpus/parts_v279/`,
`corpus/train_v279_additions.jsonl`,
`corpus/dev_v279_additions.jsonl`, `corpus/holdout_v279.jsonl`,
`corpus/BUILD_V279_LOG.md`, `corpus/manifest_v279_addendum.json`,
`verify_v279_rs.py`, `verify_v279_holdout.py`,
`verify_v279_common.py`. This tranche launches NO training,
spends $0, and publishes nothing to Hugging Face — its records
land in later snapshots.

Baseline (verified 2026-12-14 by line count / manifest
accounting): corpus total **197,660 train**, dev 12,693,
holdouts total 38,947. Coverage after v278 (strict,
v3_coverage.py): **75,189 raw / 39,775 normalized** of
154,052 / 68,250 eligible (goal 77,026 raw = 50%; 75,189 =
97.6% of the goal).
This is a DEPTH tranche over leaves already evidenced in v278,
so coverage is expected to stay flat — the gain is RS depth,
reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-14)

All 21 range classes of the v278 `classes()` table (the v278
derivation re-run 2026-12-14: exactly 24 classes, 21 range /
3 enumeration, 12 SR/TE-eligible, 0 PRE_EXCLUDED; every path
present in transparent form, type/range identical to the values
below, `must=[]` / `when=[]` on every leaf by the v278 class
filter, all 21 present in the v278 records). Prompt nouns are
digit-free shorthands (the v271 lesson): the aal5 leaves are
spelled "aal-five" and the bridge-dot1q leaf "bridge dot-one-q"
in nouns and rule texts, never with a digit. All paths
are under the nested list prefix
`/native/interface/ATM-ACRsubinterface/ATM-ACR`.

- `pvc/bridge-dot1q/encap` — uint32 1..4094
- `pvc/dialer/pool-member` — uint16 1..255
- `pvc/encapsulation-pvc/aal5autoppp/Virtual-Template` — uint32 0..4095
- `pvc/encapsulation-pvc/aal5ciscoppp/Virtual-Template` — uint32 0..4095
- `pvc/encapsulation-pvc/aal5mux/ppp/Virtual-Template` — uint32 0..4095
- `pvc/oam-pvc/loopback-frequency` — uint32 0..600
- `pvc/oam-pvc/manage/loopback-freq` — uint32 0..600
- `pvc/oam/retry/retry-count-DOWN` — uint32 1..600
- `pvc/oam/retry/retry-count-UP` — uint32 1..600
- `pvc/oam/retry/retry-poll-freq` — uint32 1..1000
- `pvc/pvc-encapsulation/aal5autoppp/Virtual-Template` — uint32 0..4095
- `pvc/pvc-encapsulation/aal5ciscoppp/Virtual-Template` — uint32 0..4095
- `pvc/pvc-encapsulation/aal5mux/ppp/Virtual-Template` — uint32 0..4095
- `pvc/vbr-nrt/MCR` — uint32 1..65535
- `pvc/vbr-nrt/PCR` — uint32 48..25000
- `pvc/vbr-rt/Burst-cell-size` — uint32 1..65535
- `pvc/vbr-rt/PCR` — uint32 48..25000
- `pvc/xconnect-pw-class/xconnect/vcid` — uint32 1..4294967295
- `pvc/xconnect/backup/peer/priority` — uint8 1..10
- `pvc/xconnect/backup/peer/vcid` — uint32 1..4294967295
- `pvc/xconnect/vcid` — uint32 1..4294967295

NOT RS targets in this tranche: the 3 enumeration classes
(`atm/bandwidth` {dynamic}, `atm/route-bridged` {ip, ipv6},
`pvc/xconnect/encapsulation` {mpls, l2tpv3}) — they keep their
v278 IV/SR/TE depth. The 21 NO-GO classes of the v272 probe
round's ATM-ACRsubinterface slice stay excluded at plan time.

Predicate vocabulary (v271 style): cap, floor, multiple,
exactly. Every tested value lies inside the leaf's base schema
range — the profile is always the stricter constraint.

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (…P1021/P1022 v277
holdout; v278 authored no RS profiles — verified by a
corpus-wide profile-id scan this run, highest in use = P1022).
v279 train = **P1023–P1028**; v279 holdout = **P1029/P1030**
(reserved — never in any train/dev record; the generator
asserts this).
Train profiles (4 rules × 15 = 60 each, 360 total). Leaf
letters: A = bridge encap, B = dialer pool-member, C = encap
aal-five autoppp Virtual-Template, D = encap aal-five ciscoppp
Virtual-Template, E = encap aal-five mux Virtual-Template,
F = oam-pvc loopback-frequency, G = oam-pvc manage
loopback-freq, H = oam retry-count-DOWN, I = oam
retry-count-UP, J = oam retry-poll-freq, K = pvc-encap
aal-five autoppp Virtual-Template, L = pvc-encap aal-five
ciscoppp Virtual-Template, M = pvc-encap aal-five mux
Virtual-Template, N = vbr-nrt MCR, O = vbr-nrt PCR,
P = vbr-rt Burst-cell-size, Q = vbr-rt PCR, R = xconnect-pw-class
vcid, S = xconnect backup peer priority, T = xconnect backup
peer vcid, U = xconnect vcid.

- **P1023 ATM-ACRsubinterface pvc standard**: (1) A cap 2000;
  (2) B floor 10; (3) C multiple of 5; (4) D exactly 100.
- **P1024 ATM-ACRsubinterface template standard**: (1) E cap
  2000; (2) F floor 100; (3) G multiple of 5; (4) H exactly 100.
- **P1025 ATM-ACRsubinterface oam standard**: (1) I cap 300;
  (2) J floor 100; (3) K multiple of 10; (4) L exactly 100.
- **P1026 ATM-ACRsubinterface rate standard**: (1) M cap 2000;
  (2) N floor 1000; (3) O multiple of 10; (4) P exactly 5000.
- **P1027 ATM-ACRsubinterface xconnect standard**: (1) Q cap
  10000; (2) R floor 1000; (3) S multiple of 5; (4) T exactly
  100000.
- **P1028 ATM-ACRsubinterface reuse standard**: (1) U cap
  1000000; (2) A floor 100; (3) B multiple of 5; (4) C exactly
  500.

Holdout profiles (4 rules × 15 = 60 each, 120 total; generated
FIRST; every rule re-predicates a single-use train leaf with a
different predicate/threshold from its train rule — the v23
precedent):

- **P1029 ATM-ACRsubinterface holdout standard**: (1) D cap
  2000; (2) F cap 300; (3) H cap 300; (4) S cap 8.
- **P1030 ATM-ACRsubinterface holdout second standard**: (1) J
  cap 500; (2) O exactly 5000; (3) Q floor 1000; (4) L cap 2000.

Leaf accounting: train rules touch 24 leaf-slots over the 21
distinct range leaves (leaves A/B/C exactly 2 slots each with
two distinct predicates per leaf; the other 18 leaves exactly
1 slot each). Holdout rules touch 8 further leaf-slots over 8
distinct single-use train leaves, each with a different
predicate and threshold from its train rule. No range
leaf is left without RS depth in this tranche; the enumeration
classes are disclosed above as not RS targets.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v279** — RS from P1029/P1030 only, split
   `held_out_v279`, zero prompt overlap against every v1–v278
   file, gated in-generator.
2. **RS ATM-ACRsubinterface** — profiles P1023–P1028 (part
   `rs_atmacrsub`).
3. **Finalize** — additions assembly, manifest_v279_addendum
   with strict coverage before/after, BUILD_V279_LOG
   completion, git freeze check on v1–v278 files.

Split quota: RS tranches v23–v277 used quota 24 for the
360-record RS part (realized train 335 / dev 25); carried
unchanged.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V279_LOG.md entry → commit,
direct to main. No "Co-Authored-By: Muse" trailer. Publishing:
push to origin + coverage Pages refresh is authorized (Avinash,
2026-12-02); the slm.aag1091.com public-log clone is NOT touched
in this tranche. Hugging Face publishing still waits.

Generator: `gen_corpus_v279.py` (adapted from
gen_corpus_v277.py; disclosed adaptations: scope
LISP-subinterface LISP → ATM-ACRsubinterface ATM-ACR throughout,
version v277 → v279 throughout, supply v276 → v278, profile ids
P1015–P1020/P1021/P1022 → P1023–P1028 train / P1029/P1030
holdout, part name rs_lispsub → rs_atmacrsub, profile functions
_rs_profiles277/_rs_profiles_holdout277 → _rs_profiles279/
_rs_profiles_holdout279, the 8 LISP-subinterface source paths
replaced with the 21 ATM-ACRsubinterface range-class paths of
§1 and the §2 profile design (predicates, thresholds and
question values) authored for the ATM-ACRsubinterface ranges,
finalize base-file set extended through v278, coverage dir
v277cov → v279cov, tranche 274 → 276, RS precedent lists
extended through v277, and the finalize blocker text updated
for the ATM-ACRsubinterface slice (24 GO classes built for
IV/SR/TE in v278, all 21 range classes RS-targeted here, the
3 enumeration classes not RS targets; the v278 text's 22/2
range/enumeration split corrected to 21/3)). The adapted
generator is diffed against gen_corpus_v277.py (normalizing the
renamed tokens) before any generation; the only differences are
the intended version/scope/profile changes above.
Verifiers: `verify_v279_common.py`, `verify_v279_holdout.py`,
`verify_v279_rs.py` (adapted from the v277 verifiers, same token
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

## 5. After v279

With v279 the ATM-ACRsubinterface tree has full IV/SR/TE/RS
depth on the v272 probe map (24 GO classes; RS over all 21 range
classes, the 3 enumeration classes keeping their v278 IV/SR/TE
depth) — the twenty-eighth interface type completed and the
fourth nested two-level subinterface type completed. What
remains: cross-family compositions, or a planned
companion-state methodology extension for the
Port-channel-subinterface / L2LISP-subinterface /
MFR-subinterface ground. This tranche launches NO training;
v279 records land in later snapshots.
