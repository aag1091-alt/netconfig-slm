# Corpus v201 plan — DEPTH tranche 198 (RS, isis-under-Tunnel profiles)

Status: written 2026-12-10 BEFORE any v201 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v200 supplied IV/SR/TE depth over
the 41 isis-under-Tunnel GO classes of the v196 probe
and explicitly deferred RS to this tranche (the v198→v199 pattern).
This tranche supplies that RS: hand-authored deployment profiles
embedded in the prompt, each rule a simple declarative predicate over
one v200-ground range leaf, 15 questions per rule, verdicts computed
by the predicate in the generator and re-evaluated independently by
fresh checker code that parses the rule text and the tested value
back out of the prompt. RS records carry `validation: {tool: none}` —
no yangson arbitration applies to profile rules (v23/v25/v27/v29/
v31/v33/v36/v38/v40/v42/v44/v46/v48/v50/v54/v56/v58/v60/v62/v64/v66/
v68/v70/v73/v75/v77/v79/v81/v83/v85/v87/v89/v91/v94/v96/v99/v101/
v103/v105/v107/v109/v111/v113/v115/v117/v119/v121/v123/v125/v127/
v129/v131/v133/v135/v137/v139/v141/v143/v145/v147/v149/v151/v153/
v155/v157/v159/v161/v163/v165/v167/v169/v171/v173/v175/v177/v179/
v181/v183/v185/v187/v189/v191/v193/v195/v197/v199 precedent); the
base schema facts (ranges) come from pyang only, via
`gen_corpus_v4.wide_facts` / the v200 generator's `classes()` table,
and every rule's source path is a real constrained fact in that
supply (re-verified 2026-12-10, §1 — the v200 derivation re-run this
run: exactly 41 classes, 24 range / 17 enumeration; all 24 chosen
paths present in the v200 classes() table AND in the v200 train/dev/
holdout records, ranges identical to the v191 §1 values after
list-type normalization, every class must/when-free by the v200 class
filter; derive_v201.py + derive_out.txt in hidden_files/v201probe/).
Supply note: the v200 GO set carries **24 range classes** (the other
17 GO classes are enumerations, which are NOT RS targets — numeric
predicates only, the v38/v40/v75/v81/v85/v87/v89/v94/v96/v99/v101/
v103/v113/v163/v181/v189/v191 convention), so the standard
6-profile × 4-rule train shape is filled with **24 leaf-disjoint
train rules** (24 distinct leaves, no leaf reused anywhere in
train — the supply exactly fills the shape). Holdout profiles
re-predicate train leaves with different predicates, thresholds and
question values (the v23 precedent), so holdout prompts are disjoint
from train prompts by construction as well as by the zero-overlap
gate. No Codex gate.
Corpus v1–v200 files are FROZEN. All v201 work lands as new files:
`gen_corpus_v201.py`, `corpus/parts_v201/`,
`corpus/train_v201_additions.jsonl`,
`corpus/dev_v201_additions.jsonl`, `corpus/holdout_v201.jsonl`,
`corpus/BUILD_V201_LOG.md`, `corpus/manifest_v201_addendum.json`,
`verify_v201_rs.py`, `verify_v201_holdout.py`,
`verify_v201_common.py`. This tranche launches NO training, spends
$0, and publishes nothing to Hugging Face — its records land in
later snapshots.

Baseline (verified 2026-12-10 by line count / manifest accounting):
corpus total **170,967 train**, dev 9,750, holdouts total 30,479.
Coverage after v200 (strict, v3_coverage.py): **75,168 raw /
39,775 normalized** of 154,052 / 68,248 eligible (goal 77,026 raw =
50%; 75,168 = 97.6% of the goal).
This is a DEPTH tranche over leaves already evidenced in v200,
so coverage is expected to stay flat — the gain is RS depth,
reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-10)

All 24 range classes of the v200 `classes()` table (the v200
plan §1 derivation: exactly 41 classes, 24
range / 17 enumeration — matching the v196 probe counts;
every path present in transparent form, type/range identical to
the v191 values after list-type normalization,
`must=[]` / `when=[]` on every leaf by the v200 class filter).
One path differs in shape from its v191 counterpart: the
hello-multiplier leaf is the serial form
(`isis-serial/hello-multiplier-serial/hello-multiplier`,
3..1000) under Tunnel, where Port-channel carried the LAN form
(`isis-lan/hello-multiplier-lan/hello-multiplier/value`,
3..1000) — same range, same predicates and question values.

Delay-normalize / hello / priority / psnp (P719 train):

- `/native/interface/Tunnel/isis/delay/normalize/interval` — 1..16777215
- `/native/interface/Tunnel/isis/delay/normalize/offset` — 1..16777215
- `/native/interface/Tunnel/isis/isis-serial/hello-multiplier-serial/hello-multiplier` — 3..1000
- `/native/interface/Tunnel/isis/remote-psnp-delay/number` — 1..10000

TI-LFA metrics (P720 train):

- `/native/interface/Tunnel/isis/fast-reroute/ti-lfa/protection/fast-reroute-tilfa-list/maximum-metric` — 1..4294967295
- `/native/interface/Tunnel/isis/fast-reroute/ti-lfa/protection/fast-reroute-tilfa-list/ti-lfa-maximum-metric` — 1..4294967295
- `/native/interface/Tunnel/isis/ipv6/fast-reroute/ti-lfa/protection/fast-reroute-tilfa-list/maximum-metric` — 1..4294967295
- `/native/interface/Tunnel/isis/ipv6/fast-reroute/ti-lfa/protection/fast-reroute-tilfa-list/ti-lfa-maximum-metric` — 1..4294967295

Tie-break grouping (P721 train):

- `/native/interface/Tunnel/isis/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/downstream` — 1..255
- `/native/interface/Tunnel/isis/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/linecard-disjoint` — 1..255
- `/native/interface/Tunnel/isis/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/lowest-backup-path-metric` — 1..255
- `/native/interface/Tunnel/isis/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/node-protecting` — 1..255

Tie-break paths + priority (P722 train):

- `/native/interface/Tunnel/isis/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/primary-path` — 1..255
- `/native/interface/Tunnel/isis/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/secondary-path` — 1..255
- `/native/interface/Tunnel/isis/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/srlg-disjoint` — 1..255
- `/native/interface/Tunnel/isis/priority/priority-list/value` — 0..127

IPv6 tie-break grouping (P723 train):

- `/native/interface/Tunnel/isis/ipv6/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/downstream` — 1..255
- `/native/interface/Tunnel/isis/ipv6/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/linecard-disjoint` — 1..255
- `/native/interface/Tunnel/isis/ipv6/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/lowest-backup-path-metric` — 1..255
- `/native/interface/Tunnel/isis/ipv6/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/node-protecting` — 1..255

IPv6 tie-break paths + tag (P724 train):

- `/native/interface/Tunnel/isis/ipv6/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/primary-path` — 1..255
- `/native/interface/Tunnel/isis/ipv6/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/secondary-path` — 1..255
- `/native/interface/Tunnel/isis/ipv6/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/srlg-disjoint` — 1..255
- `/native/interface/Tunnel/isis/ipv6/tag` — 1..4294967295

Profiles: P719–P724 train (6 profiles × 4 rules × 15 questions =
360 records), P725/P726 holdout (2 profiles × 4 rules × 15 = 120
records). Profile ids continue the global sequence (…P717/P718
v199 holdout; v200 authored no RS profiles — verified by a
corpus-wide profile-id scan this run, highest in use = P718).
Every profile targets four DISTINCT leaves (the v23 P32 collision
lesson); no leaf is reused anywhere in train. All question values
lie inside the leaf's base schema range, so every verdict is
decided by the profile predicate alone. The 17 v200 enumeration
classes keep their v200 IV/SR/TE depth only. Rule predicates,
thresholds and question values are carried from v191 unchanged
(the ranges are identical); only the interface list type in the
paths, the one hello-multiplier path shape, and the profile ids
change, so no prompt can collide with a v191 record (gated by the
dedupe check against every earlier file, as always).

Train profiles (rule predicates):

- **P719 isis delay and hello standard**: (1) isis delay-normalize
  interval cap 10000000; (2) isis delay-normalize offset floor
  1000; (3) isis hello-multiplier multiple of 5; (4) isis
  remote-psnp-delay exactly 2000.
- **P720 isis ti-lfa metric standard**: (1) isis ti-lfa
  maximum-metric cap 2000000000; (2) isis ti-lfa maximum-metric
  limit floor 1000000; (3) ipv6 isis ti-lfa maximum-metric
  multiple of 1000000; (4) ipv6 isis ti-lfa maximum-metric limit
  exactly 1000000000.
- **P721 isis tie-break grouping standard**: (1) isis tie-break
  downstream priority cap 200; (2) isis tie-break
  linecard-disjoint priority floor 10; (3) isis tie-break
  lowest-backup-path-metric priority multiple of 5; (4) isis
  tie-break node-protecting priority exactly 100.
- **P722 isis tie-break path standard**: (1) isis tie-break
  primary-path priority cap 250; (2) isis tie-break
  secondary-path priority floor 5; (3) isis tie-break
  srlg-disjoint priority multiple of 10; (4) isis priority value
  exactly 64.
- **P723 isis ipv6 tie-break grouping standard**: (1) ipv6 isis
  tie-break downstream priority cap 200; (2) ipv6 isis tie-break
  linecard-disjoint priority floor 10; (3) ipv6 isis tie-break
  lowest-backup-path-metric priority multiple of 5; (4) ipv6 isis
  tie-break node-protecting priority exactly 100.
- **P724 isis ipv6 tie-break path and tag standard**: (1) ipv6
  isis tie-break primary-path priority cap 250; (2) ipv6 isis
  tie-break secondary-path priority floor 5; (3) ipv6 isis
  tie-break srlg-disjoint priority multiple of 10; (4) ipv6 isis
  tag exactly 1000000000.

Holdout profiles (4 rules × 15 = 60 each, 120 total; generated
FIRST; every rule re-predicates a train leaf with a different
predicate/threshold — the v23 precedent):

- **P725 holdout standard**: (1) isis delay-normalize interval
  floor 5000; (2) isis priority value cap 100; (3) ipv6 isis tag
  multiple of 100000; (4) isis tie-break downstream priority
  exactly 50.
- **P726 holdout relation standard**: (1) isis delay-normalize
  offset cap 8000000; (2) isis hello-multiplier floor 10;
  (3) isis ti-lfa maximum-metric exactly 500000000; (4) ipv6 isis
  tie-break srlg-disjoint priority cap 240.

Leaf accounting: train rules touch 24 leaf-slots over 24
distinct range leaves; no leaf is reused within or across train
profiles. Holdout rules touch 8 leaf-slots over 8 leaves, each
with a different predicate and threshold from its train rules.
Within-profile leaf-disjointness holds for all eight profiles
(P719–P726, 4 distinct leaves each).

## 2. Reservations (holdout first)

Holdout-v201 is generated BEFORE any train part, from profiles
P725/P726 only (§1); their profile ids never appear in train/dev
(asserted in-generator). Reserved holdout pools from earlier
tranches (the 20,220 reserved-list interface facts, the 2,300
reserved-hash non-interface facts) stay holdout-only and are NOT
used here — holdout-v201 reservations are the fresh P725/P726
profile material.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v201** — RS from P725/P726 only, split
   `held_out_v201`, zero prompt overlap against every v1–v200
   file, gated in-generator.
2. **RS isis-Tunnel** — profiles P719–P724 (part
   `rs_tunnelisis`).
3. **Finalize** — additions assembly, manifest_v201_addendum
   with strict coverage before/after, BUILD_V201_LOG
   completion, git freeze check on v1–v200 files.

Split quota: RS tranches v23–v199 used quota 24 for the
360-record RS part (realized train 335 / dev 25); carried
unchanged.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V201_LOG.md entry → commit,
direct to main. No "Co-Authored-By: Muse" trailer. Publishing:
push to origin + coverage Pages refresh is authorized (Avinash,
2026-12-02); the slm.aag1091.com public-log clone is NOT touched
in this tranche. Hugging Face publishing still waits.

Generator: `gen_corpus_v201.py` (adapted from gen_corpus_v191.py;
disclosed adaptations: scope Port-channel → Tunnel, version
v191 → v201 throughout, probe references v186 → v196, prior-
tranche references v190 → v200, profile ids P679–P684/P685/P686
→ P719–P724 train / P725/P726 holdout, part name
rs_portchannelisis → rs_tunnelisis, the hello-multiplier source
path isis-lan/hello-multiplier-lan/hello-multiplier/value →
isis-serial/hello-multiplier-serial/hello-multiplier, finalize
base-file set extended through v200, coverage dir v191cov →
v201cov, tranche 188 → 198, and the finalize blocker text
updated for the 81 NO-GO Tunnel classes of the v196 probe).
The adapted generator is diffed against gen_corpus_v191.py
(normalizing the renamed tokens) before any generation; the
only differences are the intended version/scope/profile changes
above.
Verifiers: `verify_v201_common.py`, `verify_v201_holdout.py`,
`verify_v201_rs.py` (adapted from the v191 verifiers, same token
changes; part name updated).

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson library
  → PM-only. The same absence holds for the modules/classes
  documented in v61/v65/v72/v76/v78/v80/v84/v86/v88/v90/v92/v93/v104
  and the 81 NO-GO Tunnel classes of the v196 plan §1 (the 13
  isis ones via NO_GO in v200). Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v201

With v201 the isis-under-Tunnel subtree has full IV/SR/TE/RS
depth over the v196 probe map (RS over all 24 range leaves; the
17 enumeration classes keep IV/SR/TE depth only). What remains:
the remaining deferred Tunnel protocol subtrees (ip, then ipv6 —
46 GO classes), the other non-reserved interface list types,
cross-family compositions tranche 2+, or the held B1 library
extension. This tranche launches NO training; v201 records land
in later snapshots.
