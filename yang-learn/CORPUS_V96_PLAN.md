# Corpus v96 plan — DEPTH tranche 94 (RS, ospfv3-under-GigabitEthernet profiles)

Status: written 2026-12-05 BEFORE any v96 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v95 supplied IV/SR/TE depth over
the 103 ospfv3-under-GigabitEthernet GO classes deferred in v93 and
explicitly deferred RS to this tranche (the v93→v94 pattern). This
tranche supplies that RS: hand-authored deployment profiles embedded
in the prompt, each rule a simple declarative predicate over one
v95-ground range leaf, 15 questions per rule, verdicts computed by
the predicate in the generator and re-evaluated independently by
fresh checker code that parses the rule text and the tested value
back out of the prompt. RS records carry `validation: {tool: none}` —
no yangson arbitration applies to profile rules (v23/v25/v27/v29/
v31/v33/v36/v38/v40/v42/v44/v46/v48/v50/v54/v56/v58/v60/v62/v64/
v66/v68/v70/v73/v75/v77/v79/v81/v83/v85/v87/v89/v91/v94 precedent);
the base schema facts (ranges) come from pyang only, via
`gen_corpus_v4.wide_facts` / the v95 generator's `classes()` table,
and every rule's source path is a real constrained fact in that
supply (re-verified 2026-12-05, §1 — all chosen paths present,
ranges identical to the v95 §1 yangson-probed values, every class
must/when-free by the v95 class filter). Supply note: the v95 GO
set carries **99 range classes** (the other 4 GO classes are
single-member enumerations, which are NOT RS targets — numeric
predicates only, the v38/v40/v75/v81/v85/v87/v89/v94 convention),
so the standard 6-profile × 4-rule train shape is filled with
**24 leaf-disjoint train rules** (24 distinct leaves, no leaf
reused anywhere in train). Holdout profiles re-predicate train
leaves with different predicates, thresholds and question values
(the v23 precedent), so holdout prompts are disjoint from train
prompts by construction as well as by the zero-overlap gate.
No Codex gate. Corpus v1–v95 files are FROZEN. All v96 work lands
as new files: `gen_corpus_v96.py`, `corpus/parts_v96/`,
`corpus/train_v96_additions.jsonl`, `corpus/dev_v96_additions.jsonl`,
`corpus/holdout_v96.jsonl`, `corpus/BUILD_V96_LOG.md`,
`corpus/manifest_v96_addendum.json`, `verify_v96_rs.py`,
`verify_v96_holdout.py`, `verify_v96_common.py`.

Baseline (verified 2026-12-05 by line count): corpus total
**117,161 train**, dev (incl. base) 5,624, holdouts total 14,585.
Coverage after v95 (strict, v3_coverage.py): **75,111 raw /
39,775 normalized** of 154,052 / 68,248 eligible (goal 77,026 raw
= 50%; 75,111 = 97.5% of the goal). This is a DEPTH tranche over
leaves already evidenced in v95, so coverage is expected to stay
flat — the gain is RS depth, reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-05)

All 24 train rule leaves were re-checked in the v95 `classes()`
table (which derives exactly the v95 §1 GO set from the wide pyang
supply): every path present (transparent form), type/range identical
to the v95 §1 yangson-probed values, `must=[]` / `when=[]` on every
leaf by the v95 class filter (range/enumeration, no must/when, no
union):

Cost-config (4 range classes used):

- `/native/interface/GigabitEthernet/ospfv3/cost-config/dynamic/default` — 0..65535
- `/native/interface/GigabitEthernet/ospfv3/cost-config/dynamic/hysteresis/percent` — 1..100
- `/native/interface/GigabitEthernet/ospfv3/cost-config/value` — 1..65535
- `/native/interface/GigabitEthernet/ospfv3/cost/value` — 1..65535

Timers / priority (4 range classes used):

- `/native/interface/GigabitEthernet/ospfv3/dead-interval` — 1..65535
- `/native/interface/GigabitEthernet/ospfv3/hello-interval` — 1..65535
- `/native/interface/GigabitEthernet/ospfv3/priority` — 0..255
- `/native/interface/GigabitEthernet/ospfv3/retransmit-interval` — 1..65535

Process cost (4 range classes used):

- `/native/interface/GigabitEthernet/ospfv3/process-id/cost-config/dynamic/hysteresis/threshold` — 0..65535
- `/native/interface/GigabitEthernet/ospfv3/process-id/cost-config/value` — 1..65535
- `/native/interface/GigabitEthernet/ospfv3/process-id/cost/dynamic/weight/latency/value` — 0..100
- `/native/interface/GigabitEthernet/ospfv3/process-id/dead-interval` — 1..65535

IPv4 process (4 range classes used):

- `/native/interface/GigabitEthernet/ospfv3/process-id/ipv4/cost/value` — 1..65535
- `/native/interface/GigabitEthernet/ospfv3/process-id/ipv4/hello-interval` — 1..65535
- `/native/interface/GigabitEthernet/ospfv3/process-id/ipv4/packet-size` — 576..10000
- `/native/interface/GigabitEthernet/ospfv3/process-id/ipv4/priority` — 0..255

IPv6 process (4 range classes used):

- `/native/interface/GigabitEthernet/ospfv3/process-id/ipv6/cost-config/dynamic/default` — 0..65535
- `/native/interface/GigabitEthernet/ospfv3/process-id/ipv6/multi-area/cost` — 1..65535
- `/native/interface/GigabitEthernet/ospfv3/process-id/ipv6/packet-size` — 576..10000
- `/native/interface/GigabitEthernet/ospfv3/process-id/ipv6/transmit-delay` — 1..65535

Process manet / packet (4 range classes used):

- `/native/interface/GigabitEthernet/ospfv3/process-id/manet/peering/link-metrics-config/link-metrics-value` — 0..65535
- `/native/interface/GigabitEthernet/ospfv3/process-id/multi-area/cost` — 1..65535
- `/native/interface/GigabitEthernet/ospfv3/process-id/packet-size` — 576..10000
- `/native/interface/GigabitEthernet/ospfv3/process-id/priority` — 0..255

Profiles: P303–P308 train (6 profiles × 4 rules × 15 questions =
360 records), P309/P310 holdout (2 profiles × 4 rules × 15 = 120
records). Every profile targets four DISTINCT leaves (the v23 P32
collision lesson); no leaf is reused anywhere in train. All question
values lie inside the leaf's base schema range, so every verdict is
decided by the profile predicate alone. The remaining 75 v95 range
classes and all enumeration classes keep their v95 IV/SR/TE depth
only.

## 2. Reservations (holdout first)

Holdout-v96 is generated BEFORE any train part, from profiles
P309/P310 only (plan §1); their profile ids never appear in
train/dev (asserted in-generator). Reserved holdout pools from
earlier tranches (the 20,220 reserved-list interface facts, the
2,300 reserved-hash non-interface facts) stay holdout-only and are
NOT used here — holdout-v96 reservations are the fresh P309/P310
profile material.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v96** — RS from P309/P310 only, split `held_out_v96`,
   zero prompt overlap against every v1–v95 file, gated
   in-generator.
2. **RS ospfv3** — profiles P303–P308.
3. **Finalize** — additions assembly, manifest_v96_addendum with
   strict coverage before/after, BUILD_V96_LOG completion, git
   freeze check on v1–v95 files.

Split quota: RS tranches v23–v94 used quota 24 for the 360-record
RS part (realized train 335 / dev 25); carried unchanged.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V96_LOG.md entry → commit, direct
to main. No "Co-Authored-By: Muse" trailer. Publishing: push to
origin + coverage Pages refresh is authorized (Avinash, 2026-12-02);
the slm.aag1091.com public-log clone is NOT touched in this tranche.
Hugging Face publishing still waits.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson library
  → PM-only. The same absence holds for the modules/classes
  documented in v61/v65/v72/v76/v78/v80/v84/v86/v88/v90/v92, the
  64 NO-GO GigabitEthernet classes of the v93 plan §1, and the four
  ospfv3 multi-area-id-cost classes' leaf-omitted SR/TE states
  (v95). Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v96

With v96 the ospfv3-under-GigabitEthernet subtree has full
IV/SR/TE/RS depth over the v95 probe map (RS over 24 of the 99
range leaves; the remaining 75 range leaves and the enumeration
classes keep IV/SR/TE depth only). What remains: the remaining
deferred protocol-under-Gi subtrees (isis, then ip/ipv6 under-Gi),
the other interface list types, cross-family compositions, or the
held B1 library extension. Training stays held until Avinash says
run it; the future run's base model is NOT Qwen (US model,
"Thinking Systems Inkling 2 Mini", name as he stated it). (The
full-corpus Tinker run completed 2026-12-05 at Avinash's direct
word in chat is separate work, observed and left untouched by
this job; this tranche does no training, $0 spend.)
