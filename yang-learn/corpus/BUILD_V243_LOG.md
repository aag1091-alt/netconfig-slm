# Corpus v243 build log — DEPTH tranche 240 (RS, ucse interface-native profiles)

Plan: `yang-learn/CORPUS_V243_PLAN.md` (commit 2ca7e59e7,
committed BEFORE any v243 generation). Built 2026-12-12 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v242 supplied IV/SR/TE depth over the 68
ucse interface-native GO classes; this tranche supplies
their RS profiles (deferred from v242, the v236→v237 pattern).
This tranche launches NO training, spends $0, and publishes
nothing to Hugging Face — its records land in later snapshots.

Generator: `gen_corpus_v243.py` (adapted from gen_corpus_v237.py;
disclosed adaptations in CORPUS_V243_PLAN.md §3: scope
VirtualPortGroup → ucse, supply v236 → v242, profile ids
P855–P860/P861/P862 → P879–P884/P885/P886, part name
rs_vpg → rs_ucse, finalize base-file set
extended through v242, coverage dir v237cov → v243cov, tranche
234 → 240, RS precedent lists extended through v241, finalize
blocker text updated for the v242 ucse supply, and the profile
definitions replaced wholesale with the §1 ucse definitions
over the 24 RS-targeted leaves — the backup / carrier-delay /
plim leaves and question values carried from v237 where the
ranges are identical, new values authored for the
switchport-config leaves). The adapted generator was diffed against
gen_corpus_v237.py (normalizing the renamed tokens) before any
generation: the only differences are the intended
version/scope/profile changes above (the three adapted verifiers
diffed identically clean). The class derivation was re-run
pre-generation on 2026-12-12 (derive_v243.py + derive_out.txt in
hidden_files/v243probe/): exactly 68 interface-native classes
(47 range / 21 enumeration, 37 SR/TE-eligible), all 24 chosen
paths present in the v242 classes() table AND in the v242
records, ranges identical, must/when-free by the v242 class
filter. All files passed py_compile before any generation.

Baseline (counted on disk 2026-12-12, manifest accounting):
train 188,040 / dev 11,379 / holdouts 35,705; coverage 75,189 raw
/ 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v243 (generated FIRST)

Generator: `gen_corpus_v243.py holdout`. Reservations:
RS profiles P885/P886 only.

- generated **120**: RS 120 (P885 60 / P886 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v243
- independent verification `verify_v243_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v243.py`, `verify_v243_common.py`,
`verify_v243_holdout.py` and `verify_v243_rs.py` were written
after the plan commit 2ca7e59e7 and are committed with this batch
(same as v20–v242 practice); no v243 generation preceded the plan
commit.

## Batch 2 — RS (`rs_ucse`)

Generator: `gen_corpus_v243.py rs_ucse`. Profiles P879–P884.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts
  allowed 172 / not_allowed 188
- independent verification `verify_v243_rs.py`: **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  RS train part landed: **120 checked, 0 errors**
