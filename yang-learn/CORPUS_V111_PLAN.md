# Corpus v111 plan — DEPTH tranche 108 (RS, ip-under-TenGigabitEthernet profiles)

Status: written 2026-12-06 BEFORE any v111 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v110 supplied IV/SR/TE depth over
the 35 ip-under-TenGigabitEthernet GO classes deferred in v104 and
explicitly deferred RS to this tranche (the v106→v107 / v108→v109
pattern). This tranche supplies that RS: hand-authored deployment
profiles embedded in the prompt, each rule a simple declarative
predicate over one v110-ground range leaf, 15 questions per rule,
verdicts computed by the predicate in the generator and re-evaluated
independently by fresh checker code that parses the rule text and the
tested value back out of the prompt. RS records carry
`validation: {tool: none}` — no yangson arbitration applies to profile
rules (v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44/v46/v48/v50/v54/
v56/v58/v60/v62/v64/v66/v68/v70/v73/v75/v77/v79/v81/v83/v85/v87/v89/
v91/v94/v96/v99/v101/v103/v105/v107/v109 precedent); the base schema
facts (ranges) come from pyang only, via `gen_corpus_v4.wide_facts` /
the v110 generator's `classes()` table, and every rule's source path
is a real constrained fact in that supply (re-verified 2026-12-06,
§1 — all chosen paths present, ranges identical to the v101 §1
GigabitEthernet values, every class must/when-free by the v110 class
filter). Supply note: the v110 GO set carries **35 range classes**
(0 enumerations), so RS targets range classes only (numeric
predicates only, the v38/v40/v75/v81/v85/v87/v89/v94/v96/v99/v101
convention). The standard 6-profile × 4-rule train shape is filled
with **24 leaf-disjoint train rules** (24 distinct leaves, no leaf
reused anywhere in train, chosen from the 35; the remaining 11 range
leaves keep their v110 IV/SR/TE depth only in this tranche). Holdout
profiles re-predicate train leaves with different predicates,
thresholds and question values (the v23 precedent), so holdout
prompts are disjoint from train prompts by construction as well as
by the zero-overlap gate. No Codex gate. Corpus v1–v110 files are
FROZEN. All v111 work lands as new files: `gen_corpus_v111.py`,
`corpus/parts_v111/`, `corpus/train_v111_additions.jsonl`,
`corpus/dev_v111_additions.jsonl`, `corpus/holdout_v111.jsonl`,
`corpus/BUILD_V111_LOG.md`, `corpus/manifest_v111_addendum.json`,
`verify_v111_rs.py`, `verify_v111_holdout.py`,
`verify_v111_common.py`.

Baseline (verified 2026-12-06 by line count / manifest accounting):
corpus total **124,628 train**, dev (incl. base) 6,218, holdouts
total 16,807. Coverage after v110 (strict, v3_coverage.py):
**75,118 raw / 39,775 normalized** of 154,052 / 68,248 eligible
(goal 77,026 raw = 50%; 75,118 = 97.5% of the goal). This is a
DEPTH tranche over leaves already evidenced in v110, so coverage
is expected to stay flat — the gain is RS depth, reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-06)

All 35 range classes of the v110 `classes()` table (derived
2026-12-06 with the repo venv python: exactly 35 classes, 35
range / 0 enumeration — matching the v110 plan §1 probe counts;
every path present in transparent form, type/range identical to
the v101 GigabitEthernet values after list-type normalization,
`must=[]` / `when=[]` on every leaf by the v110 class filter).
The 24 train rule leaves:

IGMP helper / mroute (P359 train):

- `/native/interface/TenGigabitEthernet/ip/igmp/helper-address/udl/CEM-ACR` — 0..255
- `/native/interface/TenGigabitEthernet/ip/igmp/helper-address/udl/Loopback` — 0..2147483647
- `/native/interface/TenGigabitEthernet/ip/igmp/mroute-proxy/CEM-ACR` — 0..255
- `/native/interface/TenGigabitEthernet/ip/igmp/mroute-proxy/Loopback` — 0..2147483647

IGMP query timing (P360 train):

- `/native/interface/TenGigabitEthernet/ip/igmp/last-member-query-count` — 1..7
- `/native/interface/TenGigabitEthernet/ip/igmp/last-member-query-interval` — 100..25500
- `/native/interface/TenGigabitEthernet/ip/igmp/querier-timeout` — 60..300
- `/native/interface/TenGigabitEthernet/ip/igmp/query-interval` — 1..18000

IGMP limits (P361 train):

- `/native/interface/TenGigabitEthernet/ip/igmp/limit-container/limit` — 1..64000
- `/native/interface/TenGigabitEthernet/ip/igmp/proxy-report-interval` — 1..18000
- `/native/interface/TenGigabitEthernet/ip/igmp/query-max-response-time` — 1..25
- `/native/interface/TenGigabitEthernet/ip/igmp/robustness-variable` — 1..7

OSPF basic (P362 train):

- `/native/interface/TenGigabitEthernet/ip/router-ospf/ospf/authentication-key/auth-type` — 0..7
- `/native/interface/TenGigabitEthernet/ip/router-ospf/ospf/cost` — 1..65535
- `/native/interface/TenGigabitEthernet/ip/router-ospf/ospf/dead-interval` — 1..65535
- `/native/interface/TenGigabitEthernet/ip/router-ospf/ospf/hello-interval` — 1..65535

OSPF timers / priority (P363 train):

- `/native/interface/TenGigabitEthernet/ip/router-ospf/ospf/priority` — 0..255
- `/native/interface/TenGigabitEthernet/ip/router-ospf/ospf/retransmit-interval` — 1..65535
- `/native/interface/TenGigabitEthernet/ip/router-ospf/ospf/transmit-delay` — 1..65535
- `/native/interface/TenGigabitEthernet/ip/router-ospf/ospf/resync-timeout` — 1..65535

OSPF delay / packet (P364 train):

- `/native/interface/TenGigabitEthernet/ip/router-ospf/ospf/delay/normalize/interval` — 1..16777215
- `/native/interface/TenGigabitEthernet/ip/router-ospf/ospf/delay/normalize/offset` — 0..16777215
- `/native/interface/TenGigabitEthernet/ip/router-ospf/ospf/packet-size` — 576..10000
- `/native/interface/TenGigabitEthernet/ip/router-ospf/ospf/ttl-security/hops` — 1..254

Profiles: P359–P364 train (6 profiles × 4 rules × 15 questions =
360 records), P365/P366 holdout (2 profiles × 4 rules × 15 = 120
records). Profile ids continue the global sequence (…P357/P358
v109 holdout; v110 authored no RS profiles). Every profile targets
four DISTINCT leaves (the v23 P32 collision lesson); no leaf is
reused anywhere in train. All question values lie inside the leaf's
base schema range, so every verdict is decided by the profile
predicate alone (the v101 packet-size multiple-of-8 fix — value
624 in place of the out-of-range 123 — is carried unchanged). The
remaining 11 v110 range leaves (igmp helper-address MFR,
mroute-proxy MFR, tcn count/interval, v3-query-max-response-time,
version, message-digest-key id, md5 auth-type, multi-area cost,
multi-area delay interval/offset) keep their v110 IV/SR/TE depth
only. Rule predicates, thresholds and question values are carried
from v101 unchanged (the ranges are identical); only the interface
list type in the paths and the profile ids change, so no prompt
can collide with a v101 record (gated by the dedupe check against
every earlier file, as always).

## 2. Reservations (holdout first)

Holdout-v111 is generated BEFORE any train part, from profiles
P365/P366 only (plan §1); their profile ids never appear in
train/dev (asserted in-generator). Reserved holdout pools from
earlier tranches (the 20,220 reserved-list interface facts, the
2,300 reserved-hash non-interface facts) stay holdout-only and are
NOT used here — holdout-v111 reservations are the fresh P365/P366
profile material.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v111** — RS from P365/P366 only, split `held_out_v111`,
   zero prompt overlap against every v1–v110 file, gated
   in-generator.
2. **RS ip-TenGig** — profiles P359–P364.
3. **Finalize** — additions assembly, manifest_v111_addendum with
   strict coverage before/after, BUILD_V111_LOG completion, git
   freeze check on v1–v110 files.

Split quota: RS tranches v23–v109 used quota 24 for the 360-record
RS part (realized train 335 / dev 25); carried unchanged.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V111_LOG.md entry → commit, direct
to main. No "Co-Authored-By: Muse" trailer. Publishing: push to
origin + coverage Pages refresh is authorized (Avinash, 2026-12-02);
the slm.aag1091.com public-log clone is NOT touched in this tranche.
Hugging Face publishing still waits.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson library
  → PM-only. The same absence holds for the modules/classes
  documented in v61/v65/v72/v76/v78/v80/v84/v86/v88/v90/v92/v93
  and the 63 NO-GO TenGigabitEthernet classes of the v104 plan §1.
  Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v111

With v111 the ip-under-TenGigabitEthernet subtree has full
IV/SR/TE/RS depth over the v110 probe map (RS over 24 of 35 range
leaves; the remaining 11 range leaves keep IV/SR/TE depth only).
What remains: the last deferred protocol-under-TenGig subtree
(ipv6 under-TenGig — 11 GO classes from the v104 re-probe), the
other interface list types, cross-family compositions tranche 2+,
or the held B1 library extension. Training stays held until
Avinash says run it in chat (the candidate-v98 Tinker run launched
at his word is separate work, observed and left untouched by this
job).
