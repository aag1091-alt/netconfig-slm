# Corpus v273 plan — DEPTH tranche 270 (RS, ATM-subinterface profiles)

Status: written 2026-12-13 BEFORE any v273 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v272 supplied IV/SR/TE depth
over the 33 GO classes of the ATM-subinterface tree (the first
nested two-level subinterface type) and explicitly deferred RS to
this tranche (the v272 plan §5 / build log pattern). This tranche
supplies that RS: hand-authored deployment profiles embedded in
the prompt, each rule a simple declarative predicate over one
v272-ground range leaf, 15 questions per rule, verdicts computed
by the predicate in the generator and re-evaluated independently
by fresh checker code that parses the rule text and the tested
value back out of the prompt. RS records carry
`validation: {tool: none}` — no yangson arbitration applies to
profile rules (v23–v271 RS precedent); the base schema facts
(ranges) come from pyang only, via `gen_corpus_v4.wide_facts` /
the v272 generator's `classes()` table, and every rule's source
path is a real constrained fact in that supply (re-verified
2026-12-13, §1 — the v272 derivation re-run this run: exactly
33 classes, 29 range / 4 enumeration, 15 SR/TE-eligible,
0 PRE_EXCLUDED; all 33 paths present in the wide facts with
types identical to the §1 values, must/when-free on every leaf,
AND present in the v272 train/dev/holdout records;
derive_v273.py + derive_out in hidden_files/v273probe/,
ALL_CLASSES_OK True).
Supply note: the v272 GO set carries **29 range classes** (plus
4 enumeration classes, which are NOT RS targets in this tranche —
numeric predicates only, the v271 convention; the enumeration
classes keep their v272 IV/SR/TE depth). The standard 6-profile ×
4-rule train shape (24 rule slots) therefore runs over 24 of the
29 distinct range leaves (§2); the remaining 5 range leaves
(pvc xconnect backup peer vcid, pvc xconnect vcid, and the 3
uplink-extension interface leaves) keep their v272 IV/SR/TE
depth and stay available to a later RS tranche (the v40
precedent: 34 of 40 headroom range leaves RS-covered, the rest
disclosed). No profile reuses the same leaf in two of its rules
(the v23 guard, held in full); no pair rules are authored in
this tranche: all rules are standalone cap/floor/multiple/
exactly predicates (the v271 precedent). Holdout profiles
re-predicate train leaves with different predicates, thresholds
and question values (the v23 precedent), so holdout prompts are
disjoint from train prompts by construction as well as by the
zero-overlap gate. No Codex gate.
Corpus v1–v272 files are FROZEN. All v273 work lands as new
files: `gen_corpus_v273.py`, `corpus/parts_v273/`,
`corpus/train_v273_additions.jsonl`,
`corpus/dev_v273_additions.jsonl`, `corpus/holdout_v273.jsonl`,
`corpus/BUILD_V273_LOG.md`, `corpus/manifest_v273_addendum.json`,
`verify_v273_rs.py`, `verify_v273_holdout.py`,
`verify_v273_common.py`. This tranche launches NO training,
spends $0, and publishes nothing to Hugging Face — its records
land in later snapshots.

Baseline (verified 2026-12-13 by line count / manifest
accounting): corpus total **196,319 train**, dev 12,458,
holdouts total 38,467. Coverage after v272 (strict,
v3_coverage.py): **75,189 raw / 39,775 normalized** of
154,052 / 68,250 eligible (goal 77,026 raw = 50%; 75,189 =
97.6% of the goal).
This is a DEPTH tranche over leaves already evidenced in v272,
so coverage is expected to stay flat — the gain is RS depth,
reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-13)

All 24 RS-targeted range classes of the v272 `classes()` table
(the v272 derivation re-run 2026-12-13: exactly 33 classes,
29 range / 4 enumeration, 15 SR/TE-eligible, 0 PRE_EXCLUDED;
every path present in transparent form, type/range identical
to the values below, `must=[]` / `when=[]` on every leaf by the
v272 class filter, all 24 present in the v272 records).
Prompt nouns are digit-free shorthands (the v271 lesson): the
ipv6 leaf is spelled "ipv-six", the aal5 leaves "aal-five" and
the bridge-dot1q leaf "bridge dot-one-q" in nouns and rule
texts, never with a digit. All paths are under the nested list
prefix `/native/interface/ATM-subinterface/ATM`.

- `backup/interface/CEM-ACR` — uint8 0..255
- `backup/interface/Loopback` — uint32 0..2147483647
- `backup/interface/MFR` — uint32 0..2147483647
- `ipv6/nd/ra/interval/interval_sec` — uint16 4..65535
- `ipv6/nd/ra/specific-route/lifetime` — uint32 0..4294967295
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

NOT RS targets in this tranche: the other 5 range classes of
the v272 supply (`pvc/xconnect/backup/peer/vcid`,
`pvc/xconnect/vcid`, `uplink-extension/interface/CEM-ACR`,
`uplink-extension/interface/Loopback`,
`uplink-extension/interface/MFR`) and the 4 enumeration classes
(`atm/bandwidth` {dynamic}, `atm/route-bridged` {ip, ipv6},
`ipv6/nd/ra/specific-route/preference` {High, Medium, Low},
`pvc/xconnect/encapsulation` {mpls, l2tpv3}) — they keep their
v272 IV/SR/TE depth. The 34 NO-GO classes of the v272 probe
stay excluded at plan time.

Predicate vocabulary (v271 style): cap, floor, multiple,
exactly. Every tested value lies inside the leaf's base schema
range — the profile is always the stricter constraint.

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (…P997/P998 v271
holdout; v272 authored no RS profiles — verified by a
corpus-wide profile-id scan this run, highest in use = P998).
v273 train = **P999–P1004**; v273 holdout = **P1005/P1006**
(reserved — never in any train/dev record; the generator
asserts this).
Train profiles (4 rules × 15 = 60 each, 360 total):

- **P999 ATM-subinterface backup standard**: (1) backup
  interface CEM-ACR cap 200; (2) backup interface Loopback
  floor 1000; (3) backup interface MFR multiple of 5; (4)
  ipv-six nd ra interval interval-sec exactly 3600.
- **P1000 ATM-subinterface route standard**: (1) ipv-six nd ra
  specific-route lifetime cap 1000000; (2) pvc bridge
  dot-one-q encap floor 100; (3) pvc dialer pool-member
  multiple of 5; (4) pvc encapsulation aal-five autoppp
  Virtual-Template exactly 100.
- **P1001 ATM-subinterface template standard**: (1) pvc
  encapsulation aal-five ciscoppp Virtual-Template cap 2000;
  (2) pvc encapsulation aal-five mux ppp Virtual-Template
  floor 10; (3) pvc oam-pvc loopback-frequency multiple of 5;
  (4) pvc oam-pvc manage loopback-freq exactly 100.
- **P1002 ATM-subinterface oam standard**: (1) pvc oam
  retry-count-DOWN cap 300; (2) pvc oam retry-count-UP floor
  100; (3) pvc oam retry-poll-freq multiple of 5; (4) pvc
  pvc-encapsulation aal-five autoppp Virtual-Template exactly
  100.
- **P1003 ATM-subinterface encap standard**: (1) pvc
  pvc-encapsulation aal-five ciscoppp Virtual-Template cap
  2000; (2) pvc pvc-encapsulation aal-five mux ppp
  Virtual-Template floor 100; (3) pvc vbr-nrt MCR multiple of
  10; (4) pvc vbr-nrt PCR exactly 5000.
- **P1004 ATM-subinterface rate standard**: (1) pvc vbr-rt
  Burst-cell-size cap 10000; (2) pvc vbr-rt PCR floor 1000;
  (3) pvc xconnect-pw-class vcid multiple of 1000; (4) pvc
  xconnect backup peer priority exactly 5.

Holdout profiles (4 rules × 15 = 60 each, 120 total; generated
FIRST; every rule re-predicates a train leaf with a different
predicate/threshold from every train rule — the v23
precedent):

- **P1005 ATM-subinterface holdout standard**: (1) pvc dialer
  pool-member cap 200; (2) pvc oam retry-count-DOWN floor 50;
  (3) pvc vbr-nrt PCR cap 10000; (4) pvc xconnect backup peer
  priority cap 8.
- **P1006 ATM-subinterface holdout second standard**: (1) pvc
  oam retry-poll-freq cap 500; (2) pvc vbr-rt PCR exactly
  5000; (3) pvc xconnect-pw-class vcid floor 1000; (4) pvc
  oam-pvc manage loopback-freq cap 300.

Leaf accounting: train rules touch 24 leaf-slots over 24
distinct range leaves (no reuse needed — 24 slots, 24 chosen
leaves); the 5 unchosen range leaves are disclosed above.
Holdout rules touch 8 further leaf-slots over 8 distinct
train leaves, each with a different predicate and threshold
from its train rules. Within-profile leaf-disjointness holds
for all eight profiles (4 distinct leaves each; no pair rules
in this tranche).

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v273** — RS from P1005/P1006 only, split
   `held_out_v273`, zero prompt overlap against every v1–v272
   file, gated in-generator.
2. **RS ATM-subinterface** — profiles P999–P1004 (part
   `rs_atmsub`).
3. **Finalize** — additions assembly, manifest_v273_addendum
   with strict coverage before/after, BUILD_V273_LOG
   completion, git freeze check on v1–v272 files.

Split quota: RS tranches v23–v271 used quota 24 for the
360-record RS part (realized train 335 / dev 25); carried
unchanged.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V273_LOG.md entry → commit,
direct to main. No "Co-Authored-By: Muse" trailer. Publishing:
push to origin + coverage Pages refresh is authorized (Avinash,
2026-12-02); the slm.aag1091.com public-log clone is NOT touched
in this tranche. Hugging Face publishing still waits.

Generator: `gen_corpus_v273.py` (adapted from
gen_corpus_v271.py; disclosed adaptations: scope CEM-ACR pvc →
ATM-subinterface ATM throughout, version v271 → v273 throughout,
supply v270 → v272, profile ids P991–P996/P997/P998 →
P999–P1004 train / P1005/P1006 holdout, part name rs_cemacr →
rs_atmsub, profile functions _rs_profiles271/
_rs_profiles_holdout271 → _rs_profiles273/
_rs_profiles_holdout273, the 21 CEM-ACR source paths replaced
with the 24 ATM-subinterface range-class paths of §1 and all
profile rules/question values authored fresh for the
ATM-subinterface ranges, finalize base-file set extended
through v272, coverage dir v271cov → v273cov, tranche
268 → 270, RS precedent lists extended through v271, and the
finalize blocker text updated for the v272 probe round
(ATM-subinterface 67 candidates, 33 GO / 34 NO-GO;
LISP-subinterface 9 GO, Serial-subinterface 9 GO,
ATM-ACRsubinterface 24 GO deferred to their own tranches;
L2LISP-subinterface / MFR-subinterface key-must blocked)).
The adapted generator is diffed against gen_corpus_v271.py
(normalizing the renamed tokens) before any generation; the
only differences are the intended version/scope/profile changes
above.
Verifiers: `verify_v273_common.py`, `verify_v273_holdout.py`,
`verify_v273_rs.py` (adapted from the v271 verifiers, same token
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

## 5. After v273

With v273 the ATM-subinterface tree has full IV/SR/TE/RS depth
on the v272 probe map (33 GO classes; RS over 24 of the 29
range classes, the remaining 5 disclosed in §1) — the
twenty-fifth interface type completed and the first nested
two-level subinterface type completed. What remains: the other
newly arbitrable subinterface types on the v272 probe map
(Serial-subinterface 9 GO, LISP-subinterface 9 GO,
ATM-ACRsubinterface 24 GO), then cross-family compositions, or
a planned companion-state methodology extension for the
Port-channel-subinterface / L2LISP-subinterface /
MFR-subinterface ground. This tranche launches NO training;
v273 records land in later snapshots.
