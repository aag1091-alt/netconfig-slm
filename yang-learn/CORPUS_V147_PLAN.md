# Corpus v147 plan — DEPTH tranche 144 (RS, ospfv3-under-FourHundredGigE profiles)

Status: written 2026-12-07 BEFORE any v147 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v146 supplied IV/SR/TE depth over
the 103 ospfv3-under-FourHundredGigE GO classes of the v144 probe
and explicitly deferred RS to this tranche (the v144→v145 pattern).
This tranche supplies that RS: hand-authored deployment profiles
embedded in the prompt, each rule a simple declarative predicate over
one v146-ground range leaf, 15 questions per rule, verdicts computed
by the predicate in the generator and re-evaluated independently by
fresh checker code that parses the rule text and the tested value
back out of the prompt. RS records carry `validation: {tool: none}` —
no yangson arbitration applies to profile rules (v23/v25/v27/v29/
v31/v33/v36/v38/v40/v42/v44/v46/v48/v50/v54/v56/v58/v60/v62/v64/v66/
v68/v70/v73/v75/v77/v79/v81/v83/v85/v87/v89/v91/v94/v96/v99/v101/
v103/v105/v107/v109/v111/v113/v115/v117/v119/v121/v123/v125/v127/
v129/v131/v133/v135/v137/v139/v141/v143/v145 precedent); the base
schema facts (ranges) come from pyang only, via
`gen_corpus_v4.wide_facts` / the v146 generator's `classes()` table,
and every rule's source path is a real constrained fact in that
supply (re-verified 2026-12-07, §1 — the v146 derivation re-run this
run: exactly 103 classes, 99 range / 4 enumeration; all 24 chosen
paths present, ranges identical to the v137 §1 values after
list-type normalization, every class must/when-free by the v146
class filter). Supply note: the v146 GO set carries **99 range
classes** (the other 4 GO classes are enumerations, which are NOT
RS targets — numeric predicates only, the v38/v40/v75/v81/v85/v87/
v89/v94/v96 convention), so the standard 6-profile × 4-rule train
shape is filled with **24 leaf-disjoint train rules** (24 distinct
leaves, no leaf reused anywhere in train). Holdout profiles
re-predicate train leaves with different predicates, thresholds and
question values (the v23 precedent), so holdout prompts are disjoint
from train prompts by construction as well as by the zero-overlap
gate. No Codex gate. Corpus v1–v146 files are FROZEN. All v147 work
lands as new files: `gen_corpus_v147.py`, `corpus/parts_v147/`,
`corpus/train_v147_additions.jsonl`,
`corpus/dev_v147_additions.jsonl`, `corpus/holdout_v147.jsonl`,
`corpus/BUILD_V147_LOG.md`, `corpus/manifest_v147_addendum.json`,
`verify_v147_rs.py`, `verify_v147_holdout.py`,
`verify_v147_common.py`. The full-corpus training run on the
corrected v143 snapshot was launched at Avinash's word on
2026-12-07 and proceeds separately; this tranche launches NO
training, spends $0, and publishes nothing to Hugging Face — its
records land in later snapshots.

Baseline (verified 2026-12-07 by line count / manifest accounting):
corpus total **145,001 train**, dev (incl. base) 7,636, holdouts
total 22,733. Coverage after v146 (strict, v3_coverage.py):
**75,134 raw / 39,775 normalized** of 154,052 / 68,248 eligible
(goal 77,026 raw = 50%; 75,134 = 97.5% of the goal). This is a
DEPTH tranche over leaves already evidenced in v146, so coverage
is expected to stay flat — the gain is RS depth, reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-07)

All 24 train rule leaves were re-checked in the v146 `classes()`
table (derived 2026-12-07 with the repo venv python: exactly 103
classes, 99 range / 4 enumeration — matching the v146 plan §1
counts; every path present in transparent form, type/range
identical to the v137 values after list-type normalization,
`must=[]` / `when=[]` on every leaf by the v146 class filter). The
24 leaves are the v137 ospfv3-under-TwoHundredGigE set with
TwoHundredGigE → FourHundredGigE:

Cost-config (4 range classes used):

- `/native/interface/FourHundredGigE/ospfv3/cost-config/dynamic/default` — 0..65535
- `/native/interface/FourHundredGigE/ospfv3/cost-config/dynamic/hysteresis/percent` — 1..100
- `/native/interface/FourHundredGigE/ospfv3/cost-config/value` — 1..65535
- `/native/interface/FourHundredGigE/ospfv3/cost/value` — 1..65535

Timers / priority (4 range classes used):

- `/native/interface/FourHundredGigE/ospfv3/dead-interval` — 1..65535
- `/native/interface/FourHundredGigE/ospfv3/hello-interval` — 1..65535
- `/native/interface/FourHundredGigE/ospfv3/priority` — 0..255
- `/native/interface/FourHundredGigE/ospfv3/retransmit-interval` — 1..65535

Process cost (4 range classes used):

- `/native/interface/FourHundredGigE/ospfv3/process-id/cost-config/dynamic/hysteresis/threshold` — 0..65535
- `/native/interface/FourHundredGigE/ospfv3/process-id/cost-config/value` — 1..65535
- `/native/interface/FourHundredGigE/ospfv3/process-id/cost/dynamic/weight/latency/value` — 0..100
- `/native/interface/FourHundredGigE/ospfv3/process-id/dead-interval` — 1..65535

IPv4 process (4 range classes used):

- `/native/interface/FourHundredGigE/ospfv3/process-id/ipv4/cost/value` — 1..65535
- `/native/interface/FourHundredGigE/ospfv3/process-id/ipv4/hello-interval` — 1..65535
- `/native/interface/FourHundredGigE/ospfv3/process-id/ipv4/packet-size` — 576..10000
- `/native/interface/FourHundredGigE/ospfv3/process-id/ipv4/priority` — 0..255

IPv6 process (4 range classes used):

- `/native/interface/FourHundredGigE/ospfv3/process-id/ipv6/cost-config/dynamic/default` — 0..65535
- `/native/interface/FourHundredGigE/ospfv3/process-id/ipv6/multi-area/cost` — 1..65535
- `/native/interface/FourHundredGigE/ospfv3/process-id/ipv6/packet-size` — 576..10000
- `/native/interface/FourHundredGigE/ospfv3/process-id/ipv6/transmit-delay` — 1..65535

Process manet / packet (4 range classes used):

- `/native/interface/FourHundredGigE/ospfv3/process-id/manet/peering/link-metrics-config/link-metrics-value` — 0..65535
- `/native/interface/FourHundredGigE/ospfv3/process-id/multi-area/cost` — 1..65535
- `/native/interface/FourHundredGigE/ospfv3/process-id/packet-size` — 576..10000
- `/native/interface/FourHundredGigE/ospfv3/process-id/priority` — 0..255

Profiles: P503–P508 train (6 profiles × 4 rules × 15 questions =
360 records), P509/P510 holdout (2 profiles × 4 rules × 15 = 120
records). Profile ids continue the global sequence (…P501/P502
v145 holdout; v146 authored no RS profiles). Every profile targets
four DISTINCT leaves (the v23 P32 collision lesson); no leaf is
reused anywhere in train. All question values lie inside the leaf's
base schema range, so every verdict is decided by the profile
predicate alone. The remaining 75 v146 range classes and all
enumeration classes keep their v146 IV/SR/TE depth only. Rule
predicates, thresholds and question values are carried from v137
unchanged (the ranges are identical); only the interface list type
in the paths and the profile ids change, so no prompt can collide
with a v137 record (gated by the dedupe check against every earlier
file, as always).

## 2. Reservations (holdout first)

Holdout-v147 is generated BEFORE any train part, from profiles
P509/P510 only (plan §1); their profile ids never appear in
train/dev (asserted in-generator). Reserved holdout pools from
earlier tranches (the 20,220 reserved-list interface facts, the
2,300 reserved-hash non-interface facts) stay holdout-only and are
NOT used here — holdout-v147 reservations are the fresh P509/P510
profile material.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v147** — RS from P509/P510 only, split `held_out_v147`,
   zero prompt overlap against every v1–v146 file, gated
   in-generator.
2. **RS ospfv3-FourHundredGigE** — profiles P503–P508 (part `rs_400ospf`).
3. **Finalize** — additions assembly, manifest_v147_addendum with
   strict coverage before/after, BUILD_V147_LOG completion, git
   freeze check on v1–v146 files.

Split quota: RS tranches v23–v145 used quota 24 for the 360-record
RS part (realized train 335 / dev 25); carried unchanged.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V147_LOG.md entry → commit, direct
to main. No "Co-Authored-By: Muse" trailer. Publishing: push to
origin + coverage Pages refresh is authorized (Avinash, 2026-12-02);
the slm.aag1091.com public-log clone is NOT touched in this tranche.
Hugging Face publishing still waits.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson library
  → PM-only. The same absence holds for the modules/classes
  documented in v61/v65/v72/v76/v78/v80/v84/v86/v88/v90/v92/v93/v104
  and the 61 NO-GO FourHundredGigE classes of the v144 plan §1,
  and the four ospfv3 multi-area-id-cost classes' leaf-omitted
  SR/TE states (v95/v106/v116/v126/v136/v146). Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v147

With v147 the ospfv3-under-FourHundredGigE subtree has full
IV/SR/TE/RS depth over the v144 probe map (RS over 24 of the 99
range leaves; the remaining 75 range leaves and the enumeration
classes keep IV/SR/TE depth only). What remains: the remaining
deferred protocol-under-FourHundredGigE subtrees (isis, then
ip/ipv6 under FourHundredGigE), the other interface list types,
cross-family compositions tranche 2+, or the held B1 library
extension. No new training is launched by this tranche.
