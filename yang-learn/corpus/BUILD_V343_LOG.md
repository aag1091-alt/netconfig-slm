# Corpus v343 build log — LANE B, tranche 340 (RS, Tunnel interface-native profiles, second pass, FULL-SUPPLY / FINAL pass over the eligible supply) — STAGING

Plan: `CORPUS_V343_PLAN.md` (staged in this dir BEFORE any v343
generation). STAGING MODE: all v343 artifacts are staged here and
in `hidden_files/v343probe/`; nothing was written into
`yang-learn/corpus/` and no git commit/push was made — the
coordinator copies the staged files in, re-runs the overlap
checker against the full on-disk corpus, and commits in version
order. RS-only tranche over the v196 Tunnel interface-native
ground — the SECOND and FINAL RS pass over that supply,
FULL-SUPPLY: hand-authored deployment profiles P1491–P1493
train, P1494/P1495 holdout, each rule a declarative predicate
over one of the v196 range classes disjoint from the v197
leaves, 15 questions per rule, verdicts computed by the
in-generator predicate and re-evaluated independently by fresh
checker code. Method: pyang facts only, fresh reserved holdout
first with zero overlap, independent verification per batch,
$0 spend, no training, no Hugging Face publishing, no
coverage/dashboard refresh (staging lane rule).

Supply decision (plan status): assigned supply Tunnel
interface-native (ground v196, first RS pass v197) probed this
run (derive_v343.py in hidden_files/v343probe/, one supply per
probe process; the canonical classes()-based derivation
completed after two OOM-kills from cross-lane memory
contention and agrees exactly with the independent lean
cross-check from the v196 probe result): exactly 40 classes,
36 range / 4 enumeration, 16 SR/TE-eligible, 0 PRE_EXCLUDED;
v197 RS used 25 range leaves; REMAINING ELIGIBLE under the
selection rule (single non-union range, width >= 6) = **10**,
excluded remaining 1 (width<6
`lisp/mobility/dynamic-eid/nbr-proxy-reply/requests`, uint8
0..5, also yangson-dropped in full in v196). Remaining = 10
>= 3, so per the tranche instruction this tranche took the
Tunnel interface-native supply ONLY; ospfv3-under-Tunnel
(ground v198, 75 eligible remaining) was NOT taken and remains
for a future tranche. Every selected class machine-checked in
derive_v343.py / derive_full_out.txt: present in the v196
records, must/when-free, type identical to the wide facts;
highest committed profile id P1469 (v343 takes P1491–P1495;
COORDINATION FLAG: lane C's staged v344 also claims ids from
P1491 — the coordinator must renumber one lane at
integration; v343 prompts are unique regardless).

Supply disclosure (plan §1): the v196 GO supply carries 40
classes (36 range / 4 enumeration); 35 of the 36 range classes
have RS depth after this tranche (25 v197 + 10 here) — this
tranche takes ALL 10 of the classes that remained eligible
under the established selection rule after v197, in
`classes()` table order. Shape: 10 eligible leaves fill two
standard 4-rule train profiles plus one final 2-rule train
profile, so this tranche is 3 train profiles (10 rules) × 15
= 150 RS records and the holdout keeps the standard 2
profiles × 4 rules × 15 = 120 records — no leaf reused and no
ineligible leaf admitted to pad it.

Baseline: train 219,269 / dev 14,095 / holdouts 46,817;
coverage 75,194 raw / 39,780 normalized (97.6% of the 77,026
goal).

## Batch 1 — holdout-v343 (generated FIRST)

Generator: `gen_corpus_v343.py holdout` (in v343probe/).
Reservations: profiles P1494/P1495 only.

- generated **120**: RS 120 (P1494 60 / P1495 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v343 (staged `holdout_v343.jsonl`)
- independent verification `verify_v343_holdout.py`: **120
  checked, 0 errors** (first run clean; re-verified after the
  RS part landed: 120 checked, 0 errors)

Note: `gen_corpus_v343.py`, `verify_v343_common.py`,
`verify_v343_holdout.py` and `verify_v343_rs.py` were written
after the plan was staged and live in hidden_files/v343probe/
(same as the v20–v341 practice of committing generator +
verifiers with batch 1; here they stay in the probe dir per
the staging protocol). The generator was adapted from
gen_corpus_v197.py (disclosed adaptations in
CORPUS_V343_PLAN.md §3) and diffed against it (normalizing the
renamed tokens) before any generation; the only differences
are the intended version/profile/supply/shape/staging changes.
Adapt fixes during bring-up: the profiles-function rename
(_rs_profiles197 → _rs_profiles343) and the stale-token assert
scope (legitimate historical v197 references in the finalize
blocker text are not own-version tokens) — both in adapt.py,
before first generation.

## Batch 2 — RS (`rs_tunnel2`)

Generator: `gen_corpus_v343.py rs_tunnel2`. Profiles
P1491–P1493. Part file kept at v343probe/parts_v343/.

- generated **150**; prompt dedupes **0**
- final **150**: splits train 140 / dev 10 (exactly the split
  predicted in plan §3 for quota 10); verdicts allowed 97 /
  not_allowed 53
- independent verification `verify_v343_rs.py`: **150 checked,
  0 errors** (first run clean)
- holdout re-verified after the train part landed:
  **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: **0** (RS records carry no yangson
  arbitration; base ranges are pyang facts from the v196
  classes() table)
- prompt dedupes: **0** (holdout 0, RS 0)
- relabels: 0; padding: none
- IV / SR/TE / PM / PV: not generated in this tranche — RS
  only; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize (staging form)

- additions: train +140 / dev +10; holdout-v343 120
  (staged `train_v343_additions.jsonl`,
  `dev_v343_additions.jsonl`, `holdout_v343.jsonl`)
- final fresh checker on the staged deliverables
  (`check_staged.py`: verdict re-evaluation + profile/split
  fields + zero overlap vs the full prior corpus, the staged
  holdout and each other; addition ids partition the RS part
  ids exactly): staged_train_v343 **140 checked, 0 errors**;
  staged_dev_v343 **10 checked, 0 errors**
- corpus total after v343 (on integration): **train 219,409**
  / dev 14,105 / holdouts 46,937
- coverage (strict, v3_coverage.py accounting): before v343
  75,194 raw / 39,780 normalized → after v343 additions
  **75,194 raw / 39,780 normalized** (flat — every RS
  rule-target leaf was already evidenced by v196; 97.6% of
  the 77,026 goal). Carried flat in the staged manifest per
  the staging protocol (no coverage refresh in this lane);
  the coordinator recomputes at integration. This tranche's
  gain is RS depth over 10 further classes, reported as such.
- manifest: `manifest_v343_addendum.json` (staged in this dir)
- git freeze check: not applicable in staging mode — no
  corpus file was written by this build (all v343 work in the
  staging dir + v343probe/); verified by the staging dir
  listing.
- MILESTONE: with v343 the Tunnel interface-native tree has
  RS depth over 35 of its 36 v196 range classes cumulatively
  (25 in v197, 10 here), and the eligible RS supply of that
  tree under the established selection rule is EXHAUSTED.
  What remains on this supply: the width<6
  `lisp/mobility/dynamic-eid/nbr-proxy-reply/requests` range
  class (no records in any family — yangson-dropped in full
  in v196) and the 4 enumeration classes (v196 IV/SR/TE depth
  only). Next in lane B's family group: ospfv3-under-Tunnel
  (75 eligible classes remaining), then the remaining Tunnel
  protocol subtrees, Virtual-Template and Vlan.
  Blockers unchanged (B1, VRF_DEF_MUST, PCS_PARENT_MUST,
  NO_RENDERER); reserved pools stay holdout-only; no
  training launched in this generation tranche, $0 spend.
  Corpus growth since the last trained snapshot (v270,
  195,635 train): +23,774 train records (on integration).
