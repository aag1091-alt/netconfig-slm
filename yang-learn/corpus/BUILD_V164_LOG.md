# Corpus v164 build log — DEPTH tranche 161 (IV + SR/TE, AppGigabitEthernet interface-native subtrees)

Plan: `yang-learn/CORPUS_V164_PLAN.md` (commit 50d239307, committed
BEFORE any v164 generation). Built 2026-12-08 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v163 completed the FastEthernet interface-type map;
this tranche opens the next interface list type,
AppGigabitEthernet, scoped to the interface-native subtrees only —
the protocol subtrees (ospfv3/isis/ip/ipv6, 191 GO classes) are
deferred to their own tranches, and RS is deferred to v165.

Generator: `gen_corpus_v164.py` (adapted from gen_corpus_v154.py;
disclosed adaptations in CORPUS_V164_PLAN.md: list type
FastEthernet → AppGigabitEthernet in all paths, part naming
fe → age, version ids v154 → v164, holdout IP 10.154.0.1 →
10.164.0.1, tranche 151 → 161, class-count assertions CARRIED at
the v154 values (113 classes / 77 SR/TE-eligible — the v164
probe's native counts are identical), the NO_GO set replaced
with the v164 probe's 63 NO-GO classes (identical to v154's
after list-type renaming, verified by direct set comparison of
probe_v164_result.json against probe_v154_result.json: GO diff
∅, NO-GO diff ∅, all native type/range texts identical),
finalize base-file set extended with the v154–v163 additions,
NO-GO comment and blocker text updated with the v164 probe
numbers (367 candidates, 304 GO / 63 NO-GO / 1 PRE_EXCLUDED)).
The adapted generator was diffed against gen_corpus_v154.py
(normalizing the renamed tokens) before any generation: the only
differences are the intended version/scope/count changes above
and the rewritten NO-GO provenance comment. Rule logic, value
derivations and split quotas are carried unchanged.

Baseline (counted on disk 2026-12-08, manifest accounting):
train 152,865 / dev 8,291 / holdouts 25,121; coverage 75,143 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — holdout-v164 (generated FIRST)

Generator: `gen_corpus_v164.py holdout`. Reservations: interface
name 1/0/24 only, holdout IP 10.164.0.1.

- generated **380**: IV 226 / SR 77 / TE 77
- yangson drops **0** (IV 0, SR/TE 0); prompt-overlap drops **0**
- final **380**: split held_out_v164
- independent verification `verify_v164_holdout.py`: **380
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v164.py`, `verify_v164_holdout.py`,
`verify_v164_iv.py`, `verify_v164_srte.py` and
`verify_v164_common.py` were written after the plan commit
50d239307 and are committed with this batch (same as v154
practice); no v164 generation preceded the plan commit.

## Batch 2 — IV (`iv_age`)

Generator: `gen_corpus_v164.py iv_age`. All 113 classes.

- generated **907**; yangson drops **0**; prompt dedupes **0**
- final **907**: splits train 880 / dev 27; verdicts invalid
  398 / valid 509 (the v154 verdict counts exactly; the split
  differs from v154's 877 / 30 only through the hash-ordered
  dev quota over the renamed v164 scenario groups)
- independent verification `verify_v164_iv.py`: **907 checked,
  0 errors** (first run clean); holdout re-verified in the
  finalize cross-checks below

## Batch 3 — SR/TE (`srte_age`)

Generator: `gen_corpus_v164.py srte_age`. The 77 eligible
classes only.

- generated **616**; yangson drops **0**; prompt dedupes **10**
  (cross-variant prompt collisions of the established kind —
  identical scenario prompts generated from different variant
  pairs; dropped, never relabeled — the same count as v154)
- final **606**: SR 303 / TE 303; splits train 580 / dev 26
- independent verification `verify_v164_srte.py` (incl.
  independent apply-check): **606 checked, 0 errors** (first
  run clean)

Note: the first srte_age invocation in this run was killed by
an external 280 s timeout wrapper before it wrote any part
file (verified: no srte_age.jsonl, no process, no partial
state); the batch was re-run once without the wrapper and
completed as above. No records were generated twice — the
killed run wrote nothing.
