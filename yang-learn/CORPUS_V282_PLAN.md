# Corpus v282 plan — DEPTH tranche 279 (RS, Port-channel-subinterface profiles)

Status: written 2026-12-14 BEFORE any v282 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v280 supplied IV/SR/TE depth
over the 285 GO classes of the Port-channel-subinterface tree
under the companion-state extension, and v281 supplied RS over
the first 24 selected range classes of that supply. This
tranche is the SECOND RS pass: RS over the next 24 distinct
range classes of the same v280 supply (disjoint from v281's 24
by construction — the §1 selection excludes every v281 leaf),
following the same established RS method: hand-authored deployment profiles embedded in the prompt,
each rule a simple declarative predicate over one v280-ground
range leaf, 15 questions per rule, verdicts computed by the
predicate in the generator and re-evaluated independently by
fresh checker code that parses the rule text and the tested
value back out of the prompt. RS records carry
`validation: {tool: none}` — no yangson arbitration applies to
profile rules (v23–v279 RS precedent); the base schema facts
(ranges) come from pyang only, via `gen_corpus_v4.wide_facts` /
the v280 generator's `classes()` table, and every rule's source
path is a real constrained fact in that supply (re-verified
2026-12-14, §1 — the v280 derivation re-run this run in the RS
form: exactly 285 classes, 238 range / 47 enumeration, 187
SR/TE-eligible, 0 PRE_EXCLUDED; all 24 selected range paths
present in the wide facts with types identical to the §1
values, must/when-free on every leaf, AND present in the v280
train/dev/holdout records; derive_v282.py + derive_out in
hidden_files/v282probe/, ALL_CLASSES_OK True).
Supply note: the v280 GO set carries **238 range classes**
(plus 47 enumeration classes, which are NOT RS targets in this
tranche — numeric predicates only, the v271 convention; the
enumeration classes keep their v280 IV/SR/TE depth). The
standard 6-profile × 4-rule train shape (24 rule slots)
therefore runs over 24 distinct range leaves selected in §1;
the remaining 190 range leaves (214 not RS-targeted in v281,
minus this tranche's 24) keep their v280 IV/SR/TE depth
and are NOT RS targets in this tranche (the v91/v96 precedent:
24 slots over a larger supply, remainder disclosed, not
padded). Every profile targets 4 DISTINCT leaves (the v23
guard). No pair rules are authored in this tranche: all rules
are standalone cap/floor/multiple/exactly predicates (the v271
precedent). Holdout profiles re-predicate single-use train
leaves with different predicates, thresholds and question
values (the v23 precedent), so holdout prompts are disjoint
from train prompts by construction as well as by the
zero-overlap gate. No Codex gate.
Corpus v1–v281 files are FROZEN. All v282 work lands as new
files: `gen_corpus_v282.py`, `corpus/parts_v282/`,
`corpus/train_v282_additions.jsonl`,
`corpus/dev_v282_additions.jsonl`, `corpus/holdout_v282.jsonl`,
`corpus/BUILD_V282_LOG.md`, `corpus/manifest_v282_addendum.json`,
`verify_v282_rs.py`, `verify_v282_holdout.py`,
`verify_v282_common.py`. This tranche launches NO training,
spends $0, and publishes nothing to Hugging Face — its records
land in later snapshots.

Baseline (verified 2026-12-14 by line count / manifest
accounting): corpus total **202,104 train**, dev 12,795,
holdouts total 40,127. Coverage after v281 (strict,
v3_coverage.py): **75,194 raw / 39,780 normalized** of
154,052 / 68,250 eligible (goal 77,026 raw = 50%; 75,194 =
97.6% of the goal).
This is a DEPTH tranche over leaves already evidenced in v280,
so coverage is expected to stay flat — the gain is RS depth,
reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-14)

24 range classes selected from the v280 `classes()` table (the
v280 derivation re-run 2026-12-14: exactly 285 classes, 238
range / 47 enumeration, 187 SR/TE-eligible, 0 PRE_EXCLUDED;
every selected path present in transparent form, type/range
identical to the values below, `must=[]` / `when=[]` on every
leaf by the v280 class filter, all 24 present in the v280
records). Prompt nouns are digit-free (the v271 lesson): no
selected noun carries a digit. All paths are under the nested
list prefix
`/native/interface/Port-channel-subinterface/Port-channel`.

- `backup/interface/Loopback` — uint32 0..2147483647
- `backup/interface/MFR` — uint32 0..2147483647
- `carrier-delay/down/seconds` — uint8 0..60
- `carrier-delay/up/msec` — uint16 0..1000
- `ip/igmp/helper-address/udl/CEM-ACR` — uint8 0..255
- `ip/igmp/helper-address/udl/Loopback` — uint32 0..2147483647
- `ip/igmp/helper-address/udl/MFR` — uint32 0..2147483647
- `ip/igmp/mroute-proxy/CEM-ACR` — uint8 0..255
- `ip/igmp/mroute-proxy/Loopback` — uint32 0..2147483647
- `ip/igmp/mroute-proxy/MFR` — uint32 0..2147483647
- `ip/igmp/tcn/query/interval` — uint16 1..255
- `ip/router-ospf/ospf/delay/normalize/interval` — uint32 1..16777215
- `ip/router-ospf/ospf/delay/normalize/offset` — uint32 0..16777215
- `ip/router-ospf/ospf/multi-area/multi-area-id-cost/cost` — uint32 1..65535
- `ip/router-ospf/ospf/multi-area/multi-area-id-delay/delay/normalize/interval` — uint32 1..16777215
- `ip/router-ospf/ospf/multi-area/multi-area-id-delay/delay/normalize/offset` — uint32 0..16777215
- `ip/router-ospf/ospf/resync-timeout` — uint32 1..65535
- `ip/router-ospf/ospf/retransmit-interval` — uint32 1..65535
- `ip/router-ospf/ospf/transmit-delay` — uint32 1..65535
- `ip/router-ospf/ospf/ttl-security/hops` — uint8 1..254
- `isis/delay/normalize/interval` — uint32 1..16777215
- `isis/delay/normalize/offset` — uint32 1..16777215
- `isis/fast-reroute/ti-lfa/protection/fast-reroute-tilfa-list/maximum-metric` — uint32 1..4294967295
- `isis/fast-reroute/ti-lfa/protection/fast-reroute-tilfa-list/ti-lfa-maximum-metric` — uint32 1..4294967295

NOT RS targets in this tranche: the other 190 range classes
and all 47 enumeration classes of the v280 GO set — they keep
their v280 IV/SR/TE depth. The 55 NO-GO classes of the v280
companion probe stay excluded at plan time.

Predicate vocabulary (v271 style): cap, floor, multiple,
exactly. Every tested value lies inside the leaf's base schema
range — the profile is always the stricter constraint.

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (…P1037/P1038 v281
holdout — verified by a corpus-wide profile-id scan this run,
highest in use = P1038).
v282 train = **P1039–P1044**; v282 holdout = **P1045/P1046**
(reserved — never in any train/dev record; the generator
asserts this).
Train profiles (4 rules × 15 = 60 each, 360 total). Leaf
letters: A = backup interface Loopback, B = backup interface
MFR, C = carrier-delay down seconds, D = carrier-delay up
msec, E = ip igmp helper-address udl CEM-ACR, F = ip igmp
helper-address udl Loopback, G = ip igmp helper-address udl
MFR, H = ip igmp mroute-proxy CEM-ACR, I = ip igmp
mroute-proxy Loopback, J = ip igmp mroute-proxy MFR, K = ip
igmp tcn query interval, L = ip router-ospf ospf delay
normalize interval, M = ip router-ospf ospf delay normalize
offset, N = ip router-ospf ospf multi-area multi-area-id-cost
cost, O = ip router-ospf ospf multi-area
multi-area-id-delay delay normalize interval, P = ip
router-ospf ospf multi-area multi-area-id-delay delay
normalize offset, Q = ip router-ospf ospf resync-timeout,
R = ip router-ospf ospf retransmit-interval, S = ip
router-ospf ospf transmit-delay, T = ip router-ospf ospf
ttl-security hops, U = isis delay normalize interval, V = isis
delay normalize offset, W = isis fast-reroute ti-lfa
protection fast-reroute-tilfa-list maximum-metric, X = isis
fast-reroute ti-lfa protection fast-reroute-tilfa-list
ti-lfa-maximum-metric.

- **P1039 Port-channel-subinterface backup standard**: (1) A cap
  1000000; (2) B floor 1000; (3) C multiple of 5; (4) D exactly 500.
- **P1040 Port-channel-subinterface igmp helper standard**: (1) E cap
  200; (2) F floor 10000; (3) H multiple of 5; (4) G exactly 1000000.
- **P1041 Port-channel-subinterface igmp ospf standard**: (1) I cap
  1000000; (2) J floor 1000; (3) K multiple of 5; (4) L exactly
  1000000.
- **P1042 Port-channel-subinterface ospf multi-area standard**: (1) M
  cap 1000000; (2) O floor 1000; (3) N multiple of 10; (4) P exactly
  500000.
- **P1043 Port-channel-subinterface ospf timers standard**: (1) Q cap
  10000; (2) R floor 100; (3) S multiple of 10; (4) T exactly 100.
- **P1044 Port-channel-subinterface isis standard**: (1) U cap
  1000000; (2) V floor 1000; (3) W multiple of 1000; (4) X exactly
  1000000.

Holdout profiles (4 rules × 15 = 60 each, 120 total; generated
FIRST; every rule re-predicates a single-use train leaf with a
different predicate/threshold from its train rule — the v23
precedent):

- **P1045 Port-channel-subinterface holdout standard**: (1) A floor
  500000; (2) C cap 30; (3) F cap 1000000; (4) L cap 5000000.
- **P1046 Port-channel-subinterface holdout second standard**: (1) N
  cap 10000; (2) Q floor 1000; (3) T cap 200; (4) W cap 10000000.

Leaf accounting: train rules touch 24 leaf-slots over 24
distinct range leaves (every leaf exactly 1 slot). Holdout
rules touch 8 further leaf-slots over 8 distinct single-use
train leaves, each with a different predicate and threshold
from its train rule. The other 190 range leaves and the 47
enumeration classes are disclosed above as not RS targets.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v282** — RS from P1045/P1046 only, split
   `held_out_v282`, zero prompt overlap against every v1–v281
   file, gated in-generator.
2. **RS Port-channel-subinterface** — profiles P1039–P1044 (part
   `rs_pcsub`).
3. **Finalize** — additions assembly, manifest_v282_addendum
   with strict coverage before/after, BUILD_V282_LOG
   completion, git freeze check on v1–v281 files.

Split quota: RS tranches v23–v279 used quota 24 for the
360-record RS part (realized train 335 / dev 25); carried
unchanged.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V282_LOG.md entry → commit,
direct to main. No "Co-Authored-By: Muse" trailer. Publishing:
push to origin + coverage Pages refresh is authorized (Avinash,
2026-12-02); the slm.aag1091.com public-log clone is NOT touched
in this tranche. Hugging Face publishing still waits.

Generator: `gen_corpus_v282.py` (adapted from
gen_corpus_v281.py; disclosed adaptations: version v281 → v282
throughout, profile ids P1031–P1036/P1037/P1038 →
P1039–P1044 train / P1045/P1046 holdout, profile functions
_rs_profiles281/_rs_profiles_holdout281 → _rs_profiles282/
_rs_profiles_holdout282, the 24 v281 source paths replaced with
the 24 second-pass Port-channel-subinterface range-class paths
of §1 and the §2 profile design (predicates, thresholds and
question values) authored for those ranges, finalize base-file
set extended through v281, coverage dir v281cov → v282cov,
tranche 278 → 279, RS precedent lists extended through v281,
and the finalize blocker text updated for the second RS pass
(285 GO classes built for IV/SR/TE in v280, 24 further range
classes RS-targeted here, the other 190 range classes and the
47 enumeration classes not RS targets in this tranche)). The
adapted generator is diffed against gen_corpus_v281.py
(normalizing the renamed tokens) before any generation; the
only differences are the intended version/profile changes
above.
Verifiers: `verify_v282_common.py`, `verify_v282_holdout.py`,
`verify_v282_rs.py` (adapted from the v281 verifiers, same token
changes).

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

## 5. After v282

With v282 the Port-channel-subinterface tree has RS depth over
48 of the 238 v280 range classes cumulatively (24 in v281 +
24 here), with the other 190 range classes and the 47
enumeration classes keeping their v280 IV/SR/TE depth. What
remains: further RS passes over the remaining range classes,
cross-family compositions, or the L2LISP-subinterface /
MFR-subinterface ground (blocked, Avinash's word required).
This tranche launches NO training; v282 records land in later
snapshots.
