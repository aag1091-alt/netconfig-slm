# Corpus v193 plan — DEPTH tranche 190 (RS, ip-under-Port-channel profiles)

Status: written 2026-12-09 BEFORE any v193 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v192 supplied IV/SR/TE depth over
the 35 ip-under-Port-channel GO classes of the v186 probe
and explicitly deferred RS to this tranche (the v188→v189 /
v190→v191 pattern). This tranche supplies that RS: hand-authored
deployment profiles embedded in the prompt, each rule a simple
declarative predicate over one v192-ground range leaf, 15 questions
per rule, verdicts computed by the predicate in the generator and
re-evaluated independently by fresh checker code that parses the rule
text and the tested value back out of the prompt. RS records carry
`validation: {tool: none}` — no yangson arbitration applies to profile
rules (v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44/v46/v48/v50/v54/
v56/v58/v60/v62/v64/v66/v68/v70/v73/v75/v77/v79/v81/v83/v85/v87/v89/
v91/v94/v96/v99/v101/v103/v105/v107/v109/v111/v113/v115/v117/v119/
v121/v123/v125/v127/v129/v131/v133/v135/v137/v139/v141/v143/v145/
v147/v149/v151/v153/v155/v157/v159/v161/v163/v165/v167/v169/v171/
v173/v175/v177/v179/v181/v183/v185/v187/v189/v191 precedent); the
base schema facts (ranges) come from pyang only, via
`gen_corpus_v4.wide_facts` / the v192 generator's `classes()` table,
and every rule's source path is a real constrained fact in that
supply (re-verified 2026-12-09, §1 — the v192 derivation re-run this
run: exactly 35 classes, 35 range / 0 enumeration; all 24 chosen
paths present, ranges identical to the v192 §1 values, every class
must/when-free by the v192 class filter; derive_v193.py +
derive_out.txt in hidden_files/v193probe/).
Supply note: the v192 GO set carries **35 range classes** (no
enumerations), so the standard 6-profile × 4-rule train shape is
filled with **24 leaf-disjoint train rules** over **24 of the 35
range leaves** (the v40/v187 pattern: RS over a subset, the rest keep
their IV/SR/TE depth only). The 11 leaves not RS-targeted are the
igmp helper-address udl leaves (3), the igmp mroute-proxy leaves (3),
the router-ospf authentication-key auth-type, the message-digest-key
id, the message-digest-key md5 auth-type, the resync-timeout, and the
ttl-security hops leaf. Holdout profiles re-predicate train leaves
with different predicates, thresholds and question values (the v23
precedent), so holdout prompts are disjoint from train prompts by
construction as well as by the zero-overlap gate. No Codex gate.
Corpus v1–v192 files are FROZEN. All v193 work lands as new files:
`gen_corpus_v193.py`, `corpus/parts_v193/`,
`corpus/train_v193_additions.jsonl`,
`corpus/dev_v193_additions.jsonl`, `corpus/holdout_v193.jsonl`,
`corpus/BUILD_V193_LOG.md`, `corpus/manifest_v193_addendum.json`,
`verify_v193_rs.py`, `verify_v193_holdout.py`,
`verify_v193_common.py`. This tranche launches NO
training, spends $0, and publishes nothing to Hugging Face — its
records land in later snapshots.

Baseline (verified 2026-12-09 by line count / manifest accounting):
corpus total **167,338 train**, dev 9,426, holdouts
total 29,383. Coverage after v192 (strict, v3_coverage.py):
**75,161 raw / 39,775 normalized** of 154,052 / 68,248 eligible
(goal 77,026 raw = 50%; 75,161 = 97.6% of the goal).
This is a DEPTH tranche over leaves already evidenced in v192, so
coverage is expected to stay flat — the gain is RS depth, reported
as such.

## 1. Source paths (pyang facts, re-verified 2026-12-09)

All 24 RS-targeted range classes of the v192 `classes()` table
(the v192 plan §1 derivation: exactly 35 classes, 35
range / 0 enumeration — matching the v186 probe counts;
every path present in transparent form, type/range identical to
the v192 §1 values, `must=[]` / `when=[]` on every leaf by the v192
class filter):

IGMP query (P687 train):

- `/native/interface/Port-channel/ip/igmp/last-member-query-count` — 1..7
- `/native/interface/Port-channel/ip/igmp/last-member-query-interval` — 100..25500
- `/native/interface/Port-channel/ip/igmp/query-interval` — 1..18000
- `/native/interface/Port-channel/ip/igmp/query-max-response-time` — 1..25

IGMP limit / timeout (P688 train):

- `/native/interface/Port-channel/ip/igmp/limit-container/limit` — 1..64000
- `/native/interface/Port-channel/ip/igmp/proxy-report-interval` — 1..18000
- `/native/interface/Port-channel/ip/igmp/querier-timeout` — 60..300
- `/native/interface/Port-channel/ip/igmp/robustness-variable` — 1..7

IGMP TCN / version (P689 train):

- `/native/interface/Port-channel/ip/igmp/tcn/query/count` — 1..10
- `/native/interface/Port-channel/ip/igmp/tcn/query/interval` — 1..255
- `/native/interface/Port-channel/ip/igmp/v3-query-max-response-time` — 1..3175
- `/native/interface/Port-channel/ip/igmp/version` — 1..3

OSPF timers (P690 train):

- `/native/interface/Port-channel/ip/router-ospf/ospf/cost` — 1..65535
- `/native/interface/Port-channel/ip/router-ospf/ospf/dead-interval` — 1..65535
- `/native/interface/Port-channel/ip/router-ospf/ospf/hello-interval` — 1..65535
- `/native/interface/Port-channel/ip/router-ospf/ospf/priority` — 0..255

OSPF delay / packet (P691 train):

- `/native/interface/Port-channel/ip/router-ospf/ospf/delay/normalize/interval` — 1..16777215
- `/native/interface/Port-channel/ip/router-ospf/ospf/delay/normalize/offset` — 0..16777215
- `/native/interface/Port-channel/ip/router-ospf/ospf/packet-size` — 576..10000
- `/native/interface/Port-channel/ip/router-ospf/ospf/retransmit-interval` — 1..65535

OSPF multi-area (P692 train):

- `/native/interface/Port-channel/ip/router-ospf/ospf/multi-area/multi-area-id-cost/cost` — 1..65535
- `/native/interface/Port-channel/ip/router-ospf/ospf/multi-area/multi-area-id-delay/delay/normalize/interval` — 1..16777215
- `/native/interface/Port-channel/ip/router-ospf/ospf/multi-area/multi-area-id-delay/delay/normalize/offset` — 0..16777215
- `/native/interface/Port-channel/ip/router-ospf/ospf/transmit-delay` — 1..65535

Profiles: P687–P692 train (6 profiles × 4 rules × 15 questions =
360 records), P693/P694 holdout (2 profiles × 4 rules × 15 = 120
records). Profile ids continue the global sequence (…P685/P686
v191 holdout; v192 authored no RS profiles — verified by a corpus-
wide profile-id scan this run, highest in use = P686). Every profile
targets four DISTINCT leaves (the v23 P32 collision lesson); no leaf
is reused anywhere in train. All question values lie inside the
leaf's base schema range, so every verdict is decided by the profile
predicate alone.

## 2. Reservations (holdout first)

Holdout-v193 is generated BEFORE any train part, from profiles
P693/P694 only (plan §1); their profile ids never appear in
train/dev (asserted in-generator). Reserved holdout pools from
earlier tranches (the 20,220 reserved-list interface facts, the
2,300 reserved-hash non-interface facts) stay holdout-only and are
NOT used here — holdout-v193 reservations are the fresh P693/P694
profile material.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v193** — RS from P693/P694 only, split `held_out_v193`,
   zero prompt overlap against every v1–v192 file, gated
   in-generator.
2. **RS ip-Port-channel** — profiles P687–P692 (part `rs_portchannelip`).
3. **Finalize** — additions assembly, manifest_v193_addendum with
   strict coverage before/after, BUILD_V193_LOG completion, git
   freeze check on v1–v192 files.

Split quota: RS tranches v23–v191 used quota 24 for the 360-record
RS part (realized train 335 / dev 25); carried unchanged.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V193_LOG.md entry → commit, direct
to main. No "Co-Authored-By: Muse" trailer. Publishing: push to
origin + coverage Pages refresh is authorized (Avinash, 2026-12-02);
the slm.aag1091.com public-log clone is NOT touched in this tranche.
Hugging Face publishing still waits.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson library
  → PM-only. The same absence holds for the modules/classes
  documented in v61/v65/v72/v76/v78/v80/v84/v86/v88/v90/v92/v93/v104
  and the 67 NO-GO Port-channel classes of the v186 plan §1
  (the 7 ip ones excluded at plan time in v192).
  Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v193

With v193 the ip-under-Port-channel subtree has full
IV/SR/TE/RS depth over the v186 probe map (RS over 24 of 35 range
leaves; the other 11 range leaves keep their v192 IV/SR/TE depth
only). What remains: the remaining deferred Port-channel protocol
subtree (ipv6 — 11 GO classes), the other
non-reserved interface list types,
cross-family compositions tranche 2+, or the held B1 library
extension. This tranche launches NO training; v193 records land
in later snapshots.
