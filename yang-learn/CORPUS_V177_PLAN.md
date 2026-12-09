# Corpus v177 plan — DEPTH tranche 174 (RS, ATM profiles)

Status: written 2026-12-09 BEFORE any v177 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v176 supplied IV/SR/TE depth
over the 33 GO classes of the v176 fresh probe over the whole
ATM tree and explicitly deferred RS to this tranche (the
v174→v175 pattern). This tranche supplies that RS: hand-authored
deployment profiles embedded in the prompt, each rule a simple
declarative predicate over one v176-ground range leaf, 15 questions
per rule, verdicts computed by the predicate in the generator and
re-evaluated independently by fresh checker code that parses the
rule text and the tested value back out of the prompt. RS records
carry `validation: {tool: none}` — no yangson arbitration applies
to profile rules (v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44/v46/
v48/v50/v54/v56/v58/v60/v62/v64/v66/v68/v70/v73/v75/v77/v79/v81/
v83/v85/v87/v89/v91/v94/v96/v99/v101/v103/v105/v107/v109/v111/
v113/v115/v117/v119/v121/v123/v125/v127/v129/v131/v133/v135/v137/
v139/v141/v143/v145/v147/v149/v151/v153/v155/v157/v159/v161/v163/
v165/v167/v169/v171/v173/v175 precedent); the base schema facts
(ranges) come from pyang only, via `gen_corpus_v4.wide_facts` /
the v176 generator's `classes()` table, and every rule's source
path is a real constrained fact in that supply (re-verified
2026-12-09, §1 — the v176 derivation re-run this run: exactly 33
classes, 29 range / 4 enumeration; all 23 chosen paths present,
ranges identical to the v176 §1 values, every class must/when-free
by the v176 class filter).
Supply note: the v176 GO set carries **29 range classes** (the
other 4 GO classes are enumerations, which are NOT RS targets —
numeric predicates only, the v38/v40/v75/v81/v85/v87/v89/v94/v96/
v99/v101/v103/v113/v163 convention). This tranche follows the
standard 6-profile × 4-rule train shape over **23 of the 29 range
leaves** (the v40 pattern: RS over a subset, the rest keep their
IV/SR/TE depth only): the 6 range leaves not RS-targeted are the
five remaining Virtual-Template choice variants (encapsulation-pvc
aal5ciscoppp / aal5mux and pvc-encapsulation aal5autoppp /
aal5ciscoppp / aal5mux — their sibling aal5autoppp
encapsulation-pvc variant IS RS-targeted here) and the
uplink-extension MFR leaf (its sibling CEM-ACR/Loopback variants
ARE RS-targeted here). Every profile targets at least
four DISTINCT leaves and no profile reuses the same leaf in two
of its rules (the v23 guard, held in full); leaves are reused
ACROSS profiles only where the pair-comparison rule of P628
re-touches the vbr-nrt PCR / MCR leaves, each time with a
DIFFERENT predicate from every other rule touching the same leaf.
Train rules touch 25 leaf-slots over the 23 distinct range leaves
(the P628 pair counts two slots).
Holdout profiles re-predicate train leaves with different
predicates, thresholds and question values (the v23 precedent),
so holdout prompts are disjoint from train prompts by
construction as well as by the zero-overlap gate. No Codex gate.
Corpus v1–v176 files are FROZEN. All v177 work lands as new
files: `gen_corpus_v177.py`, `corpus/parts_v177/`,
`corpus/train_v177_additions.jsonl`,
`corpus/dev_v177_additions.jsonl`, `corpus/holdout_v177.jsonl`,
`corpus/BUILD_V177_LOG.md`, `corpus/manifest_v177_addendum.json`,
`verify_v177_rs.py`, `verify_v177_holdout.py`,
`verify_v177_common.py`. This tranche launches NO training,
spends $0, and publishes nothing to Hugging Face — its records
land in later snapshots.

Baseline (verified 2026-12-09 by line count / manifest
accounting): corpus total **159,374 train**, dev 8,812, holdouts
total 27,037. Coverage after v176 (strict, v3_coverage.py):
**75,154 raw / 39,775 normalized** of 154,052 / 68,248 eligible
(goal 77,026 raw = 50%; 75,154 = 97.5% of the goal).
This is a DEPTH tranche over leaves already evidenced in v176,
so coverage is expected to stay flat — the gain is RS depth,
reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-09)

All 23 RS-targeted range classes of the v176 `classes()` table
(derived 2026-12-09 with the repo venv python by running the
v176 generator's `classes()` derivation: exactly 33 classes, 29
range / 4 enumeration — matching the v176 plan §1 probe counts;
every path present in transparent form, type/range identical to
the v176 §1 values, `must=[]` / `when=[]` on every leaf by the
v176 class filter):

Backup / uplink interface references:

- `/native/interface/ATM/backup/interface/CEM-ACR` — uint8 0..255
- `/native/interface/ATM/backup/interface/Loopback` — uint32 0..2147483647
- `/native/interface/ATM/backup/interface/MFR` — uint32 0..2147483647
- `/native/interface/ATM/uplink-extension/interface/CEM-ACR` — uint8 0..255
- `/native/interface/ATM/uplink-extension/interface/Loopback` — uint32 0..2147483647

IPv6 RA:

- `/native/interface/ATM/ipv6/nd/ra/interval/interval_sec` — uint16 4..65535
- `/native/interface/ATM/ipv6/nd/ra/specific-route/lifetime` — uint32 0..4294967295

PVC basics:

- `/native/interface/ATM/pvc/bridge-dot1q/encap` — uint16 1..4094
- `/native/interface/ATM/pvc/dialer/pool-member` — uint8 1..255
- `/native/interface/ATM/pvc/encapsulation-pvc/aal5autoppp/Virtual-Template` — uint16 0..4095

PVC OAM:

- `/native/interface/ATM/pvc/oam-pvc/loopback-frequency` — uint16 0..600
- `/native/interface/ATM/pvc/oam-pvc/manage/loopback-freq` — uint16 0..600
- `/native/interface/ATM/pvc/oam/retry/retry-count-DOWN` — uint16 1..600
- `/native/interface/ATM/pvc/oam/retry/retry-count-UP` — uint16 1..600
- `/native/interface/ATM/pvc/oam/retry/retry-poll-freq` — uint16 1..1000

PVC VBR:

- `/native/interface/ATM/pvc/vbr-nrt/MCR` — uint32 1..65535
- `/native/interface/ATM/pvc/vbr-nrt/PCR` — uint32 48..25000
- `/native/interface/ATM/pvc/vbr-rt/Burst-cell-size` — uint32 1..65535
- `/native/interface/ATM/pvc/vbr-rt/PCR` — uint32 48..25000

PVC xconnect:

- `/native/interface/ATM/pvc/xconnect-pw-class/xconnect/vcid` — uint32 1..4294967295
- `/native/interface/ATM/pvc/xconnect/backup/peer/priority` — uint8 1..10
- `/native/interface/ATM/pvc/xconnect/backup/peer/vcid` — uint32 1..4294967295
- `/native/interface/ATM/pvc/xconnect/vcid` — uint32 1..4294967295

NOT RS targets: the 4 enumeration classes (atm bandwidth
{dynamic}, atm route-bridged {ip, ipv6}, ipv6 nd ra
specific-route preference {High, Medium, Low}, pvc xconnect
encapsulation {mpls, l2tpv3} — numeric predicates only, the
convention above) and the 6 range leaves named in the supply
note (the five remaining Virtual-Template variants and the
uplink-extension MFR leaf), which keep their v176 IV/SR/TE
depth only.

Predicate vocabulary (v38/v40/v42/v44/v68/v70/v73/v75/v81/v83/
v103/v113/v163 style): cap, floor, multiple, exactly, and one
pair comparison per profile at most ("X must be below Y", both
values in the question; pair nouns carry no standalone digits).
Every tested value lies inside the leaf's base schema range —
the profile is always the stricter constraint.

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (…P621/P622 v175
holdout; v176 authored no RS profiles). v177 train =
**P623–P628**; v177 holdout = **P629/P630** (reserved — never in
any train/dev record; the generator asserts this). Train
profiles (4 rules × 15 = 60 each, 360 total):

- **P623 atm backup standard**: (1) backup interface
  CEM-ACR cap 200; (2) backup interface Loopback floor 100;
  (3) backup interface MFR multiple of 5; (4) pvc
  bridge-dot1q encap exactly 100.
- **P624 atm pvc oam standard**: (1) pvc oam-pvc
  loopback-frequency cap 300; (2) pvc oam retry-count-DOWN
  floor 10; (3) pvc oam retry-count-UP multiple of 10;
  (4) pvc oam retry-poll-freq exactly 100.
- **P625 atm vbr standard**: (1) pvc vbr-nrt MCR cap
  32000; (2) pvc vbr-nrt PCR floor 1000; (3) pvc vbr-rt
  Burst-cell-size multiple of 100; (4) pvc vbr-rt PCR
  exactly 5000.
- **P626 atm xconnect standard**: (1) pvc xconnect vcid
  cap 1000000000; (2) pvc xconnect backup peer priority
  exactly 5; (3) pvc xconnect backup peer vcid multiple of
  1000; (4) uplink-extension interface CEM-ACR floor 10.
- **P627 atm ipv6 and template standard**: (1) ipv6 nd ra
  interval cap 3600; (2) ipv6 nd ra specific-route lifetime
  floor 1000; (3) pvc encapsulation aal5autoppp
  Virtual-Template multiple of 5; (4) pvc dialer
  pool-member exactly 50.
- **P628 atm relation standard**: (1) pair — pvc vbr-nrt
  PCR must be below pvc vbr-nrt MCR; (2) pvc oam-pvc manage
  loopback-freq cap 200; (3) uplink-extension interface
  Loopback multiple of 10; (4) pvc xconnect-pw-class vcid
  exactly 100.

Holdout profiles (4 rules × 15 = 60 each, 120 total; generated
FIRST; every rule re-predicates a train leaf with a different
predicate/threshold — the v23 precedent):

- **P629 atm holdout standard**: (1) pvc oam-pvc
  loopback-frequency multiple of 100; (2) pvc vbr-rt PCR
  floor 100; (3) pvc bridge-dot1q encap multiple of 2;
  (4) ipv6 nd ra interval exactly 600.
- **P630 atm holdout relation standard**: (1) pair — pvc
  oam retry-count-DOWN must be below pvc oam
  retry-poll-freq; (2) pvc xconnect vcid multiple of 1000;
  (3) pvc dialer pool-member cap 200; (4) pvc oam-pvc manage
  loopback-freq floor 100.

Leaf accounting: train rules touch 25 leaf-slots over the 23
distinct range leaves (the P628 pair counts two slots);
vbr-nrt PCR and vbr-nrt MCR appear twice each (standalone in
P625 and in the P628 pair), each time with a different
predicate; every other leaf appears once. Holdout
rules touch 9 further leaf-slots over 9 leaves (the P630 pair
counts two slots), each with a different predicate and
threshold from its train rules. Within-profile leaf-disjointness
holds for all eight profiles (P623–P627 4 distinct each, P628
5 counting the pair's two leaves, P629 4, P630 5 counting the
pair's two leaves).

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v177** — RS from P629/P630 only, split
   `held_out_v177`, zero prompt overlap against every v1–v176
   file, gated in-generator.
2. **RS ATM** — profiles P623–P628 (part `rs_atm`).
3. **Finalize** — additions assembly, manifest_v177_addendum
   with strict coverage before/after, BUILD_V177_LOG
   completion, git freeze check on v1–v176 files.

Split quota: RS tranches v23–v175 used quota 24 for the
360-record RS part (realized train 335 / dev 25); carried
unchanged.

Every batch: generate → prompt dedupe → independent
verification (fresh checker per batch) → BUILD_V177_LOG.md
entry → commit, direct to main. No "Co-Authored-By: Muse"
trailer. Publishing: push to origin + coverage Pages refresh
is authorized (Avinash, 2026-12-02); the slm.aag1091.com
public-log clone is NOT touched in this tranche. Hugging Face
publishing still waits.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson
  library → PM-only. The same absence holds for the
  modules/classes documented in v61/v65/v72/v76/v78/v80/v84/
  v86/v88/v90/v92/v93/v104/v174 and the 34 NO-GO ATM classes
  of the v176 plan §1. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v177

With v177 the ATM tree has full IV/SR/TE/RS depth over
the v176 probe map (RS over 23 of 29 range leaves; the 4
enumeration classes and the 6 non-targeted range leaves keep
their v176 IV/SR/TE depth only). What remains: the other
non-reserved interface list types, cross-family compositions
tranche 2+, or the held B1 library extension. Training stays
held until Avinash says run it in chat; v177 records land in
later snapshots.
