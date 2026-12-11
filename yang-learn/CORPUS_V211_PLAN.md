# Corpus v211 plan — DEPTH tranche 208 (RS, isis-under-Virtual-Template profiles)

Status: written 2026-12-10 BEFORE any v211 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v210 supplied IV/SR/TE depth over
the 42 isis-under-Virtual-Template GO classes of the v206 probe
and explicitly deferred RS to this tranche (the v208→v209 pattern).
This tranche supplies that RS: hand-authored deployment profiles
embedded in the prompt, each rule a simple declarative predicate over
one v210-ground range leaf, 15 questions per rule, verdicts computed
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
v207/v209 precedent); the
base schema facts (ranges) come from pyang only, via
`gen_corpus_v4.wide_facts` / the v210 generator's `classes()` table,
and every rule's source path is a real constrained fact in that
supply (re-verified 2026-12-10, §1 — the v210 derivation re-run this
run: exactly 42 classes, 24 range / 18 enumeration; all 24 chosen
paths present in the v210 classes() table AND in the v210 train/dev/
holdout records, ranges identical to the v201 §1 values after
list-type normalization, every class must/when-free by the v210 class
filter; derive_v211.py + derive_out.txt in hidden_files/v211probe/).
Supply note: the v210 GO set carries **24 range classes** (the other
18 GO classes are enumerations, which are NOT RS targets — numeric
predicates only, the v38/v40/v75/v81/v85/v87/v89/v94/v96/v99/v101/
v103/v113/v163/v181/v189/v191/v201 convention), so the standard
6-profile × 4-rule train shape is filled with **24 leaf-disjoint
train rules** (24 distinct leaves, no leaf reused anywhere in
train — the supply exactly fills the shape). Holdout profiles
re-predicate train leaves with different predicates, thresholds and
question values (the v23 precedent), so holdout prompts are disjoint
from train prompts by construction as well as by the zero-overlap
gate. No Codex gate.
Corpus v1–v210 files are FROZEN. All v211 work lands as new files:
`gen_corpus_v211.py`, `corpus/parts_v211/`,
`corpus/train_v211_additions.jsonl`,
`corpus/dev_v211_additions.jsonl`, `corpus/holdout_v211.jsonl`,
`corpus/BUILD_V211_LOG.md`, `corpus/manifest_v211_addendum.json`,
`verify_v211_rs.py`, `verify_v211_holdout.py`,
`verify_v211_common.py`. This tranche launches NO training, spends
$0, and publishes nothing to Hugging Face — its records land in
later snapshots.

Baseline (verified 2026-12-10 by line count / manifest accounting):
corpus total **175,662 train**, dev 10,147, holdouts total 31,893.
Coverage after v210 (strict, v3_coverage.py): **75,175 raw /
39,775 normalized** of 154,052 / 68,248 eligible (goal 77,026 raw =
50%; 75,175 = 97.6% of the goal).
This is a DEPTH tranche over leaves already evidenced in v210,
so coverage is expected to stay flat — the gain is RS depth,
reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-10)

All 24 range classes of the v210 `classes()` table (the v210
plan §1 derivation: exactly 42 classes, 24
range / 18 enumeration — matching the v206 probe counts;
every path present in transparent form, type/range identical to
the v201 values after list-type normalization,
`must=[]` / `when=[]` on every leaf by the v210 class filter).
One path differs in shape from its v201 counterpart: the
hello-multiplier leaf is the LAN form
(`hello-multiplier-lan/hello-multiplier/value`,
3..1000) under Virtual-Template, where Tunnel carried the serial form
(`isis-serial/hello-multiplier-serial/hello-multiplier`,
3..1000) — same range, same predicates and question values;
the LAN form matches the v191 Port-channel original.

Delay-normalize / hello / priority / psnp (P759 train):

- `/native/interface/Virtual-Template/isis/delay/normalize/interval` — 1..16777215
- `/native/interface/Virtual-Template/isis/delay/normalize/offset` — 1..16777215
- `/native/interface/Virtual-Template/isis/hello-multiplier-lan/hello-multiplier/value` — 3..1000
- `/native/interface/Virtual-Template/isis/remote-psnp-delay/number` — 1..10000

TI-LFA metrics (P760 train):

- `/native/interface/Virtual-Template/isis/fast-reroute/ti-lfa/protection/fast-reroute-tilfa-list/maximum-metric` — 1..4294967295
- `/native/interface/Virtual-Template/isis/fast-reroute/ti-lfa/protection/fast-reroute-tilfa-list/ti-lfa-maximum-metric` — 1..4294967295
- `/native/interface/Virtual-Template/isis/ipv6/fast-reroute/ti-lfa/protection/fast-reroute-tilfa-list/maximum-metric` — 1..4294967295
- `/native/interface/Virtual-Template/isis/ipv6/fast-reroute/ti-lfa/protection/fast-reroute-tilfa-list/ti-lfa-maximum-metric` — 1..4294967295

Tie-break grouping (P761 train):

- `/native/interface/Virtual-Template/isis/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/downstream` — 1..255
- `/native/interface/Virtual-Template/isis/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/linecard-disjoint` — 1..255
- `/native/interface/Virtual-Template/isis/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/lowest-backup-path-metric` — 1..255
- `/native/interface/Virtual-Template/isis/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/node-protecting` — 1..255

Tie-break paths + priority (P762 train):

- `/native/interface/Virtual-Template/isis/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/primary-path` — 1..255
- `/native/interface/Virtual-Template/isis/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/secondary-path` — 1..255
- `/native/interface/Virtual-Template/isis/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/srlg-disjoint` — 1..255
- `/native/interface/Virtual-Template/isis/priority/priority-list/value` — 0..127

IPv6 tie-break grouping (P763 train):

- `/native/interface/Virtual-Template/isis/ipv6/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/downstream` — 1..255
- `/native/interface/Virtual-Template/isis/ipv6/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/linecard-disjoint` — 1..255
- `/native/interface/Virtual-Template/isis/ipv6/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/lowest-backup-path-metric` — 1..255
- `/native/interface/Virtual-Template/isis/ipv6/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/node-protecting` — 1..255

IPv6 tie-break paths + tag (P764 train):

- `/native/interface/Virtual-Template/isis/ipv6/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/primary-path` — 1..255
- `/native/interface/Virtual-Template/isis/ipv6/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/secondary-path` — 1..255
- `/native/interface/Virtual-Template/isis/ipv6/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/srlg-disjoint` — 1..255
- `/native/interface/Virtual-Template/isis/ipv6/tag` — 1..4294967295

Profiles: P759–P764 train (6 profiles × 4 rules × 15 questions =
360 records), P765/P766 holdout (2 profiles × 4 rules × 15 = 120
records). Profile ids continue the global sequence (…P757/P758
v209 holdout; v210 authored no RS profiles — verified by a
corpus-wide profile-id scan this run, highest in use = P758).
Every profile targets four DISTINCT leaves (the v23 P32 collision
lesson); no leaf is reused anywhere in train. All question values
lie inside the leaf's base schema range, so every verdict is
decided by the profile predicate alone. The 18 v210 enumeration
classes keep their v210 IV/SR/TE depth only. Rule predicates,
thresholds and question values are carried from v201 unchanged
(the ranges are identical); only the interface list type in the
paths, the one hello-multiplier path shape, and the profile ids
change, so no prompt can collide with a v201 record (gated by the
dedupe check against every earlier file, as always).

Train profiles (rule predicates):

- **P759 isis delay and hello standard**: (1) isis delay-normalize
  interval cap 10000000; (2) isis delay-normalize offset floor
  1000; (3) isis hello-multiplier multiple of 5; (4) isis
  remote-psnp-delay exactly 2000.
- **P760 isis ti-lfa metric standard**: (1) isis ti-lfa
  maximum-metric cap 2000000000; (2) isis ti-lfa maximum-metric
  limit floor 1000000; (3) ipv6 isis ti-lfa maximum-metric
  multiple of 1000000; (4) ipv6 isis ti-lfa maximum-metric limit
  exactly 1000000000.
- **P761 isis tie-break grouping standard**: (1) isis tie-break
  downstream priority cap 200; (2) isis tie-break
  linecard-disjoint priority floor 10; (3) isis tie-break
  lowest-backup-path-metric priority multiple of 5; (4) isis
  tie-break node-protecting priority exactly 100.
- **P762 isis tie-break path standard**: (1) isis tie-break
  primary-path priority cap 250; (2) isis tie-break
  secondary-path priority floor 5; (3) isis tie-break
  srlg-disjoint priority multiple of 10; (4) isis priority value
  exactly 64.
- **P763 isis ipv6 tie-break grouping standard**: (1) ipv6 isis
  tie-break downstream priority cap 200; (2) ipv6 isis tie-break
  linecard-disjoint priority floor 10; (3) ipv6 isis tie-break
  lowest-backup-path-metric priority multiple of 5; (4) ipv6 isis
  tie-break node-protecting priority exactly 100.
- **P764 isis ipv6 tie-break path and tag standard**: (1) ipv6
  isis tie-break primary-path priority cap 250; (2) ipv6 isis
  tie-break secondary-path priority floor 5; (3) ipv6 isis
  tie-break srlg-disjoint priority multiple of 10; (4) ipv6 isis
  tag exactly 1000000000.

Holdout profiles (4 rules × 15 = 60 each, 120 total; generated
FIRST; every rule re-predicates a train leaf with a different
predicate/threshold — the v23 precedent):

- **P765 holdout standard**: (1) isis delay-normalize interval
  floor 5000; (2) isis priority value cap 100; (3) ipv6 isis tag
  multiple of 100000; (4) isis tie-break downstream priority
  exactly 50.
- **P766 holdout relation standard**: (1) isis delay-normalize
  offset cap 8000000; (2) isis hello-multiplier floor 10;
  (3) isis ti-lfa maximum-metric exactly 500000000; (4) ipv6 isis
  tie-break srlg-disjoint priority cap 240.

Leaf accounting: train rules touch 24 leaf-slots over 24
distinct range leaves; no leaf is reused within or across train
profiles. Holdout rules touch 8 leaf-slots over 8 leaves, each
with a different predicate and threshold from its train rules.
Within-profile leaf-disjointness holds for all eight profiles
(P759–P766, 4 distinct leaves each).

## 2. Reservations (holdout first)

Holdout-v211 is generated BEFORE any train part, from profiles
P765/P766 only (§1); their profile ids never appear in train/dev
(asserted in-generator). Reserved holdout pools from earlier
tranches (the 20,220 reserved-list interface facts, the 2,300
reserved-hash non-interface facts) stay holdout-only and are NOT
used here — holdout-v211 reservations are the fresh P765/P766
profile material.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v211** — RS from P765/P766 only, split
   `held_out_v211`, zero prompt overlap against every v1–v210
   file, gated in-generator.
2. **RS isis-Virtual-Template** — profiles P759–P764 (part
   `rs_virtualtemplateisis`).
3. **Finalize** — additions assembly, manifest_v211_addendum
   with strict coverage before/after, BUILD_V211_LOG
   completion, git freeze check on v1–v210 files.

Split quota: RS tranches v23–v209 used quota 24 for the
360-record RS part (realized train 335 / dev 25); carried
unchanged.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V211_LOG.md entry → commit,
direct to main. No "Co-Authored-By: Muse" trailer. Publishing:
push to origin + coverage Pages refresh is authorized (Avinash,
2026-12-02); the slm.aag1091.com public-log clone is NOT touched
in this tranche. Hugging Face publishing still waits.

Generator: `gen_corpus_v211.py` (adapted from gen_corpus_v201.py;
disclosed adaptations: scope Tunnel → Virtual-Template, version
v201 → v211 throughout, probe references v196 → v206, prior-
tranche references v200 → v210, profile ids P719–P724/P725/P726
→ P759–P764 train / P765/P766 holdout, part name
rs_tunnelisis → rs_virtualtemplateisis, the hello-multiplier source
path isis-serial/hello-multiplier-serial/hello-multiplier →
hello-multiplier-lan/hello-multiplier/value, finalize
base-file set extended through v210, coverage dir v201cov →
v211cov, tranche 198 → 208, and the finalize blocker text
updated for the 101 NO-GO Virtual-Template classes of the v206
probe).
The adapted generator is diffed against gen_corpus_v201.py
(normalizing the renamed tokens) before any generation; the
only differences are the intended version/scope/profile changes
above.
Verifiers: `verify_v211_common.py`, `verify_v211_holdout.py`,
`verify_v211_rs.py` (adapted from the v201 verifiers, same token
changes; part name updated).

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson library
  → PM-only. The same absence holds for the modules/classes
  documented in v61/v65/v72/v76/v78/v80/v84/v86/v88/v90/v92/v93/v104
  and the 101 NO-GO Virtual-Template classes of the v206 plan §1 (the 17
  isis ones via NO_GO in v210). Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v211

With v211 the isis-under-Virtual-Template subtree has full IV/SR/TE/RS
depth over the v206 probe map (RS over all 24 range leaves; the
18 enumeration classes keep IV/SR/TE depth only). What remains:
the remaining deferred Virtual-Template protocol subtrees (ip, then ipv6 —
21 GO classes), the other non-reserved interface list types,
cross-family compositions tranche 2+, or the held B1 library
extension. This tranche launches NO training; v211 records land
in later snapshots.
