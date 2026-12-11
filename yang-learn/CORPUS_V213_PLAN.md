# Corpus v213 plan — DEPTH tranche 210 (RS, ip-under-Virtual-Template profiles)

Status: written 2026-12-10 BEFORE any v213 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v212 supplied IV/SR/TE depth over
the 18 ip-under-Virtual-Template GO classes of the v206 probe
and explicitly deferred RS to this tranche (the v210→v211 pattern).
This tranche supplies that RS: hand-authored deployment profiles
embedded in the prompt, each rule a simple declarative predicate over
one v212-ground range leaf, 15 questions per rule, verdicts computed
by the predicate in the generator and re-evaluated independently by
fresh checker code that parses the rule text and the tested value
back out of the prompt. RS records carry `validation: {tool: none}` —
no yangson arbitration applies to profile rules (v23/v25/v27/v29/
v31/v33/v36/v38/v40/v42/v44/v46/v48/v50/v54/v56/v58/v60/v62/v64/v66/
v68/v70/v73/v75/v77/v79/v81/v83/v85/v87/v89/v91/v94/v96/v99/v101/
v103/v105/v107/v109/v111/v113/v115/v117/v119/v121/v123/v125/v127/
v129/v131/v133/v135/v137/v139/v141/v143/v145/v147/v149/v151/v153/
v155/v157/v159/v161/v163/v165/v167/v169/v171/v173/v175/v177/v179/
v181/v183/v185/v187/v189/v191/v193/v195/v197/v199/v201/v203/v205/
v207/v209/v211 precedent); the
base schema facts (ranges) come from pyang only, via
`gen_corpus_v4.wide_facts` / the v212 generator's `classes()` table,
and every rule's source path is a real constrained fact in that
supply (re-verified 2026-12-10, §1 — the v212 derivation re-run this
run: exactly 18 classes, 18 range / 0 enumeration; all 12 chosen
paths present in the v212 classes() table AND in the v212 train/dev/
holdout records, ranges identical to the v212 §1 values, every class
must/when-free by the v212 class filter; derive_v213.py +
derive_out.txt in hidden_files/v213probe/).
Supply note: the v212 GO set carries **18 range classes**, of which
the 6 helper-address/mroute-proxy leaves are choice-ancestor
(CEM-ACR/Loopback/MFR under each) — SR/TE-ineligible in v212 and
excluded from RS in every prior ip RS tranche (the v193/v203
pattern: the igmp helper-address udl leaves (3) and the igmp
mroute-proxy leaves (3) are not RS-targeted; they keep their v212
IV depth only). That leaves **12 RS-target range classes**, so the
standard 6-profile × 4-rule train shape cannot be filled
leaf-disjointly; this tranche follows the
v83/v103 small-supply pattern (the v195/v205 pattern), disclosed here
rather than padded: every profile targets four DISTINCT leaves and
no profile reuses the same leaf in two of its rules (the v23 guard,
held in full); each of the 12 leaves is used exactly twice ACROSS
train profiles, each reuse with a DIFFERENT predicate (and different
thresholds / question values) from the other rule touching the same
leaf. The first pass (P767–P769) carries the v203 igmp profile
definitions over unchanged (the ranges are identical); the second
pass (P770–P772) is authored this run over the same 12 leaves with
new predicates. Holdout profiles
re-predicate train leaves with different predicates, thresholds and
question values (the v23
precedent), so holdout prompts are disjoint
from train prompts by construction as well as by the zero-overlap
gate. No Codex gate.
Corpus v1–v212 files are FROZEN. All v213 work lands as new files:
`gen_corpus_v213.py`, `corpus/parts_v213/`,
`corpus/train_v213_additions.jsonl`,
`corpus/dev_v213_additions.jsonl`, `corpus/holdout_v213.jsonl`,
`corpus/BUILD_V213_LOG.md`, `corpus/manifest_v213_addendum.json`,
`verify_v213_rs.py`, `verify_v213_holdout.py`,
`verify_v213_common.py`. This tranche launches NO training, spends
$0, and publishes nothing to Hugging Face — its records land in
later snapshots.

Baseline (verified 2026-12-10 by line count / manifest accounting):
corpus total **176,200 train**, dev 10,225, holdouts total 32,073.
Coverage after v212 (strict, v3_coverage.py): **75,175 raw /
39,775 normalized** of 154,052 / 68,248 eligible (goal 77,026 raw =
50%; 75,175 = 97.6% of the goal).
This is a DEPTH tranche over leaves already evidenced in v212,
so coverage is expected to stay flat — the gain is RS depth,
reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-10)

All 12 RS-targeted range classes of the v212 `classes()` table
(the v212 plan §1 derivation: exactly 18 classes, 18
range / 0 enumeration — matching the v206 probe counts;
every path present in transparent form, type/range identical to
the v212 §1 values, `must=[]` / `when=[]` on every leaf by the v212
class filter, all 12 SR/TE-eligible in v212):

IGMP query (P767 train, first pass):

- `/native/interface/Virtual-Template/ip/igmp/last-member-query-count` — 1..7
- `/native/interface/Virtual-Template/ip/igmp/last-member-query-interval` — 100..25500
- `/native/interface/Virtual-Template/ip/igmp/query-interval` — 1..18000
- `/native/interface/Virtual-Template/ip/igmp/query-max-response-time` — 1..25

IGMP limit / timeout (P768 train, first pass):

- `/native/interface/Virtual-Template/ip/igmp/limit-container/limit` — 1..64000
- `/native/interface/Virtual-Template/ip/igmp/proxy-report-interval` — 1..18000
- `/native/interface/Virtual-Template/ip/igmp/querier-timeout` — 60..300
- `/native/interface/Virtual-Template/ip/igmp/robustness-variable` — 1..7

IGMP TCN / version (P769 train, first pass):

- `/native/interface/Virtual-Template/ip/igmp/tcn/query/count` — 1..10
- `/native/interface/Virtual-Template/ip/igmp/tcn/query/interval` — 1..255
- `/native/interface/Virtual-Template/ip/igmp/v3-query-max-response-time` — 1..3175
- `/native/interface/Virtual-Template/ip/igmp/version` — 1..3

NOT RS targets (choice-ancestor leaves, IV depth only in v212, per
the v193/v203 exclusion): igmp helper-address udl CEM-ACR (0..255),
Loopback (0..2147483647) and MFR (0..2147483647); igmp mroute-proxy
CEM-ACR (0..255), Loopback (0..2147483647) and MFR (0..2147483647).

Profiles: P767–P772 train (6 profiles × 4 rules × 15 questions =
360 records), P773/P774 holdout (2 profiles × 4 rules × 15 = 120
records). Profile ids continue the global sequence (…P765/P766
v211 holdout; v212 authored no RS profiles — verified by a
corpus-wide profile-id scan this run, highest in use = P766).
Every profile targets four DISTINCT leaves (the v23 P32 collision
lesson); leaves are reused across profiles only, each time with a
different predicate (the v83/v103 small-supply pattern). All question values lie inside the
leaf's base schema range, so every verdict is decided by the profile
predicate alone.

Train profiles (rule predicates):

- **P767 igmp query standard** (v203 P727 carried over): (1) igmp
  last-member-query-count cap 5; (2) igmp last-member-query-interval
  floor 1000; (3) igmp query-interval multiple of 100; (4) igmp
  query-max-response-time exactly 10.
- **P768 igmp limit and timeout standard** (v203 P728 carried
  over): (1) igmp limit cap 32000; (2) igmp proxy-report-interval
  floor 500; (3) igmp querier-timeout multiple of 10; (4) igmp
  robustness-variable exactly 3.
- **P769 igmp tcn and version standard** (v203 P729 carried over):
  (1) igmp tcn query count cap 8; (2) igmp tcn query interval floor
  10; (3) igmp v3-query-max-response-time multiple of 25; (4) igmp
  version exactly 2.
- **P770 igmp query second standard** (authored this run): (1) igmp
  last-member-query-count floor 3; (2) igmp
  last-member-query-interval cap 10000; (3) igmp query-interval
  floor 1000; (4) igmp query-max-response-time cap 20.
- **P771 igmp limit second standard** (authored this run): (1) igmp
  limit floor 1000; (2) igmp proxy-report-interval cap 9000;
  (3) igmp querier-timeout floor 100; (4) igmp robustness-variable
  cap 5.
- **P772 igmp tcn second standard** (authored this run): (1) igmp
  tcn query count floor 3; (2) igmp tcn query interval cap 200;
  (3) igmp v3-query-max-response-time cap 2000; (4) igmp version
  cap 2.

Holdout profiles (4 rules × 15 = 60 each, 120 total; generated
FIRST; every rule re-predicates a train leaf with a different
predicate/threshold from BOTH train passes — the v23 precedent):

- **P773 holdout standard**: (1) igmp last-member-query-count
  exactly 4; (2) igmp limit multiple of 1000; (3) igmp
  v3-query-max-response-time floor 500; (4) igmp tcn query interval
  multiple of 5.
- **P774 holdout second standard**: (1) igmp
  last-member-query-interval multiple of 100; (2) igmp
  querier-timeout exactly 200; (3) igmp robustness-variable floor
  2; (4) igmp version floor 2.

Leaf accounting: train rules touch 24 leaf-slots over the 12
distinct RS-target range leaves; every leaf appears exactly twice,
each time with a different predicate. Holdout rules touch 8
leaf-slots over 8 leaves, each
with a different predicate and threshold from its train rules.
Within-profile leaf-disjointness holds for all eight profiles
(P767–P774, 4 distinct leaves each).

## 2. Reservations (holdout first)

Holdout-v213 is generated BEFORE any train part, from profiles
P773/P774 only (§1); their profile ids never appear in train/dev
(asserted in-generator). Reserved holdout pools from earlier
tranches (the 20,220 reserved-list interface facts, the 2,300
reserved-hash non-interface facts) stay holdout-only and are NOT
used here — holdout-v213 reservations are the fresh P773/P774
profile material.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v213** — RS from P773/P774 only, split
   `held_out_v213`, zero prompt overlap against every v1–v212
   file, gated in-generator.
2. **RS ip-Virtual-Template** — profiles P767–P772 (part
   `rs_virtualtemplateip`).
3. **Finalize** — additions assembly, manifest_v213_addendum
   with strict coverage before/after, BUILD_V213_LOG
   completion, git freeze check on v1–v212 files.

Split quota: RS tranches v23–v211 used quota 24 for the
360-record RS part (realized train 335 / dev 25); carried
unchanged.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V213_LOG.md entry → commit,
direct to main. No "Co-Authored-By: Muse" trailer. Publishing:
push to origin + coverage Pages refresh is authorized (Avinash,
2026-12-02); the slm.aag1091.com public-log clone is NOT touched
in this tranche. Hugging Face publishing still waits.

Generator: `gen_corpus_v213.py` (adapted from gen_corpus_v203.py;
disclosed adaptations: scope Tunnel → Virtual-Template, version
v203 → v213 throughout, probe references v196 → v206, prior-
tranche references v202 → v212, profile ids P727–P732/P733/P734
→ P767–P772 train / P773/P774 holdout, part name
rs_tunnelip → rs_virtualtemplateip, the ospf source paths and
nouns (P_M–P_X / M–X of v203) are dropped — the
ip-under-Virtual-Template supply is igmp-only, its 12 RS-target
leaves are v203's A–L paths with the interface list type changed,
train profiles P770–P772 and holdout profiles P773/P774 are
authored this run (plan §1, the small-supply second pass),
finalize base-file set extended through v212, coverage dir v203cov →
v213cov, tranche 200 → 210, and the finalize blocker text
updated for the 101 NO-GO Virtual-Template classes of the v206
probe).
The adapted generator is diffed against gen_corpus_v203.py
(normalizing the renamed tokens) before any generation; the
only differences are the intended version/scope/profile changes
above.
Verifiers: `verify_v213_common.py`, `verify_v213_holdout.py`,
`verify_v213_rs.py` (adapted from the v203 verifiers, same token
changes; part name updated).

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson library
  → PM-only. The same absence holds for the modules/classes
  documented in v61/v65/v72/v76/v78/v80/v84/v86/v88/v90/v92/v93/v104
  and the 101 NO-GO Virtual-Template classes of the v206 plan §1 (the 7
  ip ones via NO_GO in v212). Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v213

With v213 the ip-under-Virtual-Template subtree has full IV/SR/TE/RS
depth over the v206 probe map (RS over all 12 non-choice range
leaves; the 6 choice-ancestor leaves keep IV depth only). What remains:
the last deferred Virtual-Template protocol subtree (ipv6 — 3 GO
classes), the other non-reserved interface list types,
cross-family compositions tranche 2+, or the held B1 library
extension. This tranche launches NO training; v213 records land
in later snapshots.
