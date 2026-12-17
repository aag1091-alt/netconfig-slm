# Corpus v342 build log — DEPTH tranche 339 (RS, ospfv3-under-Dialer profiles, second pass, FULL-SUPPLY / FINAL pass over the eligible supply) — LANE A, STAGING MODE

Plan: staging `CORPUS_V342_PLAN.md` (written BEFORE any v342
generation). STAGING MODE: every v342 artifact is in the lane-a
staging dir or in `hidden_files/v342probe/`; NOTHING was written
into `yang-learn/corpus/` and no git commit/push was made by
this lane — the coordinator copies the staged files in, re-runs
the overlap checker against the full on-disk corpus, and
commits in version order. RS-only tranche: hand-authored
deployment profiles P1470–P1488 train, P1489/P1490 holdout, each
rule a declarative predicate over one of the v180 range classes
disjoint from the v181 leaves, 15 questions per rule, verdicts
computed by the in-generator predicate and re-evaluated
independently by fresh checker code. Method: pyang facts only,
fresh reserved holdout first with zero overlap, independent
verification per batch, $0 spend, no training, no Hugging Face
publishing, no dashboard/coverage refresh.

## Supply selection (plan §Supply taken)

ASSIGNED supply Dialer interface-native (ground v178, first RS
pass v179) was probed FIRST and is EXHAUSTED: exactly 6 classes
(6 range / 0 enumeration), all 6 eligible under the selection
rule and all 6 RS-covered by v179, REMAINING_ELIGIBLE 0 —
machine-checked three ways, all agreeing: native_check.py
(NATIVE_ALL_OK True), the full derive_v342.py native run
(derive_native_out.txt: DERIVED 6, USED_RS 6, REMAINING 0,
ALL_CLASSES_OK True), and the v178/v179/v180 plan accounting.
(The frontier inventory's ~81-class estimate for that row was
estimate-tier and is superseded.) This tranche therefore took
the NEXT supply in the lane's order, ospfv3-under-Dialer
(ground v180, first RS pass v181), per the tranche instruction.
Derivation for the taken supply (derive_v342.py ospfv3 run,
derive_out.txt, plus the independent probe_one-method frontier
probe — both agree): exactly 103 classes, 99 range / 4
enumeration, 67 SR/TE-eligible, 0 PRE_EXCLUDED; v181 used 24
range classes; REMAINING_ELIGIBLE 75, EXCLUDED_REMAINING 0;
ALL_CLASSES_OK True; the 75 selected relative paths are
identical, in order, to the v340 selection over the
AppGigabitEthernet counterpart supply, and to the generator's
75 P_* constants (MATCH_ORDER True). Highest committed profile
id before this tranche: P1469 (derive scan), so v342 uses
P1470–P1488 train / P1489/P1490 holdout.
Supply disclosure: 99 of the 99 v180 range classes have RS
depth after this tranche (24 v181 + 75 here); the 4 enumeration
classes keep their v180 IV/SR/TE depth. Shape: 75 eligible
leaves fill eighteen standard 4-rule train profiles plus one
final 3-rule train profile = 1,125 RS records; holdout keeps
the standard 2 profiles × 4 rules × 15 = 120 records — no leaf
reused and no ineligible leaf admitted to pad it.
Derivation tooling note: the first two derive attempts were
OOM-killed under parallel-lane memory contention (four lanes
probing at once); the derivation was completed via
single-load-per-process runs as disclosed in the plan, and both
full derives finished cleanly before finalize.

Baseline: train 219,269 / dev 14,095 / holdouts 46,817;
coverage 75,194 raw / 39,780 normalized (97.6% of the 77,026
goal).

## Batch 1 — holdout-v342 (generated FIRST)

Generator: `gen_corpus_v342.py holdout` (in v342probe/).
Reservations: profiles P1489/P1490 only.

- generated **120**: RS 120 (P1489 60 / P1490 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v342, staged at
  `staging/lane-a/v342/holdout_v342.jsonl`
- independent verification `verify_v342_holdout.py`: **120
  checked, 0 errors** (first run clean; re-verified after the
  RS part landed: 120 checked, 0 errors)

Generator/verifier provenance: `gen_corpus_v342.py`,
`verify_v342_common.py`, `verify_v342_holdout.py` and
`verify_v342_rs.py` were adapted from the v340 generator/
verifiers by `adapt.py` in hidden_files/v342probe/ (disclosed
adaptations in the plan §3, including the staging output-path
adaptations) after the plan was written and before any
generation; the adapted generator compiles clean and its 75
path constants match the machine-checked remaining set in
order. No adaptation fixes were needed during bring-up.

## Batch 2 — RS (`rs_dialerospf`)

Generator: `gen_corpus_v342.py rs_dialerospf`. Profiles
P1470–P1488. Part file staged in v342probe/parts_v342/.

- generated **1,125**; prompt dedupes **0**
- final **1,125**: splits train 1,050 / dev 75 (exactly the
  split predicted in plan §3 for quota 75); verdicts allowed
  724 / not_allowed 401
- independent verification `verify_v342_rs.py`: **1,125
  checked, 0 errors** (first run clean)
- holdout re-verified after the train part landed: **120
  checked, 0 errors**

## Drops summary (whole build)

- yangson drops: **0** (RS records carry no yangson
  arbitration; base ranges are pyang facts from the v180
  classes() table)
- prompt dedupes: **0** (holdout 0, RS 0)
- relabels: 0; padding: none
- IV / SR/TE / PM / PV: not generated in this tranche — RS
  only; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize (staging)

- additions staged: train +1,050 / dev +75; holdout-v342 120
- staged files: `train_v342_additions.jsonl`,
  `dev_v342_additions.jsonl`, `holdout_v342.jsonl`,
  `manifest_v342_addendum.json`, `CORPUS_V342_PLAN.md`, this
  log — all in `hidden_files/continuous-gen/staging/lane-a/v342/`
- corpus total after v342 (when the coordinator lands the
  staged files): **train 220,319** / dev 14,170 / holdouts
  46,937
- coverage: NOT recomputed in staging mode (no coverage
  refresh per the tranche instruction); flat by construction
  at **75,194 raw / 39,780 normalized** — every RS rule-target
  leaf was already evidenced by v180; the manifest carries the
  flat baseline values with an explicit not-recomputed note.
  This tranche's gain is RS depth over 75 further classes,
  reported as such.
- independent staged-files checker `verify_v342_staged.py`
  (fresh code, run on the final staged deliverables): staged
  counts train 1,050 / dev 75 / holdout 120;
  staged_train_dev **1,125 checked, 0 errors**; staged_holdout
  **120 checked, 0 errors** — zero prompt overlap vs every
  on-disk corpus file and mutual disjointness of the three
  staged files verified.
- freeze check: no v1–v341 corpus file was written by this
  build (all v342 work in the staging dir + v342probe/; the
  generator's corpus access is read-only dedupe).
- manifest note: the generator's internal corpus-string frozen
  bound (v339) was corrected to v341 in the staged manifest
  itself post-finalize; no other manifest field was touched.
- MILESTONE: with v342 the ospfv3-under-Dialer tree has RS
  depth over ALL 99 of its 99 v180 range classes cumulatively
  (24 in v181, 75 here), and the eligible RS supply of that
  tree under the established selection rule is EXHAUSTED. The
  assigned Dialer interface-native supply was already exhausted
  by v179. What remains in this lane's family group: ip-under-
  Dialer and ipv6-under-Dialer are document-exact 0 in the
  frontier inventory (v183/v185 first passes used all eligible
  classes), so the Dialer family's eligible RS frontier is
  closed; the lane's next family is Port-channel.
  L2LISP-subinterface / MFR-subinterface remain blocked
  (companion parents are reserved holdout lists). Blockers
  unchanged (B1, VRF_DEF_MUST, PCS_PARENT_MUST, NO_RENDERER);
  reserved pools stay holdout-only; no training launched, $0
  spend.
