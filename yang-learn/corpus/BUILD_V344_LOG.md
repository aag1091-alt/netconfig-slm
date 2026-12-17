# Corpus v344 build log — DEPTH tranche 341 (RS, ospfv3-under-Loopback profiles, second pass, FULL-SUPPLY / FINAL pass over the eligible supply) — STAGED (lane C, parallel-lane staging mode)

Plan: `CORPUS_V344_PLAN.md` in this staging dir (written BEFORE
any v344 generation; staged, not committed by this lane — the
coordinator copies the staged files into the repo, re-runs the
overlap checker against the full on-disk corpus, and commits in
version order). RS-only tranche over the v228
ospfv3-under-Loopback ground — the SECOND and FINAL RS pass over
that supply, FULL-SUPPLY: hand-authored deployment profiles
P1496–P1514 train, P1515/P1516 holdout, each rule a declarative
predicate over one of the v228 range classes disjoint from the
v229 leaves, 15 questions per rule, verdicts computed by the
in-generator predicate and re-evaluated independently by fresh
checker code. Method: pyang facts only, fresh reserved holdout
first with zero overlap, independent verification per batch,
$0 spend, no training, no Hugging Face publishing, NO dashboard /
coverage refresh (staging mode). Supply selection (plan status):
ospfv3-under-Loopback (ground v228, first RS pass v229) is this
lane's first supply; the probe this run (probe_one.py in
hidden_files/v344probe/, one supply per process) reports exactly
103 classes, 99 range / 4 enumeration, 67 SR/TE-eligible, 0
PRE_EXCLUDED, v229 used 24 range classes, REMAINING_ELIGIBLE 75,
0 excluded under the selection rule. Derivation: the combined
single-process derive was OOM-killed twice under parallel-lane
memory contention, so the derivation was split into the probe
process (classes()) and a light facts process
(derive_v344b.py): all 75 selected paths present in the wide
facts with identical types, must/when-free, present in the v228
train/dev/holdout records, none among the 24 v229 RS leaves,
relative selection identical in order to the v340 selection,
ALL_CLASSES_OK True (derive_out.txt in hidden_files/v344probe/).
Supply disclosure (plan §1): the v228 GO supply carries 103
classes (99 range / 4 enumeration); 99 of the 99 range classes
have RS depth after this tranche (24 v229 + 75 here) — this
tranche takes ALL 75 of the classes that remained eligible under
the established selection rule (single range, width ≥6) after
v229, in `classes()` table order; the 4 enumeration classes keep
their v228 IV/SR/TE depth. Shape: 75 eligible leaves fill
eighteen standard 4-rule train profiles plus one final 3-rule
train profile, so this tranche is 19 train profiles (75 rules)
× 15 = 1,125 RS records and the holdout keeps the standard
2 profiles × 4 rules × 15 = 120 records — no leaf reused and no
ineligible leaf admitted to pad it.

Baseline: train 219,269 / dev 14,095 / holdouts 46,817; coverage
75,194 raw / 39,780 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v344 (generated FIRST)

Generator: `gen_corpus_v344.py holdout` (in
hidden_files/v344probe/). Reservations: profiles P1515/P1516 only.

- generated **120**: RS 120 (P1515 60 / P1516 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v344, written directly to the
  staging dir (`holdout_v344.jsonl`)
- independent verification `verify_v344_holdout.py`: **120
  checked, 0 errors** (first run clean after one adaptation fix:
  the staged verifiers' `STAGING`/`LOCAL` imports from the common
  module were patched in before the first successful run; no
  generation preceded the plan)

Note: `gen_corpus_v344.py`, `verify_v344_common.py`,
`verify_v344_holdout.py` and `verify_v344_rs.py` were written
after the plan and live in hidden_files/v344probe/ (staging
mode: nothing is written into yang-learn/). The generator was
adapted from gen_corpus_v340.py (disclosed adaptations in
CORPUS_V344_PLAN.md §3, implemented by adapt.py in
hidden_files/v344probe/) and diffed against it (normalizing the
renamed tokens) before any generation; the only differences are
the intended version/profile/supply/shape and staging-path
changes.

## Batch 2 — RS (`rs_loopbackospf`)

Generator: `gen_corpus_v344.py rs_loopbackospf`. Profiles
P1496–P1514. Part file in hidden_files/v344probe/parts_v344/.

- generated **1,125**; prompt dedupes **0**
- final **1,125**: splits train 1,050 / dev 75 (exactly the
  split predicted in plan §3 for quota 75); verdicts allowed
  724 / not_allowed 401
- independent verification `verify_v344_rs.py`: **1,125
  checked, 0 errors** (first run clean)
- holdout re-verified after the train part landed, and again
  after finalize against the staged additions: **120 checked,
  0 errors** both times; RS re-verified after finalize:
  **1,125 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: **0** (RS records carry no yangson arbitration;
  base ranges are pyang facts from the v228 classes() table)
- prompt dedupes: **0** (holdout 0, RS 0)
- relabels: 0; padding: none
- IV / SR/TE / PM / PV: not generated in this tranche — RS
  only; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize

- additions (staged): train +1,050 / dev +75; holdout-v344 120
- corpus total after v344 (projected, once the coordinator
  copies the staged files in): **train 220,319** / dev 14,170 /
  holdouts 46,937
- coverage (strict, v3_coverage.py accounting, computed by the
  staged finalize against the on-disk corpus plus the staged
  additions): before v344 75,194 raw / 39,780 normalized → after
  v344 additions **75,194 raw / 39,780 normalized** (flat —
  every RS rule-target leaf was already evidenced by v228;
  97.6% of the 77,026 goal). This tranche's gain is RS depth
  over 75 further classes, reported as such. The public coverage
  data / dashboard refresh is NOT done by this lane (staging
  mode; the coordinator handles it).
- manifest: `manifest_v344_addendum.json` (this staging dir)
- git freeze check: no v1–v341 corpus file modified by this
  build (read-only check: `git status` over yang-learn/corpus/
  shows no modified files from this lane; all v344 work is in
  the staging dir and hidden_files/v344probe/)
- MILESTONE: with v344 the ospfv3-under-Loopback tree has RS
  depth over 99 of its 99 v228 range classes cumulatively
  (24 in v229, 75 here), and the eligible RS supply of that
  tree under the established selection rule is EXHAUSTED. What
  remains on this supply: the 4 enumeration classes (v228
  IV/SR/TE depth only). The next supply in this lane's order is
  Loopback's remaining subtrees in first-pass order (isis-under-
  Loopback, then ip-under-Loopback, ipv6-under-Loopback), then
  VirtualPortGroup; L2LISP-subinterface / MFR-subinterface
  remain blocked (companion parents are reserved holdout lists).
  Blockers unchanged (B1, VRF_DEF_MUST, PCS_PARENT_MUST,
  NO_RENDERER); reserved pools stay holdout-only; no training
  launched in this generation tranche, $0 spend. Corpus growth
  since the last trained snapshot (v270, 195,635 train):
  +24,684 train records (projected, including this tranche).
