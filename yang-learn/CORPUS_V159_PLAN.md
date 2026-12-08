# Corpus v159 plan — DEPTH tranche 156 (RS, isis-under-FastEthernet profiles)

Status: written 2026-12-08 BEFORE any v159 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v158 supplied IV/SR/TE depth over
the 42 isis-under-FastEthernet GO classes of the v154 probe
and explicitly deferred RS to this tranche (the v156→v157 pattern).
This tranche supplies that RS: hand-authored deployment profiles
embedded in the prompt, each rule a simple declarative predicate over
one v158-ground range leaf, 15 questions per rule, verdicts computed
by the predicate in the generator and re-evaluated independently by
fresh checker code that parses the rule text and the tested value
back out of the prompt. RS records carry `validation: {tool: none}` —
no yangson arbitration applies to profile rules (v23/v25/v27/v29/
v31/v33/v36/v38/v40/v42/v44/v46/v48/v50/v54/v56/v58/v60/v62/v64/v66/
v68/v70/v73/v75/v77/v79/v81/v83/v85/v87/v89/v91/v94/v96/v99/v101/
v103/v105/v107/v109/v111/v113/v115/v117/v119/v121/v123/v125/v127/
v129/v131/v133/v135/v137/v139/v141/v143/v145/v147/v149/v151/v153/v155/v157 precedent); the base schema facts
(ranges) come from pyang only, via `gen_corpus_v4.wide_facts` / the
v158 generator's `classes()` table, and every rule's source path is
a real constrained fact in that supply (re-verified 2026-12-08, §1 —
the v158 derivation re-run this run: exactly 42 classes, 24 range /
18 enumeration; all 24 chosen paths present, ranges identical to the
v149 §1 values after list-type normalization, every class
must/when-free by the v158 class filter).
Supply note: the v158 GO set carries **24 range classes** (the other
18 GO classes are enumerations, which are NOT RS targets — numeric
predicates only, the v38/v40/v75/v81/v85/v87/v89/v94/v96/v99/v109/v119
convention), so the standard 6-profile × 4-rule train shape is filled
with **24 leaf-disjoint train rules** (24 distinct leaves, no leaf
reused anywhere in train — the supply exactly fills the shape).
Holdout profiles re-predicate train leaves with different predicates,
thresholds and question values (the v23 precedent), so holdout
prompts are disjoint from train prompts by construction as well as
by the zero-overlap gate. No Codex gate. Corpus v1–v158 files are
FROZEN. All v159 work lands as new files:
`gen_corpus_v159.py`, `corpus/parts_v159/`,
`corpus/train_v159_additions.jsonl`,
`corpus/dev_v159_additions.jsonl`, `corpus/holdout_v159.jsonl`,
`corpus/BUILD_V159_LOG.md`, `corpus/manifest_v159_addendum.json`,
`verify_v159_rs.py`, `verify_v159_holdout.py`,
`verify_v159_common.py`. The full-corpus training run on the
corrected v143 snapshot was launched at Avinash's word on
2026-12-07 and proceeds separately; this tranche launches NO
training, spends $0, and publishes nothing to Hugging Face — its
records land in later snapshots.

Baseline (verified 2026-12-08 by line count / manifest accounting):
corpus total **151,268 train**, dev (incl. base) 8,110, holdouts
total 24,595. Coverage after v158 (strict, v3_coverage.py):
**75,136 raw / 39,775 normalized** of 154,052 / 68,248 eligible
(goal 77,026 raw = 50%; 75,136 = 97.5% of the goal).
This is a DEPTH tranche over leaves already evidenced in v158, so
coverage is expected to stay flat — the gain is RS depth, reported
as such.

## 1. Source paths (pyang facts, re-verified 2026-12-08)

All 24 range classes of the v158 `classes()` table (derived
2026-12-08 with the repo venv python: exactly 42 classes, 24
range / 18 enumeration — matching the v154 probe counts;
every path present in transparent form, type/range identical to
the v149 values after list-type normalization,
`must=[]` / `when=[]` on every leaf by the v158 class filter):

Delay-normalize / hello / priority / psnp (P551 train):

- `/native/interface/FastEthernet/isis/delay/normalize/interval` — 1..16777215
- `/native/interface/FastEthernet/isis/delay/normalize/offset` — 1..16777215
- `/native/interface/FastEthernet/isis/isis-lan/hello-multiplier-lan/hello-multiplier/value` — 3..1000
- `/native/interface/FastEthernet/isis/remote-psnp-delay/number` — 1..10000

TI-LFA metrics (P552 train):

- `/native/interface/FastEthernet/isis/fast-reroute/ti-lfa/protection/fast-reroute-tilfa-list/maximum-metric` — 1..4294967295
- `/native/interface/FastEthernet/isis/fast-reroute/ti-lfa/protection/fast-reroute-tilfa-list/ti-lfa-maximum-metric` — 1..4294967295
- `/native/interface/FastEthernet/isis/ipv6/fast-reroute/ti-lfa/protection/fast-reroute-tilfa-list/maximum-metric` — 1..4294967295
- `/native/interface/FastEthernet/isis/ipv6/fast-reroute/ti-lfa/protection/fast-reroute-tilfa-list/ti-lfa-maximum-metric` — 1..4294967295

Tie-break grouping (P553 train):

- `/native/interface/FastEthernet/isis/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/downstream` — 1..255
- `/native/interface/FastEthernet/isis/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/linecard-disjoint` — 1..255
- `/native/interface/FastEthernet/isis/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/lowest-backup-path-metric` — 1..255
- `/native/interface/FastEthernet/isis/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/node-protecting` — 1..255

Tie-break paths + priority (P554 train):

- `/native/interface/FastEthernet/isis/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/primary-path` — 1..255
- `/native/interface/FastEthernet/isis/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/secondary-path` — 1..255
- `/native/interface/FastEthernet/isis/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/srlg-disjoint` — 1..255
- `/native/interface/FastEthernet/isis/priority/priority-list/value` — 0..127

IPv6 tie-break grouping (P555 train):

- `/native/interface/FastEthernet/isis/ipv6/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/downstream` — 1..255
- `/native/interface/FastEthernet/isis/ipv6/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/linecard-disjoint` — 1..255
- `/native/interface/FastEthernet/isis/ipv6/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/lowest-backup-path-metric` — 1..255
- `/native/interface/FastEthernet/isis/ipv6/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/node-protecting` — 1..255

IPv6 tie-break paths + tag (P556 train):

- `/native/interface/FastEthernet/isis/ipv6/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/primary-path` — 1..255
- `/native/interface/FastEthernet/isis/ipv6/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/secondary-path` — 1..255
- `/native/interface/FastEthernet/isis/ipv6/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/srlg-disjoint` — 1..255
- `/native/interface/FastEthernet/isis/ipv6/tag` — 1..4294967295

Profiles: P551–P556 train (6 profiles × 4 rules × 15 questions =
360 records), P557/P558 holdout (2 profiles × 4 rules × 15 = 120
records). Profile ids continue the global sequence (…P549/P550
v157 holdout; v158 authored no RS profiles). Every profile targets
four DISTINCT leaves (the v23 P32 collision lesson); no leaf is
reused anywhere in train. All question values lie inside the leaf's
base schema range, so every verdict is decided by the profile
predicate alone. The 18 v158 enumeration classes keep their v158
IV/SR/TE depth only. Rule predicates, thresholds and question values
are carried from v149 unchanged (the ranges are identical); only the
interface list type in the paths and the profile ids change, so no
prompt can collide with a v149 record (gated by the dedupe check
against every earlier file, as always).

## 2. Reservations (holdout first)

Holdout-v159 is generated BEFORE any train part, from profiles
P557/P558 only (plan §1); their profile ids never appear in
train/dev (asserted in-generator). Reserved holdout pools from
earlier tranches (the 20,220 reserved-list interface facts, the
2,300 reserved-hash non-interface facts) stay holdout-only and are
NOT used here — holdout-v159 reservations are the fresh P557/P558
profile material.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v159** — RS from P557/P558 only, split `held_out_v159`,
   zero prompt overlap against every v1–v158 file, gated
   in-generator.
2. **RS isis-FastEthernet** — profiles P551–P556 (part `rs_feisis`).
3. **Finalize** — additions assembly, manifest_v159_addendum with
   strict coverage before/after, BUILD_V159_LOG completion, git
   freeze check on v1–v158 files.

Split quota: RS tranches v23–v157 used quota 24 for the 360-record
RS part (realized train 335 / dev 25); carried unchanged.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V159_LOG.md entry → commit, direct
to main. No "Co-Authored-By: Muse" trailer. Publishing: push to
origin + coverage Pages refresh is authorized (Avinash, 2026-12-02);
the slm.aag1091.com public-log clone is NOT touched in this tranche.
Hugging Face publishing still waits.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson library
  → PM-only. The same absence holds for the modules/classes
  documented in v61/v65/v72/v76/v78/v80/v84/v86/v88/v90/v92/v93/v104
  and the 63 NO-GO FastEthernet classes of the v154 plan §1.
  Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v159

With v159 the isis-under-FastEthernet subtree has full
IV/SR/TE/RS depth over the v154 probe map (RS over all 24 range
leaves; the 18 enumeration classes keep IV/SR/TE depth only). What
remains: the remaining deferred protocol-under-FastEthernet
subtrees (ip, then ipv6), the other interface list types,
cross-family compositions tranche 2+, or the held B1 library
extension. Training stays held until Avinash says run it in chat
(the separately launched v143 full-corpus run proceeds on its own;
v159 records land in later snapshots).
