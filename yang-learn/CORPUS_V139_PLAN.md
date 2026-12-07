# Corpus v139 plan — DEPTH tranche 136 (RS, isis-under-TwoHundredGigE profiles)

Status: written 2026-12-07 BEFORE any v139 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v138 supplied IV/SR/TE depth over
the 42 isis-under-TwoHundredGigE GO classes of the v134 probe
and explicitly deferred RS to this tranche (the v136→v137 pattern).
This tranche supplies that RS: hand-authored deployment profiles
embedded in the prompt, each rule a simple declarative predicate over
one v138-ground range leaf, 15 questions per rule, verdicts computed
by the predicate in the generator and re-evaluated independently by
fresh checker code that parses the rule text and the tested value
back out of the prompt. RS records carry `validation: {tool: none}` —
no yangson arbitration applies to profile rules (v23/v25/v27/v29/
v31/v33/v36/v38/v40/v42/v44/v46/v48/v50/v54/v56/v58/v60/v62/v64/v66/
v68/v70/v73/v75/v77/v79/v81/v83/v85/v87/v89/v91/v94/v96/v99/v101/
v103/v105/v107/v109/v111/v113/v115/v117/v119/v121/v123/v125/v127/
v129/v131/v133/v135/v137 precedent); the base schema facts
(ranges) come from pyang only, via `gen_corpus_v4.wide_facts` / the
v138 generator's `classes()` table, and every rule's source path is
a real constrained fact in that supply (re-verified 2026-12-07, §1 —
the v138 derivation re-run this run: exactly 42 classes, 24 range /
18 enumeration; all 24 chosen paths present, ranges identical to the
v129 §1 values after list-type normalization, every class
must/when-free by the v138 class filter).
Supply note: the v138 GO set carries **24 range classes** (the other
18 GO classes are enumerations, which are NOT RS targets — numeric
predicates only, the v38/v40/v75/v81/v85/v87/v89/v94/v96/v99/v109/v119
convention), so the standard 6-profile × 4-rule train shape is filled
with **24 leaf-disjoint train rules** (24 distinct leaves, no leaf
reused anywhere in train — the supply exactly fills the shape).
Holdout profiles re-predicate train leaves with different predicates,
thresholds and question values (the v23 precedent), so holdout
prompts are disjoint from train prompts by construction as well as
by the zero-overlap gate. No Codex gate. Corpus v1–v138 files are
FROZEN. All v139 work lands as new files:
`gen_corpus_v139.py`, `corpus/parts_v139/`,
`corpus/train_v139_additions.jsonl`,
`corpus/dev_v139_additions.jsonl`, `corpus/holdout_v139.jsonl`,
`corpus/BUILD_V139_LOG.md`, `corpus/manifest_v139_addendum.json`,
`verify_v139_rs.py`, `verify_v139_holdout.py`,
`verify_v139_common.py`.

Baseline (verified 2026-12-07 by line count / manifest accounting):
corpus total **140,276 train**, dev (incl. base) 7,320, holdouts
total 21,379. Coverage after v138 (strict, v3_coverage.py):
**75,134 raw / 39,775 normalized** of 154,052 / 68,248 eligible
(goal 77,026 raw = 50%; 75,134 = 97.5% of the goal).
This is a DEPTH tranche over leaves already evidenced in v138, so
coverage is expected to stay flat — the gain is RS depth, reported
as such.

## 1. Source paths (pyang facts, re-verified 2026-12-07)

All 24 range classes of the v138 `classes()` table (derived
2026-12-07 with the repo venv python: exactly 42 classes, 24
range / 18 enumeration — matching the v138 plan §1 probe counts;
every path present in transparent form, type/range identical to
the v129 FiftyGigabitEthernet values after list-type normalization,
`must=[]` / `when=[]` on every leaf by the v138 class filter):

Delay-normalize / hello / priority / psnp (P471 train):

- `/native/interface/TwoHundredGigE/isis/delay/normalize/interval` — 1..16777215
- `/native/interface/TwoHundredGigE/isis/delay/normalize/offset` — 1..16777215
- `/native/interface/TwoHundredGigE/isis/isis-lan/hello-multiplier-lan/hello-multiplier/value` — 3..1000
- `/native/interface/TwoHundredGigE/isis/remote-psnp-delay/number` — 1..10000

TI-LFA metrics (P472 train):

- `/native/interface/TwoHundredGigE/isis/fast-reroute/ti-lfa/protection/fast-reroute-tilfa-list/maximum-metric` — 1..4294967295
- `/native/interface/TwoHundredGigE/isis/fast-reroute/ti-lfa/protection/fast-reroute-tilfa-list/ti-lfa-maximum-metric` — 1..4294967295
- `/native/interface/TwoHundredGigE/isis/ipv6/fast-reroute/ti-lfa/protection/fast-reroute-tilfa-list/maximum-metric` — 1..4294967295
- `/native/interface/TwoHundredGigE/isis/ipv6/fast-reroute/ti-lfa/protection/fast-reroute-tilfa-list/ti-lfa-maximum-metric` — 1..4294967295

Tie-break grouping (P473 train):

- `/native/interface/TwoHundredGigE/isis/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/downstream` — 1..255
- `/native/interface/TwoHundredGigE/isis/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/linecard-disjoint` — 1..255
- `/native/interface/TwoHundredGigE/isis/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/lowest-backup-path-metric` — 1..255
- `/native/interface/TwoHundredGigE/isis/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/node-protecting` — 1..255

Tie-break paths + priority (P474 train):

- `/native/interface/TwoHundredGigE/isis/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/primary-path` — 1..255
- `/native/interface/TwoHundredGigE/isis/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/secondary-path` — 1..255
- `/native/interface/TwoHundredGigE/isis/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/srlg-disjoint` — 1..255
- `/native/interface/TwoHundredGigE/isis/priority/priority-list/value` — 0..127

IPv6 tie-break grouping (P475 train):

- `/native/interface/TwoHundredGigE/isis/ipv6/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/downstream` — 1..255
- `/native/interface/TwoHundredGigE/isis/ipv6/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/linecard-disjoint` — 1..255
- `/native/interface/TwoHundredGigE/isis/ipv6/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/lowest-backup-path-metric` — 1..255
- `/native/interface/TwoHundredGigE/isis/ipv6/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/node-protecting` — 1..255

IPv6 tie-break paths + tag (P476 train):

- `/native/interface/TwoHundredGigE/isis/ipv6/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/primary-path` — 1..255
- `/native/interface/TwoHundredGigE/isis/ipv6/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/secondary-path` — 1..255
- `/native/interface/TwoHundredGigE/isis/ipv6/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/srlg-disjoint` — 1..255
- `/native/interface/TwoHundredGigE/isis/ipv6/tag` — 1..4294967295

Profiles: P471–P476 train (6 profiles × 4 rules × 15 questions =
360 records), P477/P478 holdout (2 profiles × 4 rules × 15 = 120
records). Profile ids continue the global sequence (…P469/P470
v137 holdout; v138 authored no RS profiles). Every profile targets
four DISTINCT leaves (the v23 P32 collision lesson); no leaf is
reused anywhere in train. All question values lie inside the leaf's
base schema range, so every verdict is decided by the profile
predicate alone. The 18 v138 enumeration classes keep their v138
IV/SR/TE depth only. Rule predicates, thresholds and question values
are carried from v129 unchanged (the ranges are identical); only the
interface list type in the paths and the profile ids change, so no
prompt can collide with a v129 record (gated by the dedupe check
against every earlier file, as always).

## 2. Reservations (holdout first)

Holdout-v139 is generated BEFORE any train part, from profiles
P477/P478 only (plan §1); their profile ids never appear in
train/dev (asserted in-generator). Reserved holdout pools from
earlier tranches (the 20,220 reserved-list interface facts, the
2,300 reserved-hash non-interface facts) stay holdout-only and are
NOT used here — holdout-v139 reservations are the fresh P477/P478
profile material.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v139** — RS from P477/P478 only, split `held_out_v139`,
   zero prompt overlap against every v1–v138 file, gated
   in-generator.
2. **RS isis-TwoHundredGigE** — profiles P471–P476 (part `rs_200isis`).
3. **Finalize** — additions assembly, manifest_v139_addendum with
   strict coverage before/after, BUILD_V139_LOG completion, git
   freeze check on v1–v138 files.

Split quota: RS tranches v23–v137 used quota 24 for the 360-record
RS part (realized train 335 / dev 25); carried unchanged.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V139_LOG.md entry → commit, direct
to main. No "Co-Authored-By: Muse" trailer. Publishing: push to
origin + coverage Pages refresh is authorized (Avinash, 2026-12-02);
the slm.aag1091.com public-log clone is NOT touched in this tranche.
Hugging Face publishing still waits.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson library
  → PM-only. The same absence holds for the modules/classes
  documented in v61/v65/v72/v76/v78/v80/v84/v86/v88/v90/v92/v93/v104
  and the 61 NO-GO TwoHundredGigE classes of the v134 plan §1.
  Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v139

With v139 the isis-under-TwoHundredGigE subtree has full
IV/SR/TE/RS depth over the v134 probe map (RS over all 24 range
leaves; the 18 enumeration classes keep IV/SR/TE depth only). What
remains: the remaining deferred protocol-under-TwoHundredGigE
subtrees (ip, then ipv6), the other interface list types,
cross-family compositions tranche 2+, or the held B1 library
extension. Training stays held until Avinash says run it in chat.
