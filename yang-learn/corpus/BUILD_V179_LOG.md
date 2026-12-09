# Corpus v179 build log — DEPTH tranche 176 (RS, Dialer profiles)

Plan: `yang-learn/CORPUS_V179_PLAN.md` (commit ae6eaeff7, committed
BEFORE any v179 generation). Built 2026-12-09 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v178 completed IV depth over the Dialer
interface-native subtrees (6 GO classes; SR/TE empty by
construction) and deferred RS to this tranche; this tranche
supplies that RS over all 6 in-scope range leaves. This tranche
launches NO training, spends $0, and publishes nothing to Hugging
Face — its records land in later snapshots.

Generator: `gen_corpus_v179.py` (adapted from gen_corpus_v177.py;
disclosed adaptations in CORPUS_V179_PLAN.md §1–§3: scope
ATM → Dialer, source-path table replaced with the 6 v178-table
RS-targeted range leaves (the whole in-scope supply), profiles
P623–P628/P629/P630 → P631–P636/P637/P638 with new authored
predicates, part name rs_atm → rs_dialer, finalize base-file set
extended with the v177–v178 additions, probe references v176 →
v178, tranche 174 → 176). The adapted generator was diffed against
gen_corpus_v177.py (normalizing the renamed tokens) before any
generation: the only differences are the intended
version/scope/profile changes above. The class derivation was
run pre-generation as a confirmation count on 2026-12-09:
exactly 6 classes (6 range / 0 enumeration) — identical to the
v178 plan §1 in-scope list; all 6 RS-targeted paths present,
ranges identical, must/when-free, PRE_EXCLUDED empty. No
generator bring-up fixes were needed; all files passed
py_compile before any generation.

Baseline (counted on disk 2026-12-09, manifest accounting):
train 159,736 / dev 8,864 / holdouts 27,169; coverage 75,154 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — holdout-v179 (generated FIRST)

Generator: `gen_corpus_v179.py holdout`. Reservations: RS
profiles P637/P638 only — never in any train record (asserted
in-generator).

- generated **120 final**: RS 120 (split held_out_v179)
- prompt-overlap drops **0**
- independent verification `verify_v179_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v179.py`, `verify_v179_holdout.py`,
`verify_v179_rs.py` and `verify_v179_common.py` were written
after the plan commit ae6eaeff7 and are committed with this
batch (same as v20–v178 practice); no v179 generation preceded
the plan commit.

## Batch 2 — RS (`rs_dialer`)

Generator: `gen_corpus_v179.py rs_dialer`. Profiles P631–P636.

- generated **360**; prompt dedupes **0** → **360 final**:
  splits train 335 / dev 25; verdicts allowed 231 / not_allowed
  129
- independent verification `verify_v179_rs.py`: **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  RS batch landed: **120 checked, 0 errors**

## Finalize

- additions: train +335 / dev +25; holdout-v179 120
- corpus total after v179: **train 160,071** / dev 8,889 /
  holdouts 27,289
- coverage (strict, v3_coverage.py): before v179 75,154 raw /
  39,775 normalized → after v179 additions **75,154 raw /
  39,775 normalized** (flat by design — every RS rule-target
  leaf was already evidenced by v178; 97.5% of the 77,026 goal)
- manifest: `corpus/manifest_v179_addendum.json`
- git freeze check: no v1–v178 corpus file modified by this
  build (all v179 work in new files)
- MILESTONE: with v179 the Dialer interface-native subtrees
  have full IV/RS depth over the v178 probe map (RS over all 6
  in-scope range leaves; SR/TE empty by construction in v178).
  Next frontier: the deferred Dialer protocol subtrees (ospfv3
  first, then ip/ipv6 — 131 GO classes), then the remaining
  non-reserved interface list types. Blockers unchanged (B1,
  VRF_DEF_MUST, NO_RENDERER); reserved pools stay holdout-only;
  training held, $0 spend.
