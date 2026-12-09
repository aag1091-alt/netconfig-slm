# Corpus v175 plan — DEPTH tranche 172 (RS, Cellular profiles)

Status: written 2026-12-09 BEFORE any v175 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v174 supplied IV/SR/TE depth
over the 29 GO classes of the v174 fresh probe over the whole
Cellular tree and explicitly deferred RS to this tranche (the
v164→v165 pattern). This tranche supplies that RS: hand-authored
deployment profiles embedded in the prompt, each rule a simple
declarative predicate over one v174-ground range leaf, 15 questions
per rule, verdicts computed by the predicate in the generator and
re-evaluated independently by fresh checker code that parses the
rule text and the tested value back out of the prompt. RS records
carry `validation: {tool: none}` — no yangson arbitration applies
to profile rules (v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44/v46/
v48/v50/v54/v56/v58/v60/v62/v64/v66/v68/v70/v73/v75/v77/v79/v81/
v83/v85/v87/v89/v91/v94/v96/v99/v101/v103/v105/v107/v109/v111/
v113/v115/v117/v119/v121/v123/v125/v127/v129/v131/v133/v135/v137/
v139/v141/v143/v145/v147/v149/v151/v153/v155/v157/v159/v161/v163/
v165/v167/v169/v171/v173 precedent); the base schema facts
(ranges) come from pyang only, via `gen_corpus_v4.wide_facts` /
the v174 generator's `classes()` table, and every rule's source
path is a real constrained fact in that supply (re-verified
2026-12-09, §1 — the v174 derivation re-run this run: exactly 29
classes, 27 range / 2 enumeration; all 23 chosen paths present,
ranges identical to the v174 §1 values, every class must/when-free
by the v174 class filter).
Supply note: the v174 GO set carries **27 range classes** (the
other 2 GO classes are enumerations, which are NOT RS targets —
numeric predicates only, the v38/v40/v75/v81/v85/v87/v89/v94/v96/
v99/v101/v103/v113/v163 convention). This tranche follows the
standard 6-profile × 4-rule train shape over **23 of the 27 range
leaves** (the v40 pattern: RS over a subset, the rest keep their
IV/SR/TE depth only): the 4 range leaves not RS-targeted are the
helper-address udl Loopback/MFR pair, the mroute-proxy MFR leaf
and the uplink-extension MFR leaf — all choice-ancestor
interface-number leaves whose sibling CEM-ACR/Loopback variants
ARE RS-targeted here (the v101/v111 precedent RS-targeted
choice-ancestor CEM-ACR leaves). Every profile targets at least
four DISTINCT leaves and no profile reuses the same leaf in two
of its rules (the v23 guard, held in full); leaves are reused
ACROSS profiles only where the pair-comparison rule of P620
re-touches the query-interval / proxy-report-interval leaves,
each time with a DIFFERENT predicate from every other rule
touching the same leaf. Train rules touch 25 leaf-slots over the
23 distinct range leaves (the P620 pair counts two slots).
Holdout profiles re-predicate train leaves with different
predicates, thresholds and question values (the v23 precedent),
so holdout prompts are disjoint from train prompts by
construction as well as by the zero-overlap gate. No Codex gate.
Corpus v1–v174 files are FROZEN. All v175 work lands as new
files: `gen_corpus_v175.py`, `corpus/parts_v175/`,
`corpus/train_v175_additions.jsonl`,
`corpus/dev_v175_additions.jsonl`, `corpus/holdout_v175.jsonl`,
`corpus/BUILD_V175_LOG.md`, `corpus/manifest_v175_addendum.json`,
`verify_v175_rs.py`, `verify_v175_holdout.py`,
`verify_v175_common.py`. This tranche launches NO training,
spends $0, and publishes nothing to Hugging Face — its records
land in later snapshots.

Baseline (verified 2026-12-09 by line count / manifest
accounting): corpus total **158,697 train**, dev 8,734, holdouts
total 26,821. Coverage after v174 (strict, v3_coverage.py):
**75,154 raw / 39,775 normalized** of 154,052 / 68,248 eligible
(goal 77,026 raw = 50%; 75,154 = 97.5% of the goal).
This is a DEPTH tranche over leaves already evidenced in v174,
so coverage is expected to stay flat — the gain is RS depth,
reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-09)

All 23 RS-targeted range classes of the v174 `classes()` table
(derived 2026-12-09 with the repo venv python by running the
v174 generator's `classes()` derivation: exactly 29 classes, 27
range / 2 enumeration — matching the v174 plan §1 probe counts;
every path present in transparent form, type/range identical to
the v174 §1 values, `must=[]` / `when=[]` on every leaf by the
v174 class filter):

Backup / uplink interface references:

- `/native/interface/Cellular/backup/interface/CEM-ACR` — uint8 0..255
- `/native/interface/Cellular/backup/interface/Loopback` — uint32 0..2147483647
- `/native/interface/Cellular/backup/interface/MFR` — uint32 0..2147483647
- `/native/interface/Cellular/uplink-extension/interface/CEM-ACR` — uint8 0..255
- `/native/interface/Cellular/uplink-extension/interface/Loopback` — uint32 0..2147483647

IGMP helper / proxy interface references:

- `/native/interface/Cellular/ip/igmp/helper-address/udl/CEM-ACR` — uint8 0..255
- `/native/interface/Cellular/ip/igmp/mroute-proxy/CEM-ACR` — uint8 0..255
- `/native/interface/Cellular/ip/igmp/mroute-proxy/Loopback` — uint32 0..2147483647

IGMP timers / limits:

- `/native/interface/Cellular/ip/igmp/last-member-query-count` — uint8 1..7
- `/native/interface/Cellular/ip/igmp/last-member-query-interval` — uint16 100..25500
- `/native/interface/Cellular/ip/igmp/limit-container/limit` — uint16 1..64000
- `/native/interface/Cellular/ip/igmp/proxy-report-interval` — uint16 1..18000
- `/native/interface/Cellular/ip/igmp/querier-timeout` — uint16 60..300
- `/native/interface/Cellular/ip/igmp/query-interval` — uint16 1..18000
- `/native/interface/Cellular/ip/igmp/query-max-response-time` — uint16 1..25
- `/native/interface/Cellular/ip/igmp/robustness-variable` — uint8 1..7
- `/native/interface/Cellular/ip/igmp/tcn/query/count` — uint16 1..10
- `/native/interface/Cellular/ip/igmp/tcn/query/interval` — uint16 1..255
- `/native/interface/Cellular/ip/igmp/v3-query-max-response-time` — uint16 1..3175
- `/native/interface/Cellular/ip/igmp/version` — uint8 1..3

IPv6 RA / xconnect:

- `/native/interface/Cellular/ipv6/nd/ra/interval/interval_sec` — uint16 4..65535
- `/native/interface/Cellular/ipv6/nd/ra/specific-route/lifetime` — uint32 0..4294967295
- `/native/interface/Cellular/xconnect/vcid` — uint32 1..4294967295

NOT RS targets: the 2 enumeration classes (ipv6 nd ra
specific-route preference {High, Medium, Low}, xconnect
encapsulation {mpls, l2tpv3} — numeric predicates only, the
convention above) and the 4 range leaves named in the supply
note (helper-address udl Loopback/MFR, mroute-proxy MFR,
uplink-extension MFR), which keep their v174 IV depth only.

Predicate vocabulary (v38/v40/v42/v44/v68/v70/v73/v75/v81/v83/
v103/v113/v163 style): cap, floor, multiple, exactly, and one
pair comparison per profile at most ("X must be below Y", both
values in the question; pair nouns carry no standalone digits).
Every tested value lies inside the leaf's base schema range —
the profile is always the stricter constraint.

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (…P613/P614 v173
holdout; v174 authored no RS profiles). v175 train =
**P615–P620**; v175 holdout = **P621/P622** (reserved — never in
any train/dev record; the generator asserts this). Train
profiles (4 rules × 15 = 60 each, 360 total):

- **P615 cellular backup standard**: (1) backup interface
  CEM-ACR cap 200; (2) backup interface Loopback floor 100;
  (3) backup interface MFR multiple of 5; (4) igmp
  last-member-query-count exactly 4.
- **P616 cellular igmp query standard**: (1) igmp
  last-member-query-interval cap 20000; (2) igmp query-interval
  floor 100; (3) igmp query-max-response-time multiple of 5;
  (4) igmp robustness-variable exactly 2.
- **P617 cellular igmp limit standard**: (1) igmp limit cap
  32000; (2) igmp proxy-report-interval floor 1000; (3) igmp
  querier-timeout multiple of 10; (4) igmp tcn query count
  exactly 5.
- **P618 cellular igmp tcn and helper standard**: (1) igmp tcn
  query interval cap 200; (2) igmp v3-query-max-response-time
  floor 100; (3) igmp version exactly 3; (4) igmp
  helper-address CEM-ACR multiple of 5.
- **P619 cellular ipv6 and xconnect standard**: (1) ipv6 nd ra
  interval cap 3600; (2) ipv6 nd ra specific-route lifetime
  floor 1000; (3) xconnect vcid multiple of 1000; (4)
  uplink-extension interface CEM-ACR exactly 100.
- **P620 cellular relation standard**: (1) pair — igmp
  query-interval must be below igmp proxy-report-interval;
  (2) igmp mroute-proxy Loopback multiple of 10; (3)
  uplink-extension interface Loopback floor 500; (4) igmp
  mroute-proxy CEM-ACR exactly 50.

Holdout profiles (4 rules × 15 = 60 each, 120 total; generated
FIRST; every rule re-predicates a train leaf with a different
predicate/threshold — the v23 precedent):

- **P621 cellular holdout standard**: (1) igmp
  last-member-query-interval multiple of 100; (2) igmp
  robustness-variable floor 3; (3) igmp limit multiple of
  1000; (4) ipv6 nd ra interval exactly 600.
- **P622 cellular holdout relation standard**: (1) pair — igmp
  query-max-response-time must be below igmp query-interval;
  (2) ipv6 nd ra specific-route lifetime multiple of 1000;
  (3) xconnect vcid cap 1000000000; (4) igmp querier-timeout
  floor 120.

Leaf accounting: train rules touch 25 leaf-slots over the 23
distinct range leaves (the P620 pair counts two slots);
query-interval and proxy-report-interval appear twice each
(standalone in P616/P617 and in the P620 pair), each time with
a different predicate; every other leaf appears once. Holdout
rules touch 9 further leaf-slots over 8 leaves (all but
query-max-response-time as a standalone — it appears in the
P622 pair), each with a different predicate and threshold from
its train rules. Within-profile leaf-disjointness holds for
all eight profiles (P615–P619 4 distinct each, P620 5 counting
the pair's two leaves, P621 4, P622 5 counting the pair's two
leaves).

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v175** — RS from P621/P622 only, split
   `held_out_v175`, zero prompt overlap against every v1–v174
   file, gated in-generator.
2. **RS Cellular** — profiles P615–P620 (part `rs_cell`).
3. **Finalize** — additions assembly, manifest_v175_addendum
   with strict coverage before/after, BUILD_V175_LOG
   completion, git freeze check on v1–v174 files.

Split quota: RS tranches v23–v173 used quota 24 for the
360-record RS part (realized train 335 / dev 25); carried
unchanged.

Every batch: generate → prompt dedupe → independent
verification (fresh checker per batch) → BUILD_V175_LOG.md
entry → commit, direct to main. No "Co-Authored-By: Muse"
trailer. Publishing: push to origin + coverage Pages refresh
is authorized (Avinash, 2026-12-02); the slm.aag1091.com
public-log clone is NOT touched in this tranche. Hugging Face
publishing still waits.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson
  library → PM-only. The same absence holds for the
  modules/classes documented in v61/v65/v72/v76/v78/v80/v84/
  v86/v88/v90/v92/v93/v104 and the 12 NO-GO Cellular classes
  of the v174 plan §1. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v175

With v175 the Cellular tree has full IV/SR/TE/RS depth over
the v174 probe map (RS over 23 of 27 range leaves; the 2
enumeration classes and the 4 non-targeted range leaves keep
their v174 IV/SR/TE depth only). What remains: the other
non-reserved interface list types, cross-family compositions
tranche 2+, or the held B1 library extension. Training stays
held until Avinash says run it in chat; v175 records land in
later snapshots.
