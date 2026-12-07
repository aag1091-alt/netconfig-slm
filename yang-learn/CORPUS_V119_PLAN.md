# Corpus v119 plan — DEPTH tranche 116 (RS, isis-under-FortyGigabitEthernet profiles)

Status: written 2026-12-06 BEFORE any v119 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v118 supplied IV/SR/TE depth over
the 42 isis-under-FortyGigabitEthernet GO classes of the v114 probe
and explicitly deferred RS to this tranche (the v108→v109 pattern).
This tranche supplies that RS: hand-authored deployment profiles
embedded in the prompt, each rule a simple declarative predicate over
one v118-ground range leaf, 15 questions per rule, verdicts computed
by the predicate in the generator and re-evaluated independently by
fresh checker code that parses the rule text and the tested value
back out of the prompt. RS records carry `validation: {tool: none}` —
no yangson arbitration applies to profile rules (v23/v25/v27/v29/
v31/v33/v36/v38/v40/v42/v44/v46/v48/v50/v54/v56/v58/v60/v62/v64/v66/
v68/v70/v73/v75/v77/v79/v81/v83/v85/v87/v89/v91/v94/v96/v99/v101/
v103/v105/v107/v109/v111/v113/v115/v117 precedent); the base schema
facts (ranges) come from pyang only, via `gen_corpus_v4.wide_facts` /
the v118 generator's `classes()` table, and every rule's source path
is a real constrained fact in that supply (re-verified 2026-12-06, §1 —
the v118 derivation re-run this run: exactly 42 classes, 24 range /
18 enumeration; all 24 chosen paths present, ranges identical to the
v109 §1 values after list-type normalization, every class
must/when-free by the v118 class filter). Supply note: the v118 GO
set carries **24 range classes** (the other 18 GO classes are
enumerations, which are NOT RS targets — numeric predicates only,
the v38/v40/v75/v81/v85/v87/v89/v94/v96/v99/v109 convention), so the
standard 6-profile × 4-rule train shape is filled with **24
leaf-disjoint train rules** (24 distinct leaves, no leaf reused
anywhere in train — the supply exactly fills the shape). Holdout
profiles re-predicate train leaves with different predicates,
thresholds and question values (the v23 precedent), so holdout
prompts are disjoint from train prompts by construction as well as
by the zero-overlap gate. No Codex gate. Corpus v1–v118 files are
FROZEN. All v119 work lands as new files:
`gen_corpus_v119.py`, `corpus/parts_v119/`,
`corpus/train_v119_additions.jsonl`,
`corpus/dev_v119_additions.jsonl`, `corpus/holdout_v119.jsonl`,
`corpus/BUILD_V119_LOG.md`, `corpus/manifest_v119_addendum.json`,
`verify_v119_rs.py`, `verify_v119_holdout.py`,
`verify_v119_common.py`.

Baseline (verified 2026-12-06 by line count / manifest accounting):
corpus total **129,302 train**, dev (incl. base) 6,529, holdouts
total 18,167. Coverage after v118 (strict, v3_coverage.py):
**75,125 raw / 39,775 normalized** of 154,052 / 68,248 eligible
(goal 77,026 raw = 50%; 75,125 = 97.5% of the goal). This is a
DEPTH tranche over leaves already evidenced in v118, so coverage
is expected to stay flat — the gain is RS depth, reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-06)

All 24 range classes of the v118 `classes()` table (derived
2026-12-06 with the repo venv python: exactly 42 classes, 24
range / 18 enumeration — matching the v118 plan §1 probe counts;
every path present in transparent form, type/range identical to
the v109 TenGigabitEthernet values after list-type normalization,
`must=[]` / `when=[]` on every leaf by the v118 class filter):

Delay-normalize / hello / priority / psnp (P391 train):

- `/native/interface/FortyGigabitEthernet/isis/delay/normalize/interval` — 1..16777215
- `/native/interface/FortyGigabitEthernet/isis/delay/normalize/offset` — 1..16777215
- `/native/interface/FortyGigabitEthernet/isis/isis-lan/hello-multiplier-lan/hello-multiplier/value` — 3..1000
- `/native/interface/FortyGigabitEthernet/isis/remote-psnp-delay/number` — 1..10000

TI-LFA metrics (P392 train):

- `/native/interface/FortyGigabitEthernet/isis/fast-reroute/ti-lfa/protection/fast-reroute-tilfa-list/maximum-metric` — 1..4294967295
- `/native/interface/FortyGigabitEthernet/isis/fast-reroute/ti-lfa/protection/fast-reroute-tilfa-list/ti-lfa-maximum-metric` — 1..4294967295
- `/native/interface/FortyGigabitEthernet/isis/ipv6/fast-reroute/ti-lfa/protection/fast-reroute-tilfa-list/maximum-metric` — 1..4294967295
- `/native/interface/FortyGigabitEthernet/isis/ipv6/fast-reroute/ti-lfa/protection/fast-reroute-tilfa-list/ti-lfa-maximum-metric` — 1..4294967295

Tie-break grouping (P393 train):

- `/native/interface/FortyGigabitEthernet/isis/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/downstream` — 1..255
- `/native/interface/FortyGigabitEthernet/isis/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/linecard-disjoint` — 1..255
- `/native/interface/FortyGigabitEthernet/isis/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/lowest-backup-path-metric` — 1..255
- `/native/interface/FortyGigabitEthernet/isis/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/node-protecting` — 1..255

Tie-break paths + priority (P394 train):

- `/native/interface/FortyGigabitEthernet/isis/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/primary-path` — 1..255
- `/native/interface/FortyGigabitEthernet/isis/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/secondary-path` — 1..255
- `/native/interface/FortyGigabitEthernet/isis/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/srlg-disjoint` — 1..255
- `/native/interface/FortyGigabitEthernet/isis/priority/priority-list/value` — 0..127

IPv6 tie-break grouping (P395 train):

- `/native/interface/FortyGigabitEthernet/isis/ipv6/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/downstream` — 1..255
- `/native/interface/FortyGigabitEthernet/isis/ipv6/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/linecard-disjoint` — 1..255
- `/native/interface/FortyGigabitEthernet/isis/ipv6/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/lowest-backup-path-metric` — 1..255
- `/native/interface/FortyGigabitEthernet/isis/ipv6/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/node-protecting` — 1..255

IPv6 tie-break paths + tag (P396 train):

- `/native/interface/FortyGigabitEthernet/isis/ipv6/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/primary-path` — 1..255
- `/native/interface/FortyGigabitEthernet/isis/ipv6/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/secondary-path` — 1..255
- `/native/interface/FortyGigabitEthernet/isis/ipv6/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/srlg-disjoint` — 1..255
- `/native/interface/FortyGigabitEthernet/isis/ipv6/tag` — 1..4294967295

Profiles: P391–P396 train (6 profiles × 4 rules × 15 questions =
360 records), P397/P398 holdout (2 profiles × 4 rules × 15 = 120
records). Profile ids continue the global sequence (…P389/P390
v117 holdout; v118 authored no RS profiles). Every profile targets
four DISTINCT leaves (the v23 P32 collision lesson); no leaf is
reused anywhere in train. All question values lie inside the leaf's
base schema range, so every verdict is decided by the profile
predicate alone. The 18 v118 enumeration classes keep their v118
IV/SR/TE depth only (the authentication-lan mode/options class
keeps IV depth only within SR/TE scope — v118 drops note). Rule
predicates, thresholds and question values are carried from v109
unchanged (the ranges are identical); only the interface list type
in the paths and the profile ids change, so no prompt can collide
with a v109 record (gated by the dedupe check against every earlier
file, as always).

## 2. Reservations (holdout first)

Holdout-v119 is generated BEFORE any train part, from profiles
P397/P398 only (plan §1); their profile ids never appear in
train/dev (asserted in-generator). Reserved holdout pools from
earlier tranches (the 20,220 reserved-list interface facts, the
2,300 reserved-hash non-interface facts) stay holdout-only and are
NOT used here — holdout-v119 reservations are the fresh P397/P398
profile material.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v119** — RS from P397/P398 only, split `held_out_v119`,
   zero prompt overlap against every v1–v118 file, gated
   in-generator.
2. **RS isis-FortyGig** — profiles P391–P396 (part `rs_fisis`).
3. **Finalize** — additions assembly, manifest_v119_addendum with
   strict coverage before/after, BUILD_V119_LOG completion, git
   freeze check on v1–v118 files.

Split quota: RS tranches v23–v117 used quota 24 for the 360-record
RS part (realized train 335 / dev 25); carried unchanged.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V119_LOG.md entry → commit, direct
to main. No "Co-Authored-By: Muse" trailer. Publishing: push to
origin + coverage Pages refresh is authorized (Avinash, 2026-12-02);
the slm.aag1091.com public-log clone is NOT touched in this tranche.
Hugging Face publishing still waits.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson library
  → PM-only. The same absence holds for the modules/classes
  documented in v61/v65/v72/v76/v78/v80/v84/v86/v88/v90/v92/v93/v104
  and the 63 NO-GO FortyGigabitEthernet classes of the v114 plan §1,
  and the isis authentication-lan mode/options class's SR/TE
  after-states (v118). Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v119

With v119 the isis-under-FortyGigabitEthernet subtree has full
IV/SR/TE/RS depth over the v118 probe map (RS over all 24 range
leaves; the 18 enumeration classes keep IV/SR/TE depth only). What
remains: the remaining deferred protocol-under-FortyGig subtrees (ip,
then ipv6 under-FortyGig), the other interface list types,
cross-family compositions tranche 2+, or the held B1 library
extension. Training stays held until Avinash says run it in chat.
