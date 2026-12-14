# Corpus v283 plan — DEPTH tranche 280 (RS, Port-channel-subinterface profiles, third pass)

Status: written 2026-12-14 BEFORE any v283 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v280 supplied IV/SR/TE depth
over the 285 GO classes of the Port-channel-subinterface tree
under the companion-state extension, v281 supplied RS over the
first 24 selected range classes of that supply, and v282 supplied
RS over the next 24. This tranche is the THIRD RS pass: RS over
the next 24 distinct range classes of the same v280 supply
(disjoint from v281's and v282's 48 by construction — the §1
selection excludes every v281/v282 leaf), following the same
established RS method: hand-authored deployment profiles embedded
in the prompt, each rule a simple declarative predicate over one
v280-ground range leaf, 15 questions per rule, verdicts computed
by the predicate in the generator and re-evaluated independently
by fresh checker code that parses the rule text and the tested
value back out of the prompt. RS records carry
`validation: {tool: none}` — no yangson arbitration applies to
profile rules (v23–v282 RS precedent); the base schema facts
(ranges) come from pyang only, via `gen_corpus_v4.wide_facts` /
the v280 generator's `classes()` table, and every rule's source
path is a real constrained fact in that supply (re-verified
2026-12-14, §1 — the v280 derivation re-run this run in the RS
form: exactly 285 classes, 238 range / 47 enumeration, 187
SR/TE-eligible, 0 PRE_EXCLUDED; all 24 selected range paths
present in the wide facts with types identical to the §1
values, must/when-free on every leaf, AND present in the v280
train/dev/holdout records; derive_v283.py + derive_out in
hidden_files/v283probe/, ALL_CLASSES_OK True).
Supply note: the v280 GO set carries **238 range classes**
(plus 47 enumeration classes, which are NOT RS targets in this
tranche — numeric predicates only, the v271 convention; the
enumeration classes keep their v280 IV/SR/TE depth). The
standard 6-profile × 4-rule train shape (24 rule slots)
therefore runs over 24 distinct range leaves selected in §1;
the remaining 166 range leaves (190 not RS-targeted in v282,
minus this tranche's 24) keep their v280 IV/SR/TE depth
and are NOT RS targets in this tranche (the v91/v96 precedent:
24 slots over a larger supply, remainder disclosed, not
padded). Selection rule for this pass (disclosed): in
`classes()` table order, digit-free prompt nouns (the v271
lesson), single (non-union) ranges, and range width at least 6 —
19 wide classes remain under the v281/v282 width floor, so the
floor is relaxed from width ≥20 to width ≥6 for this pass,
admitting 5 narrow classes (energywise level range, IGMP
last-member-query-count, robustness-variable, TCN query count
and OSPF authentication-key auth-type); question values for
narrow leaves repeat by design, as they already do in every RS
tranche's 15-scenario lists, and every tested value lies inside
the leaf's base schema range. Every profile targets 4 DISTINCT
leaves (the v23 guard). No pair rules are authored in this
tranche: all rules are standalone cap/floor/multiple/exactly
predicates (the v271 precedent). Holdout profiles re-predicate
single-use train leaves with different predicates, thresholds
and question values (the v23 precedent), so holdout prompts are
disjoint from train prompts by construction as well as by the
zero-overlap gate. No Codex gate.
Corpus v1–v282 files are FROZEN. All v283 work lands as new
files: `gen_corpus_v283.py`, `corpus/parts_v283/`,
`corpus/train_v283_additions.jsonl`,
`corpus/dev_v283_additions.jsonl`, `corpus/holdout_v283.jsonl`,
`corpus/BUILD_V283_LOG.md`, `corpus/manifest_v283_addendum.json`,
`verify_v283_rs.py`, `verify_v283_holdout.py`,
`verify_v283_common.py`. This tranche launches NO training,
spends $0, and publishes nothing to Hugging Face — its records
land in later snapshots.

Baseline (verified 2026-12-14 by line count / manifest
accounting): corpus total **202,439 train**, dev 12,820,
holdouts total 40,247. Coverage after v282 (strict,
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

- `energywise/level/range` — uint8 0..10
- `ip/igmp/last-member-query-count` — uint8 1..7
- `ip/igmp/robustness-variable` — uint8 1..7
- `ip/igmp/tcn/query/count` — uint16 1..10
- `ip/router-ospf/ospf/authentication-key/auth-type` — uint8 0..7
- `isis/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/downstream` — uint16 1..255
- `isis/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/linecard-disjoint` — uint16 1..255
- `isis/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/lowest-backup-path-metric` — uint16 1..255
- `isis/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/node-protecting` — uint16 1..255
- `isis/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/primary-path` — uint16 1..255
- `isis/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/secondary-path` — uint16 1..255
- `isis/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/srlg-disjoint` — uint16 1..255
- `isis/remote-psnp-delay/number` — uint32 1..10000
- `mpls/traffic-eng/administrative-weight` — uint32 0..4294967295
- `mpls/traffic-eng/backup-path/Tunnel/name` — uint32 0..2147483647
- `plim/qos/input/policer/bandwidth/bandwidth-value` — uint32 150000..100000000
- `plim/qos/input/queue_new/strict-priority/pause/threshold` — uint8 0..99
- `plim/qos/input/queue_new/zero/pause/threshold` — uint8 0..99
- `switchport-config/switchport/port-security-config/port-security/maxcount/max-addresses` — uint16 1..4097
- `switchport-config/switchport/port-security-config/port-security/maximum-address-config/maximum/maximum` — uint16 1..4096
- `switchport-config/switchport/private-vlan/trunk/native/vlan/vlans` — uint16 1..4094
- `uplink-extension/interface/CEM-ACR` — uint8 0..255
- `uplink-extension/interface/Loopback` — uint32 0..2147483647
- `uplink-extension/interface/MFR` — uint32 0..2147483647

NOT RS targets in this tranche: the other 166 range classes
and all 47 enumeration classes of the v280 GO set — they keep
their v280 IV/SR/TE depth. The 55 NO-GO classes of the v280
companion probe stay excluded at plan time.

Predicate vocabulary (v271 style): cap, floor, multiple,
exactly. Every tested value lies inside the leaf's base schema
range — the profile is always the stricter constraint.

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (…P1045/P1046 v282
holdout — verified by a corpus-wide profile-id scan this run,
highest in use = P1046).
v283 train = **P1047–P1052**; v283 holdout = **P1053/P1054**
(reserved — never in any train/dev record; the generator
asserts this).
Train profiles (4 rules × 15 = 60 each, 360 total). Leaf
letters: A = energywise level range, B = ip igmp
last-member-query-count, C = ip igmp robustness-variable, D =
ip igmp tcn query count, E = ip router-ospf ospf
authentication-key auth-type, F = isis fast-reroute tie-break
fast-reroute-tie-break-list tie-break-grouping downstream, G =
isis fast-reroute tie-break fast-reroute-tie-break-list
tie-break-grouping linecard-disjoint, H = isis fast-reroute
tie-break fast-reroute-tie-break-list tie-break-grouping
lowest-backup-path-metric, I = isis fast-reroute tie-break
fast-reroute-tie-break-list tie-break-grouping
node-protecting, J = isis fast-reroute tie-break
fast-reroute-tie-break-list tie-break-grouping primary-path,
K = isis fast-reroute tie-break fast-reroute-tie-break-list
tie-break-grouping secondary-path, L = isis fast-reroute
tie-break fast-reroute-tie-break-list tie-break-grouping
srlg-disjoint, M = isis remote-psnp-delay number, N = mpls
traffic-eng administrative-weight, O = mpls traffic-eng
backup-path Tunnel name, P = plim qos input policer bandwidth
bandwidth-value, Q = plim qos input queue_new strict-priority
pause threshold, R = plim qos input queue_new zero pause
threshold, S = switchport-config switchport
port-security-config port-security maxcount max-addresses, T =
switchport-config switchport port-security-config
port-security maximum-address-config maximum maximum, U =
switchport-config switchport private-vlan trunk native vlan
vlans, V = uplink-extension interface CEM-ACR, W =
uplink-extension interface Loopback, X = uplink-extension
interface MFR.

- **P1047 Port-channel-subinterface energywise igmp standard**: (1) A cap
  5; (2) B floor 4; (3) C multiple of 2; (4) D exactly 5.
- **P1048 Port-channel-subinterface ospf-auth isis standard**: (1) E cap
  5; (2) F floor 100; (3) G multiple of 5; (4) H exactly 100.
- **P1049 Port-channel-subinterface isis tie-break standard**: (1) I cap
  200; (2) J floor 50; (3) K multiple of 10; (4) L exactly
  100.
- **P1050 Port-channel-subinterface isis mpls plim standard**: (1) M
  cap 5000; (2) N floor 1000000; (3) O multiple of 1000000; (4) P exactly
  10000000.
- **P1051 Port-channel-subinterface plim switchport standard**: (1) Q cap
  50; (2) R floor 10; (3) S multiple of 10; (4) T exactly 1000.
- **P1052 Port-channel-subinterface switchport uplink standard**: (1) U cap
  2000; (2) V floor 100; (3) W multiple of 1000; (4) X exactly
  1000000.

Holdout profiles (4 rules × 15 = 60 each, 120 total; generated
FIRST; every rule re-predicates a single-use train leaf with a
different predicate/threshold from its train rule — the v23
precedent):

- **P1053 Port-channel-subinterface holdout standard**: (1) A floor
  3; (2) C cap 5; (3) F cap 200; (4) L cap 200.
- **P1054 Port-channel-subinterface holdout second standard**: (1) N
  cap 1000000000; (2) Q floor 25; (3) T cap 2000; (4) W cap 10000000.

Leaf accounting: train rules touch 24 leaf-slots over 24
distinct range leaves (every leaf exactly 1 slot). Holdout
rules touch 8 further leaf-slots over 8 distinct single-use
train leaves, each with a different predicate and threshold
from its train rule. The other 166 range leaves and the 47
enumeration classes are disclosed above as not RS targets.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v283** — RS from P1053/P1054 only, split
   `held_out_v283`, zero prompt overlap against every v1–v282
   file, gated in-generator.
2. **RS Port-channel-subinterface** — profiles P1047–P1052 (part
   `rs_pcsub`).
3. **Finalize** — additions assembly, manifest_v283_addendum
   with strict coverage before/after, BUILD_V283_LOG
   completion, git freeze check on v1–v282 files.

Split quota: RS tranches v23–v282 used quota 24 for the
360-record RS part (realized train 335 / dev 25); carried
unchanged.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V283_LOG.md entry → commit,
direct to main. No "Co-Authored-By: Muse" trailer. Publishing:
push to origin + coverage Pages refresh is authorized (Avinash,
2026-12-02); the slm.aag1091.com public-log clone is NOT touched
in this tranche. Hugging Face publishing still waits.

Generator: `gen_corpus_v283.py` (adapted from
gen_corpus_v282.py; disclosed adaptations: version v282 → v283
throughout, profile ids P1039–P1044/P1045/P1046 →
P1047–P1052 train / P1053/P1054 holdout, profile functions
_rs_profiles282/_rs_profiles_holdout282 → _rs_profiles283/
_rs_profiles_holdout283, the 24 v282 source paths replaced with
the 24 third-pass Port-channel-subinterface range-class paths
of §1 and the §2 profile design (predicates, thresholds and
question values) authored for those ranges, finalize base-file
set extended through v282, coverage dir v282cov → v283cov,
tranche 279 → 280, RS precedent lists extended through v282,
the finalize blocker text updated for the third RS pass, and
the multiple-of question-value helper capped at the leaf's
range maximum and cycled for the narrow classes admitted by
the §1 width-≥6 selection rule (generator-side value-list
construction only; no labels or predicates change)). The
adapted generator is diffed against gen_corpus_v282.py
(normalizing the renamed tokens) before any generation; the
only differences are the intended version/profile changes
above.
Verifiers: `verify_v283_common.py`, `verify_v283_holdout.py`,
`verify_v283_rs.py` (adapted from the v282 verifiers, same token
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

## 5. After v283

With v283 the Port-channel-subinterface tree has RS depth over
72 of the 238 v280 range classes cumulatively (24 in v281 +
24 in v282 + 24 here), with the other 166 range classes and the
47 enumeration classes keeping their v280 IV/SR/TE depth. What
remains: further RS passes over the remaining range classes
(the digit-noun and multi-range classes need a fresh
methodology call), cross-family compositions, or the
L2LISP-subinterface / MFR-subinterface ground (blocked,
Avinash's word required).
This tranche launches NO training; v283 records land in later
snapshots.
