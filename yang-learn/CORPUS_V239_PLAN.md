# Corpus v239 plan — DEPTH tranche 236 (RS, VirtualPortGroup/ip profiles)

Status: written 2026-12-12 BEFORE any v239 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v238 supplied IV/SR/TE depth over
the 18 ip-under-VirtualPortGroup GO classes of the v236 probe
and explicitly deferred RS to this tranche (the v231→v232 pattern).
This tranche supplies that RS: hand-authored deployment profiles embedded in the prompt, each rule a simple
declarative predicate over one v238-ground range leaf, 15 questions
per rule, verdicts computed by the predicate in the generator and
re-evaluated independently by fresh checker code that parses the rule
text and the tested value back out of the prompt. RS records carry
`validation: {tool: none}` — no yangson arbitration applies to profile
rules (v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44/v46/v48/v50/v54/
v56/v58/v60/v62/v64/v66/v68/v70/v73/v75/v77/v79/v81/v83/v85/v87/v89/
v91/v94/v96/v99/v101/v103/v105/v107/v109/v111/v113/v115/v117/v119/
v121/v123/v125/v127/v129/v131/v133/v135/v137/v139/v141/v143/v145/
v147/v149/v151/v153/v155/v157/v159/v161/v163/v165/v167/v169/v171/
v173/v175/v177/v179/v181/v183/v185/v187/v189/v191/v195/v197/v199/
v201/v203/v205/v207/v209/v211/v213/v215/v217/v219/v221/v223/v225/
v227/v229/v232/v234/v237 precedent); the
base schema facts (ranges) come from pyang only, via
`gen_corpus_v4.wide_facts` / the v238 generator's `classes()` table,
and every rule's source path is a real constrained fact in that
supply (re-verified 2026-12-12, §1 — the v238 derivation re-run this
run: exactly 18 classes, 18 range / 0 enumeration; all 18 chosen
paths present in the v238 classes() table AND in the v238 train/dev/
holdout records, ranges identical to the §1 values below, every class
must/when-free by the v238 class filter; derive_v239.py +
derive_out.txt in hidden_files/v239probe/).
Supply note: the v238 GO set carries **18 range classes** (no
enumerations), so the standard 6-profile × 4-rule train shape cannot be filled leaf-disjointly; this tranche follows the
v83/v103/v234 small-supply pattern, disclosed here rather than padded: every
profile targets at least four DISTINCT leaves and no profile reuses
the same leaf in two of its rules (the v23 guard, held in full);
leaves are reused ACROSS profiles, each reuse with a DIFFERENT
predicate (and different thresholds / question values) from every
other rule touching the same leaf. Choice-ancestor leaves
(helper-address/udl and mroute-proxy interface-name leaves) ARE RS targets here, per the v237 precedent — RS
verdicts are profile predicates (validation tool none), so the
SR/TE-eligibility exclusion does not apply. Train rules touch 25 leaf-slots over all 18 distinct
range leaves (the P868 pair counts two slots), so every v238 range leaf gets RS depth. Holdout profiles re-predicate train leaves
with different predicates, thresholds and question values (the v23
precedent), so holdout prompts are disjoint from train prompts by
construction as well as by the zero-overlap gate. No Codex gate.
Corpus v1–v238 files are FROZEN (v235 added no files). All v239 work lands as new files:
`gen_corpus_v239.py`, `corpus/parts_v239/`,
`corpus/train_v239_additions.jsonl`,
`corpus/dev_v239_additions.jsonl`, `corpus/holdout_v239.jsonl`,
`corpus/BUILD_V239_LOG.md`, `corpus/manifest_v239_addendum.json`,
`verify_v239_rs.py`, `verify_v239_holdout.py`,
`verify_v239_common.py`. This tranche launches NO
training, spends $0, and publishes nothing to Hugging Face — its
records land in later snapshots.

Baseline (verified 2026-12-12 by line count / manifest accounting):
corpus total **186,604 train**, dev 11,225, holdouts
total 35,243. Coverage after v238 (strict, v3_coverage.py):
**75,189 raw / 39,775 normalized** of 154,052 / 68,248 eligible
(goal 77,026 raw = 50%; 75,189 = 97.6% of the goal).
This is a DEPTH tranche over leaves already evidenced in v238, so
coverage is expected to stay flat — the gain is RS depth, reported
as such.

## 1. Source paths (pyang facts, re-verified 2026-12-12)

All 18 range classes of the v238 `classes()` table
(the v238 plan §1 derivation: exactly 18 classes, 18
range / 0 enumeration — matching the v236 probe counts;
every path present in transparent form, type/range identical to
the values below, `must=[]` / `when=[]` on every leaf by the v238
class filter):

Helper-address / mroute-proxy (choice-ancestor interface names):

- `/native/interface/VirtualPortGroup/ip/igmp/helper-address/udl/CEM-ACR` — uint8 0..255
- `/native/interface/VirtualPortGroup/ip/igmp/helper-address/udl/Loopback` — uint32 0..2147483647
- `/native/interface/VirtualPortGroup/ip/igmp/helper-address/udl/MFR` — uint32 0..2147483647
- `/native/interface/VirtualPortGroup/ip/igmp/mroute-proxy/CEM-ACR` — uint8 0..255
- `/native/interface/VirtualPortGroup/ip/igmp/mroute-proxy/Loopback` — uint32 0..2147483647
- `/native/interface/VirtualPortGroup/ip/igmp/mroute-proxy/MFR` — uint32 0..2147483647

IGMP timers / limits / queries:

- `/native/interface/VirtualPortGroup/ip/igmp/last-member-query-count` — uint8 1..7
- `/native/interface/VirtualPortGroup/ip/igmp/last-member-query-interval` — uint16 100..25500
- `/native/interface/VirtualPortGroup/ip/igmp/limit-container/limit` — uint16 1..64000
- `/native/interface/VirtualPortGroup/ip/igmp/proxy-report-interval` — uint16 1..18000
- `/native/interface/VirtualPortGroup/ip/igmp/querier-timeout` — uint16 60..300
- `/native/interface/VirtualPortGroup/ip/igmp/query-interval` — uint16 1..18000
- `/native/interface/VirtualPortGroup/ip/igmp/query-max-response-time` — uint16 1..25
- `/native/interface/VirtualPortGroup/ip/igmp/robustness-variable` — uint8 1..7
- `/native/interface/VirtualPortGroup/ip/igmp/tcn/query/count` — uint16 1..10
- `/native/interface/VirtualPortGroup/ip/igmp/tcn/query/interval` — uint16 1..255
- `/native/interface/VirtualPortGroup/ip/igmp/v3-query-max-response-time` — uint16 1..3175
- `/native/interface/VirtualPortGroup/ip/igmp/version` — uint8 1..3

Profiles: P863–P868 train (6 profiles × 4 rules × 15 questions =
360 records), P869/P870 holdout (2 profiles × 4 rules × 15 = 120
records). Profile ids continue the global sequence (…P861/P862
v237 holdout; v238 authored no RS profiles — verified by a corpus-
wide profile-id scan this run, highest in use = P862). Every profile
targets four DISTINCT leaves (the v23 P32 collision lesson); leaves
are reused across profiles only, each time with a different
predicate (the v83/v103/v234 small-supply pattern). All question values lie inside the
leaf's base schema range, so every verdict is decided by the profile
predicate alone.

Profile definitions:

- **P863 igmp helper and query standard**: (1) ip igmp
  helper-address udl CEM-ACR cap 200; (2) ip igmp
  last-member-query-count floor 2; (3) ip igmp query-interval
  multiple of 100; (4) ip igmp querier-timeout exactly 120.
- **P864 igmp limit and interval standard**: (1) ip igmp limit
  cap 32000; (2) ip igmp last-member-query-interval floor 1000;
  (3) ip igmp proxy-report-interval multiple of 100; (4) ip igmp
  robustness-variable exactly 3.
- **P865 igmp mroute-proxy standard**: (1) ip igmp mroute-proxy
  CEM-ACR cap 200; (2) ip igmp mroute-proxy Loopback floor 1000;
  (3) ip igmp query-max-response-time multiple of 5; (4) ip igmp
  version exactly 2.
- **P866 igmp helper-address standard**: (1) ip igmp
  helper-address udl Loopback cap 1000000; (2) ip igmp
  helper-address udl MFR floor 5000; (3) ip igmp tcn query count
  multiple of 2; (4) ip igmp tcn query interval exactly 100.
- **P867 igmp mroute and query standard**: (1) ip igmp
  mroute-proxy MFR cap 1000000; (2) ip igmp query-interval floor
  1000; (3) ip igmp last-member-query-interval multiple of 500;
  (4) ip igmp last-member-query-count exactly 5.
- **P868 igmp relation standard**: (1) pair — ip igmp
  query-max-response-time must be below ip igmp query-interval;
  (2) ip igmp limit floor 1000; (3) ip igmp
  v3-query-max-response-time multiple of 25; (4) ip igmp tcn
  query interval floor 50.

Holdout profiles (4 rules × 15 = 60 each, 120 total; generated
FIRST; every rule re-predicates a train leaf with a different
predicate/threshold — the v23 precedent):

- **P869 igmp holdout standard**: (1) ip igmp helper-address
  udl CEM-ACR floor 50; (2) ip igmp querier-timeout multiple
  of 10; (3) ip igmp proxy-report-interval floor 500; (4) ip
  igmp v3-query-max-response-time exactly 1000.
- **P870 igmp holdout relation standard**: (1) pair — ip igmp
  tcn query count must be below ip igmp tcn query interval;
  (2) ip igmp last-member-query-interval cap 10000; (3) ip igmp
  mroute-proxy CEM-ACR floor 100; (4) ip igmp version floor 2.

Leaf accounting: train rules touch 25 leaf-slots over the 18
distinct range leaves (the P868 pair counts two slots);
query-interval appears three times (multiple / floor / pair),
last-member-query-count, last-member-query-interval, limit,
v3-query-max-response-time and tcn query interval twice each,
each time with a different predicate; holdout rules touch 10 further leaf-slots over 9 leaves,
each with a different predicate and threshold from its train
rules. Within-profile leaf-disjointness holds for all eight
profiles.

## 2. Reservations (holdout first)

Holdout-v239 is generated BEFORE any train part, from profiles
P869/P870 only (plan §1); their profile ids never appear in
train/dev (asserted in-generator). Reserved holdout pools from
earlier tranches (the 20,220 reserved-list interface facts, the
2,300 reserved-hash non-interface facts) stay holdout-only and are
NOT used here — holdout-v239 reservations are the fresh P869/P870
profile material.

## 3. Generator adaptations (disclosed)

Generator: `gen_corpus_v239.py`, adapted from `gen_corpus_v237.py`.
Disclosed adaptations: scope VirtualPortGroup interface-native→VirtualPortGroup/ip,
version v237→v239, supply v236→v238, profile ids
P855–P860/P861/P862 → P863–P868/P869/P870, part name
rs_vpg→rs_vpgip, finalize base-file set extended through v238 (base loop covers
through v234, v235 added no files, then the
v236, v237 and v238 additions explicitly), coverage dir v237cov→v239cov, tranche 234→236,
RS precedent lists extended through v237, finalize blocker text
updated for the VirtualPortGroup/ip/v238 supply (the 13 NO-GO
VirtualPortGroup classes of the v236 probe; the two ip ones via NO_GO in v238, the 3 ipv6 protocol-subtree GO classes stay deferred), and the
profile definitions replaced wholesale with the §1 VirtualPortGroup/ip
definitions over the 18 RS-targeted leaves (new question values
authored for the new ranges; every value inside its leaf's base
range). Verifiers
`verify_v239_common.py` / `verify_v239_holdout.py` /
`verify_v239_rs.py` adapted from the v237 verifiers (profile
sets P863–P868 / P869/P870, part rs_vpgip, held_out_v239).
The adapted generator is diffed against `gen_corpus_v237.py`
(normalizing the renamed tokens) before any generation: only
intended differences.

## 4. Batch order

0. This plan (commit before generating).
1. **Holdout-v239** — RS from P869/P870 only, split `held_out_v239`,
   zero prompt overlap against every v1–v238 file, gated
   in-generator.
2. **RS VirtualPortGroup/ip** — profiles P863–P868 (part `rs_vpgip`).
3. **Finalize** — additions assembly, manifest_v239_addendum with
   strict coverage before/after, BUILD_V239_LOG completion, git
   freeze check on v1–v238 files.

Split quota: RS tranches v23–v237 used quota 24 for the 360-record
RS part (realized train 335 / dev 25); carried unchanged.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V239_LOG.md entry → commit, direct
to main. No "Co-Authored-By: Muse" trailer. Publishing: push to
origin + coverage Pages refresh is authorized (Avinash, 2026-12-02);
the slm.aag1091.com public-log clone is NOT touched in this tranche.
Hugging Face publishing still waits.

## 5. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson library
  → PM-only. The same absence holds for the modules/classes
  documented in v61/v65/v72/v76/v78/v80/v84/v86/v88/v90/v92/v93
  and the 13 NO-GO VirtualPortGroup classes of the v236 probe
  (the two ip ones via NO_GO in v238).
  Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **PCS_PARENT_MUST** (v235): Port-channel-subinterface ground
  stays blocked under the chain-only method, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 6. After v239

With v239 the VirtualPortGroup/ip subtree has full
IV/SR/TE/RS depth over the v236 probe map (RS over all 18 range
leaves). What remains: the deferred VirtualPortGroup protocol
subtree ipv6 (3 GO classes), the other
remaining non-reserved single-level interface list types (ucse,
Serial, vmi, LISP, Multilink, Vif, overlay and smaller types),
cross-family compositions, or a planned companion-state
methodology extension for the Port-channel-subinterface ground.
This tranche launches NO training; v239 records land
in later snapshots.
