# Corpus v154 build log — DEPTH tranche 151 (IV + SR/TE, FastEthernet interface-native subtrees)

Plan: `yang-learn/CORPUS_V154_PLAN.md` (commit 959188e9, committed
BEFORE any v154 generation). Built 2026-12-08 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v153 completed the FourHundredGigE interface-type
map; this tranche opens the next interface list type,
FastEthernet, scoped to the interface-native subtrees only —
the protocol subtrees (ospfv3/isis/ip/ipv6, 191 GO classes) are
deferred to their own tranches, and RS is deferred to v155.

Generator: `gen_corpus_v154.py` (adapted from gen_corpus_v144.py;
disclosed adaptations in CORPUS_V154_PLAN.md: list type
FourHundredGigE → FastEthernet in all paths, part naming
400g → fe, version ids v144 → v154, holdout IP 10.144.0.1 →
10.154.0.1, tranche 141 → 151, class-count assertions updated
to the v154 probe's native counts (113 classes / 77
SR/TE-eligible; v144 was 111 / 75 — the difference is the 2 cts
GO classes present under FastEthernet), the NO_GO set replaced
with the v154 probe's 63 NO-GO classes, finalize base-file set
extended with the v144–v153 additions, NO-GO comment and blocker
text updated with the v154 probe numbers (367 candidates,
304 GO / 63 NO-GO / 1 PRE_EXCLUDED)). The adapted generator was
diffed against gen_corpus_v144.py (normalizing the renamed
tokens) before any generation: the only differences are the
intended version/list-type/count/NO-GO changes above (the two
isis metric-fallback NO-GO entries differ only in set order).
Rule logic, value derivations and split quotas are carried
unchanged.

Baseline (counted on disk 2026-12-08, manifest accounting):
train 147,366 / dev 7,899 / holdouts 23,513; coverage 75,134 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — holdout-v154 (generated FIRST)

Generator: `gen_corpus_v154.py holdout`. Reservations: interface
name 1/0/24 only, holdout IP 10.154.0.1.

- generated **380**: IV 226 / SR 77 / TE 77
- yangson drops **0** (IV 0, SR/TE 0); prompt-overlap drops **0**
- final **380**: split held_out_v154
- independent verification `verify_v154_holdout.py`: **380
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v154.py`, `verify_v154_holdout.py`,
`verify_v154_iv.py`, `verify_v154_srte.py` and
`verify_v154_common.py` were written after the plan commit
959188e9 and are committed with this batch (same as v144
practice); no v154 generation preceded the plan commit.

## Batch 2 — IV (`iv_fe`)

Generator: `gen_corpus_v154.py iv_fe`. All 113 classes.

- generated **907**; yangson drops **0**; prompt dedupes **0**
- final **907**: splits train 877 / dev 30; verdicts invalid
  398 / valid 509
- independent verification `verify_v154_iv.py`: **907 checked,
  0 errors** (first run clean); holdout re-verified in the
  finalize cross-checks below

## Batch 3 — SR/TE (`srte_fe`)

Generator: `gen_corpus_v154.py srte_fe`. The 77 eligible
classes only.

- generated **616**; yangson drops **0**; prompt dedupes **10**
  (cross-variant prompt collisions of the established kind —
  identical scenario prompts generated from different variant
  pairs; dropped, never relabeled — the same count as v144/v134)
- final **606**: SR 303 / TE 303; splits train 580 / dev 26
- independent verification `verify_v154_srte.py` (incl.
  independent apply-check): **606 checked, 0 errors** (first
  run clean)

