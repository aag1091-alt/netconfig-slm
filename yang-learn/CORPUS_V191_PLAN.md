# Corpus v191 plan — DEPTH tranche 188 (RS, isis-under-Port-channel profiles)

Status: written 2026-12-09 BEFORE any v191 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v190 supplied IV/SR/TE depth over
the 42 isis-under-Port-channel GO classes of the v186 probe
and explicitly deferred RS to this tranche (the v188→v189 pattern).
This tranche supplies that RS: hand-authored deployment profiles
embedded in the prompt, each rule a simple declarative predicate over
one v190-ground range leaf, 15 questions per rule, verdicts computed
by the predicate in the generator and re-evaluated independently by
fresh checker code that parses the rule text and the tested value
back out of the prompt. RS records carry `validation: {tool: none}` —
no yangson arbitration applies to profile rules (v23/v25/v27/v29/
v31/v33/v36/v38/v40/v42/v44/v46/v48/v50/v54/v56/v58/v60/v62/v64/v66/
v68/v70/v73/v75/v77/v79/v81/v83/v85/v87/v89/v91/v94/v96/v99/v101/
v103/v105/v107/v109/v111/v113/v115/v117/v119/v121/v123/v125/v127/
v129/v131/v133/v135/v137/v139/v141/v143/v145/v147/v149/v151/v153/v155/v157/v159/v161/v163/v165/v167 precedent); the base schema facts
(ranges) come from pyang only, via `gen_corpus_v4.wide_facts` / the
v190 generator's `classes()` table, and every rule's source path is
a real constrained fact in that supply (re-verified 2026-12-09, §1 —
the v190 derivation re-run this run: exactly 42 classes, 24 range /
18 enumeration; all 24 chosen paths present, ranges identical to the
v169 §1 values after list-type normalization, every class
must/when-free by the v190 class filter; derive_v191.py +
derive_out.txt in hidden_files/v191probe/).
Supply note: the v190 GO set carries **24 range classes** (the other
18 GO classes are enumerations, which are NOT RS targets — numeric
predicates only, the v38/v40/v75/v81/v85/v87/v89/v94/v96/v99/v109/v119
convention), so the standard 6-profile × 4-rule train shape is filled
with **24 leaf-disjoint train rules** (24 distinct leaves, no leaf
reused anywhere in train — the supply exactly fills the shape).
Holdout profiles re-predicate train leaves with different predicates,
thresholds and question values (the v23 precedent), so holdout
prompts are disjoint from train prompts by construction as well as
by the zero-overlap gate. No Codex gate. Corpus v1–v190 files are
FROZEN. All v191 work lands as new files:
`gen_corpus_v191.py`, `corpus/parts_v191/`,
`corpus/train_v191_additions.jsonl`,
`corpus/dev_v191_additions.jsonl`, `corpus/holdout_v191.jsonl`,
`corpus/BUILD_V191_LOG.md`, `corpus/manifest_v191_addendum.json`,
`verify_v191_rs.py`, `verify_v191_holdout.py`,
`verify_v191_common.py`. This tranche launches NO
training, spends $0, and publishes nothing to Hugging Face — its
records land in later snapshots.

Baseline (verified 2026-12-09 by line count / manifest accounting):
corpus total **166,534 train**, dev 9,341, holdouts
total 29,139. Coverage after v190 (strict, v3_coverage.py):
**75,161 raw / 39,775 normalized** of 154,052 / 68,248 eligible
(goal 77,026 raw = 50%; 75,161 = 97.6% of the goal).
This is a DEPTH tranche over leaves already evidenced in v190, so
coverage is expected to stay flat — the gain is RS depth, reported
as such.

## 1. Source paths (pyang facts, re-verified 2026-12-09)

All 24 range classes of the v190 `classes()` table (the v190
plan §1 derivation: exactly 42 classes, 24
range / 18 enumeration — matching the v186 probe counts;
every path present in transparent form, type/range identical to
the v169 values after list-type normalization,
`must=[]` / `when=[]` on every leaf by the v190 class filter):

Delay-normalize / hello / priority / psnp (P679 train):

- `/native/interface/Port-channel/isis/delay/normalize/interval` — 1..16777215
- `/native/interface/Port-channel/isis/delay/normalize/offset` — 1..16777215
- `/native/interface/Port-channel/isis/isis-lan/hello-multiplier-lan/hello-multiplier/value` — 3..1000
- `/native/interface/Port-channel/isis/remote-psnp-delay/number` — 1..10000

TI-LFA metrics (P680 train):

- `/native/interface/Port-channel/isis/fast-reroute/ti-lfa/protection/fast-reroute-tilfa-list/maximum-metric` — 1..4294967295
- `/native/interface/Port-channel/isis/fast-reroute/ti-lfa/protection/fast-reroute-tilfa-list/ti-lfa-maximum-metric` — 1..4294967295
- `/native/interface/Port-channel/isis/ipv6/fast-reroute/ti-lfa/protection/fast-reroute-tilfa-list/maximum-metric` — 1..4294967295
- `/native/interface/Port-channel/isis/ipv6/fast-reroute/ti-lfa/protection/fast-reroute-tilfa-list/ti-lfa-maximum-metric` — 1..4294967295

Tie-break grouping (P681 train):

- `/native/interface/Port-channel/isis/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/downstream` — 1..255
- `/native/interface/Port-channel/isis/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/linecard-disjoint` — 1..255
- `/native/interface/Port-channel/isis/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/lowest-backup-path-metric` — 1..255
- `/native/interface/Port-channel/isis/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/node-protecting` — 1..255

Tie-break paths + priority (P682 train):

- `/native/interface/Port-channel/isis/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/primary-path` — 1..255
- `/native/interface/Port-channel/isis/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/secondary-path` — 1..255
- `/native/interface/Port-channel/isis/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/srlg-disjoint` — 1..255
- `/native/interface/Port-channel/isis/priority/priority-list/value` — 0..127

IPv6 tie-break grouping (P683 train):

- `/native/interface/Port-channel/isis/ipv6/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/downstream` — 1..255
- `/native/interface/Port-channel/isis/ipv6/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/linecard-disjoint` — 1..255
- `/native/interface/Port-channel/isis/ipv6/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/lowest-backup-path-metric` — 1..255
- `/native/interface/Port-channel/isis/ipv6/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/node-protecting` — 1..255

IPv6 tie-break paths + tag (P684 train):

- `/native/interface/Port-channel/isis/ipv6/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/primary-path` — 1..255
- `/native/interface/Port-channel/isis/ipv6/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/secondary-path` — 1..255
- `/native/interface/Port-channel/isis/ipv6/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/srlg-disjoint` — 1..255
- `/native/interface/Port-channel/isis/ipv6/tag` — 1..4294967295

Profiles: P679–P684 train (6 profiles × 4 rules × 15 questions =
360 records), P685/P686 holdout (2 profiles × 4 rules × 15 = 120
records). Profile ids continue the global sequence (…P677/P678
v189 holdout; v190 authored no RS profiles — verified by a corpus-
wide profile-id scan this run, highest in use = P678). Every profile targets
four DISTINCT leaves (the v23 P32 collision lesson); no leaf is
reused anywhere in train. All question values lie inside the leaf's
base schema range, so every verdict is decided by the profile
predicate alone. The 18 v190 enumeration classes keep their v190
IV/SR/TE depth only. Rule predicates, thresholds and question values
are carried from v169 unchanged (the ranges are identical); only the
interface list type in the paths and the profile ids change, so no
prompt can collide with a v169 record (gated by the dedupe check
against every earlier file, as always).

## 2. Reservations (holdout first)

Holdout-v191 is generated BEFORE any train part, from profiles
P685/P686 only (plan §1); their profile ids never appear in
train/dev (asserted in-generator). Reserved holdout pools from
earlier tranches (the 20,220 reserved-list interface facts, the
2,300 reserved-hash non-interface facts) stay holdout-only and are
NOT used here — holdout-v191 reservations are the fresh P685/P686
profile material.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v191** — RS from P685/P686 only, split `held_out_v191`,
   zero prompt overlap against every v1–v190 file, gated
   in-generator.
2. **RS isis-Port-channel** — profiles P679–P684 (part `rs_portchannelisis`).
3. **Finalize** — additions assembly, manifest_v191_addendum with
   strict coverage before/after, BUILD_V191_LOG completion, git
   freeze check on v1–v190 files.

Split quota: RS tranches v23–v189 used quota 24 for the 360-record
RS part (realized train 335 / dev 25); carried unchanged.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V191_LOG.md entry → commit, direct
to main. No "Co-Authored-By: Muse" trailer. Publishing: push to
origin + coverage Pages refresh is authorized (Avinash, 2026-12-02);
the slm.aag1091.com public-log clone is NOT touched in this tranche.
Hugging Face publishing still waits.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson library
  → PM-only. The same absence holds for the modules/classes
  documented in v61/v65/v72/v76/v78/v80/v84/v86/v88/v90/v92/v93/v104
  and the 67 NO-GO Port-channel classes of the v186 plan §1
  (the 21 isis ones excluded at plan time in v190), and the isis
  authentication-lan mode/options class's SR/TE after-state drops
  in v190.
  Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v191

With v191 the isis-under-Port-channel subtree has full
IV/SR/TE/RS depth over the v186 probe map (RS over all 24 range
leaves; the 18 enumeration classes keep IV/SR/TE depth only). What
remains: the remaining deferred Port-channel protocol
subtrees (ip, then ipv6 — 46 GO classes), the other
non-reserved interface list types,
cross-family compositions tranche 2+, or the held B1 library
extension. This tranche launches NO training; v191 records land
in later snapshots.
