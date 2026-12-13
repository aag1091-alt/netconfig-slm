# Corpus v265 build log — DEPTH tranche 262 (RS, Vif profiles)

Plan: `yang-learn/CORPUS_V265_PLAN.md` (commit 8f8b839d3,
committed BEFORE any v265 generation). Built 2026-12-13 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v264 supplied IV depth over the 6
interface-native GO classes of the Vif tree (SR/TE empty by
construction) and deferred RS to this tranche (the v258→v259
pattern). This tranche supplies that RS over the same 6 classes:
hand-authored profiles P967–P972 train, P973/P974 holdout. This
tranche launches NO training, spends $0, and publishes nothing to
Hugging Face — its records land in later snapshots.

Generator: `gen_corpus_v265.py` (adapted from
gen_corpus_v259.py; disclosed adaptations in
CORPUS_V265_PLAN.md §3: scope Multilink → Vif, version v259 →
v265, supply v258 → v264, profile ids P943–P948/P949/P950 →
P967–P972 train / P973/P974 holdout, part name rs_multilink →
rs_vif, finalize base-file set extended through v264, coverage
dir v259cov → v265cov, tranche 256 → 262, RS precedent lists
extended through v263, finalize blocker text updated for the
v264 probe (32 candidates, 27 GO / 5 NO-GO, 21 ip/ipv6 GO
deferred)). The adapted generator was diffed against
gen_corpus_v259.py (normalizing the renamed tokens) before any
generation: the only differences are the intended
version/scope/profile changes above (the adapted verifiers
diffed identically clean in kind). The class derivation was
re-run pre-generation on 2026-12-13 (derive_v265.py +
derive_out.txt in hidden_files/v265probe/): exactly 6 classes
(6 range / 0 enumeration), all 6 present in the v264 records
with ranges identical to plan §1 — ALL_LEAVES_OK. All files
passed py_compile before any generation.

Baseline (counted on disk 2026-12-13, manifest accounting):
train 194,200 / dev 12,145 / holdouts 37,747; coverage 75,189
raw / 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v265 (generated FIRST)

Generator: `gen_corpus_v265.py holdout`. Reservations: profiles
P973/P974 only.

- generated **120**: RS 120 (2 profiles × 4 rules × 15)
- prompt-overlap drops **0**
- final **120**: split held_out_v265
- independent verification `verify_v265_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v265.py`, `verify_v265_common.py`,
`verify_v265_holdout.py` and `verify_v265_rs.py` were written
after the plan commit 8f8b839d3 and are committed with this
batch (same as v20–v264 practice); no v265 generation preceded
the plan commit.

## Batch 2 — RS (`rs_vif`)

Generator: `gen_corpus_v265.py rs_vif`. Profiles P967–P972.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts
  allowed 231 / not_allowed 129
- independent verification `verify_v265_rs.py`: **360 checked,
  0 errors** (first run clean)
- holdout re-verified after the train part landed:
  **120 checked, 0 errors**
