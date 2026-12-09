# Corpus v184 build log — DEPTH tranche 181 (IV + SR/TE, Dialer/ipv6)

Plan: `yang-learn/CORPUS_V184_PLAN.md` (commit 7320c7ab6, committed
BEFORE any v184 generation). Built 2026-12-09 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v178 completed the Dialer interface-native subtrees
(6 GO classes, IV only) and v179 their RS profiles; v180/v181
took the ospfv3-under-Dialer subtree (103 GO classes, IV/SR/TE +
RS); v182/v183 took the ip-under-Dialer subtree (17 GO classes,
IV/SR/TE + RS); this tranche takes the LAST of the protocol
subtrees v178 deferred — **ipv6 under Dialer** (11 GO classes in
the v178 probe supply). RS profiles over these classes are
deferred to v185. This tranche launches NO training, spends $0,
and publishes nothing to Hugging Face — its records land in
later snapshots.

Generator: `gen_corpus_v184.py` (adapted from gen_corpus_v182.py;
disclosed adaptations in CORPUS_V184_PLAN.md §3: scope subtree
ip → ipv6 (SCOPE_SUBTREE = "ipv6", the v166/v180/v182 mechanism),
class-count assertions 17/15 → 11/10, part names
iv_dialerip/srte_dialerip → iv_dialeripv6/srte_dialeripv6,
holdout IP 10.182.0.1 → 10.184.0.1, finalize base-file set
extended through v183, RS deferral v183 → v185, tranche
179 → 181). The adapted generator was diffed against
gen_corpus_v182.py (normalizing the renamed tokens) before any
generation: the only differences are the intended
version/scope/count changes above. The class derivation was
run pre-generation as a confirmation count on 2026-12-09
(in-memory derivation from the transformed v182 generator;
derive_v184.py + derive_out.txt in hidden_files/v184probe/):
exactly 11 classes (9 range / 2 enumeration), 10
SR/TE-eligible, 0 PRE_EXCLUDED — matching the v178 probe's
ipv6-subtree GO count. No generator bring-up fixes were needed.

Baseline (counted on disk 2026-12-09, manifest accounting):
train 162,315 / dev 9,045 / holdouts 27,925; coverage 75,154 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — holdout-v184 (`holdout`)

Generator: `gen_corpus_v184.py holdout`. Reservations: interface
name 24 + holdout IP 10.184.0.1 only (plan §2).

- generated **42** (IV 22 / SR 10 / TE 10); yangson drops **0**
  (IV 0, SR/TE 0); prompt overlap dropped **0**
- final **42**: split `held_out_v184`
- independent verification `verify_v184_holdout.py`: **42 checked,
  0 errors** (first run clean)

## Batch 2 — IV (`iv_dialeripv6`)

Generator: `gen_corpus_v184.py iv_dialeripv6`. IV over all 11 classes.

- generated **89**; yangson drops **0**; prompt dedupes **0**
- final **89**: splits train 57 / dev 32; verdicts invalid 40 /
  valid 49
- independent verification `verify_v184_iv.py`: **89 checked,
  0 errors** (first run clean)

## Batch 3 — SR/TE (`srte_dialeripv6`)

Generator: `gen_corpus_v184.py srte_dialeripv6`. SR/TE over the 10
eligible classes only. (First invocation was interrupted by a
runtime restart after its instance files were written but before
the part file landed; the batch was re-run — deterministic,
batch-guarded by the absent part file — and completed cleanly.)

- generated **80**; yangson drops **0**; prompt dedupes **0**
- final **80**: splits train 54 / dev 26; families
  state_reconstruction 40 / typed_edit 40
- independent verification `verify_v184_srte.py`: **80 checked,
  0 errors** (first run clean); holdout re-verified after the
  train parts landed: **42 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: **0** across all batches (IV 0, SR/TE 0,
  holdout IV 0, holdout SR/TE 0)
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS Dialer/ipv6
  profiles deferred to v185; PM breadth exhausted at v21;
  PV NO_RENDERER

## Finalize

- additions: train +111 / dev +58; holdout-v184 42
- corpus total after v184: **train 162,426** / dev 9,103 /
  holdouts 27,967
- coverage (strict, v3_coverage.py): before v184 75,154 raw /
  39,775 normalized → after v184 additions **75,161 raw /
  39,775 normalized** (+7 raw / flat normalized — the seven
  first-direct-evidence raw leaves are Dialer-concrete forms of
  normalized paths already evidenced under other interface
  types; 97.6% of the 77,026 goal by raw count)
- manifest: `corpus/manifest_v184_addendum.json`
- git freeze check: no v1–v183 corpus file modified by this
  build (all v184 work in new files)
- MILESTONE: with v184 the ipv6-under-Dialer subtree has full
  IV/SR/TE depth over the v178 probe map, and with it every
  Dialer protocol subtree (ospfv3 v180, ip v182, ipv6 v184) has
  IV/SR/TE depth. Next frontier: RS profiles over the
  ipv6-under-Dialer classes (v185), then the remaining
  non-reserved interface list types. Blockers unchanged (B1,
  VRF_DEF_MUST, NO_RENDERER); reserved pools stay holdout-only;
  training held, $0 spend.
