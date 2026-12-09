# Corpus v169 plan — DEPTH tranche 166 (RS, isis-under-AppGigabitEthernet profiles)

Status: written 2026-12-08 BEFORE any v169 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v168 supplied IV/SR/TE depth over
the 42 isis-under-AppGigabitEthernet GO classes of the v164 probe
and explicitly deferred RS to this tranche (the v166→v167 pattern).
This tranche supplies that RS: hand-authored deployment profiles
embedded in the prompt, each rule a simple declarative predicate over
one v168-ground range leaf, 15 questions per rule, verdicts computed
by the predicate in the generator and re-evaluated independently by
fresh checker code that parses the rule text and the tested value
back out of the prompt. RS records carry `validation: {tool: none}` —
no yangson arbitration applies to profile rules (v23/v25/v27/v29/
v31/v33/v36/v38/v40/v42/v44/v46/v48/v50/v54/v56/v58/v60/v62/v64/v66/
v68/v70/v73/v75/v77/v79/v81/v83/v85/v87/v89/v91/v94/v96/v99/v101/
v103/v105/v107/v109/v111/v113/v115/v117/v119/v121/v123/v125/v127/
v129/v131/v133/v135/v137/v139/v141/v143/v145/v147/v149/v151/v153/v155/v157/v159/v161/v163/v165/v167 precedent); the base schema facts
(ranges) come from pyang only, via `gen_corpus_v4.wide_facts` / the
v168 generator's `classes()` table, and every rule's source path is
a real constrained fact in that supply (re-verified 2026-12-08, §1 —
the v168 derivation: exactly 42 classes, 24 range /
18 enumeration; all 24 chosen paths present, ranges identical to the
v159 §1 values after list-type normalization, every class
must/when-free by the v168 class filter).
Supply note: the v168 GO set carries **24 range classes** (the other
18 GO classes are enumerations, which are NOT RS targets — numeric
predicates only, the v38/v40/v75/v81/v85/v87/v89/v94/v96/v99/v109/v119
convention), so the standard 6-profile × 4-rule train shape is filled
with **24 leaf-disjoint train rules** (24 distinct leaves, no leaf
reused anywhere in train — the supply exactly fills the shape).
Holdout profiles re-predicate train leaves with different predicates,
thresholds and question values (the v23 precedent), so holdout
prompts are disjoint from train prompts by construction as well as
by the zero-overlap gate. No Codex gate. Corpus v1–v168 files are
FROZEN. All v169 work lands as new files:
`gen_corpus_v169.py`, `corpus/parts_v169/`,
`corpus/train_v169_additions.jsonl`,
`corpus/dev_v169_additions.jsonl`, `corpus/holdout_v169.jsonl`,
`corpus/BUILD_V169_LOG.md`, `corpus/manifest_v169_addendum.json`,
`verify_v169_rs.py`, `verify_v169_holdout.py`,
`verify_v169_common.py`. This tranche launches NO
training, spends $0, and publishes nothing to Hugging Face — its
records land in later snapshots.

Baseline (verified 2026-12-08 by line count / manifest accounting):
corpus total **156,769 train**, dev (incl. base) 8,500, holdouts
total 26,203. Coverage after v168 (strict, v3_coverage.py):
**75,147 raw / 39,775 normalized** of 154,052 / 68,248 eligible
(goal 77,026 raw = 50%; 75,147 = 97.5% of the goal).
This is a DEPTH tranche over leaves already evidenced in v168, so
coverage is expected to stay flat — the gain is RS depth, reported
as such.

## 1. Source paths (pyang facts, re-verified 2026-12-08)

All 24 range classes of the v168 `classes()` table (the v168
plan §1 derivation: exactly 42 classes, 24
range / 18 enumeration — matching the v164 probe counts;
every path present in transparent form, type/range identical to
the v159 values after list-type normalization,
`must=[]` / `when=[]` on every leaf by the v168 class filter):

Delay-normalize / hello / priority / psnp (P591 train):

- `/native/interface/AppGigabitEthernet/isis/delay/normalize/interval` — 1..16777215
- `/native/interface/AppGigabitEthernet/isis/delay/normalize/offset` — 1..16777215
- `/native/interface/AppGigabitEthernet/isis/isis-lan/hello-multiplier-lan/hello-multiplier/value` — 3..1000
- `/native/interface/AppGigabitEthernet/isis/remote-psnp-delay/number` — 1..10000

TI-LFA metrics (P592 train):

- `/native/interface/AppGigabitEthernet/isis/fast-reroute/ti-lfa/protection/fast-reroute-tilfa-list/maximum-metric` — 1..4294967295
- `/native/interface/AppGigabitEthernet/isis/fast-reroute/ti-lfa/protection/fast-reroute-tilfa-list/ti-lfa-maximum-metric` — 1..4294967295
- `/native/interface/AppGigabitEthernet/isis/ipv6/fast-reroute/ti-lfa/protection/fast-reroute-tilfa-list/maximum-metric` — 1..4294967295
- `/native/interface/AppGigabitEthernet/isis/ipv6/fast-reroute/ti-lfa/protection/fast-reroute-tilfa-list/ti-lfa-maximum-metric` — 1..4294967295

Tie-break grouping (P593 train):

- `/native/interface/AppGigabitEthernet/isis/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/downstream` — 1..255
- `/native/interface/AppGigabitEthernet/isis/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/linecard-disjoint` — 1..255
- `/native/interface/AppGigabitEthernet/isis/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/lowest-backup-path-metric` — 1..255
- `/native/interface/AppGigabitEthernet/isis/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/node-protecting` — 1..255

Tie-break paths + priority (P594 train):

- `/native/interface/AppGigabitEthernet/isis/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/primary-path` — 1..255
- `/native/interface/AppGigabitEthernet/isis/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/secondary-path` — 1..255
- `/native/interface/AppGigabitEthernet/isis/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/srlg-disjoint` — 1..255
- `/native/interface/AppGigabitEthernet/isis/priority/priority-list/value` — 0..127

IPv6 tie-break grouping (P595 train):

- `/native/interface/AppGigabitEthernet/isis/ipv6/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/downstream` — 1..255
- `/native/interface/AppGigabitEthernet/isis/ipv6/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/linecard-disjoint` — 1..255
- `/native/interface/AppGigabitEthernet/isis/ipv6/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/lowest-backup-path-metric` — 1..255
- `/native/interface/AppGigabitEthernet/isis/ipv6/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/node-protecting` — 1..255

IPv6 tie-break paths + tag (P596 train):

- `/native/interface/AppGigabitEthernet/isis/ipv6/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/primary-path` — 1..255
- `/native/interface/AppGigabitEthernet/isis/ipv6/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/secondary-path` — 1..255
- `/native/interface/AppGigabitEthernet/isis/ipv6/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/srlg-disjoint` — 1..255
- `/native/interface/AppGigabitEthernet/isis/ipv6/tag` — 1..4294967295

Profiles: P591–P596 train (6 profiles × 4 rules × 15 questions =
360 records), P597/P598 holdout (2 profiles × 4 rules × 15 = 120
records). Profile ids continue the global sequence (…P589/P590
v167 holdout; v168 authored no RS profiles). Every profile targets
four DISTINCT leaves (the v23 P32 collision lesson); no leaf is
reused anywhere in train. All question values lie inside the leaf's
base schema range, so every verdict is decided by the profile
predicate alone. The 18 v168 enumeration classes keep their v168
IV/SR/TE depth only. Rule predicates, thresholds and question values
are carried from v159 unchanged (the ranges are identical); only the
interface list type in the paths and the profile ids change, so no
prompt can collide with a v159 record (gated by the dedupe check
against every earlier file, as always).

## 2. Reservations (holdout first)

Holdout-v169 is generated BEFORE any train part, from profiles
P597/P598 only (plan §1); their profile ids never appear in
train/dev (asserted in-generator). Reserved holdout pools from
earlier tranches (the 20,220 reserved-list interface facts, the
2,300 reserved-hash non-interface facts) stay holdout-only and are
NOT used here — holdout-v169 reservations are the fresh P597/P598
profile material.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v169** — RS from P597/P598 only, split `held_out_v169`,
   zero prompt overlap against every v1–v168 file, gated
   in-generator.
2. **RS isis-AppGigabitEthernet** — profiles P591–P596 (part `rs_ageisis`).
3. **Finalize** — additions assembly, manifest_v169_addendum with
   strict coverage before/after, BUILD_V169_LOG completion, git
   freeze check on v1–v168 files.

Split quota: RS tranches v23–v167 used quota 24 for the 360-record
RS part (realized train 335 / dev 25); carried unchanged.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V169_LOG.md entry → commit, direct
to main. No "Co-Authored-By: Muse" trailer. Publishing: push to
origin + coverage Pages refresh is authorized (Avinash, 2026-12-02);
the slm.aag1091.com public-log clone is NOT touched in this tranche.
Hugging Face publishing still waits.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson library
  → PM-only. The same absence holds for the modules/classes
  documented in v61/v65/v72/v76/v78/v80/v84/v86/v88/v90/v92/v93/v104
  and the 63 NO-GO AppGigabitEthernet classes of the v164 plan §1.
  Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v169

With v169 the isis-under-AppGigabitEthernet subtree has full
IV/SR/TE/RS depth over the v164 probe map (RS over all 24 range
leaves; the 18 enumeration classes keep IV/SR/TE depth only). What
remains: the remaining deferred protocol-under-AppGigabitEthernet
subtrees (ip, then ipv6), the other interface list types,
cross-family compositions tranche 2+, or the held B1 library
extension. This tranche launches NO training; v169 records land
in later snapshots.
