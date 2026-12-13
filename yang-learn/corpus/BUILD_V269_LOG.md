# Corpus v269 build log — DEPTH tranche 266 (RS, Vif ipv6 profiles)

Plan: `yang-learn/CORPUS_V269_PLAN.md` (commit ce3fe665a,
committed BEFORE any v269 generation). Built 2026-12-13 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v268 completed the Vif ipv6 IV/SR/TE
depth and deferred RS to this tranche. This tranche supplies RS
over all 3 classes of the v268 supply (2 range leaves + the
preference enumeration leaf), following the v215/v241/v245/v257/v263
extended small-supply pattern. This tranche launches NO
training, spends $0, and publishes nothing to Hugging Face — its
records land in later snapshots.

Generator: `gen_corpus_v269.py` (adapted from
gen_corpus_v263.py; disclosed adaptations in
CORPUS_V269_PLAN.md §3: scope Multilink → Vif, version v263 → v269,
supply v262 → v268, profile ids P959–P964/P965/P966 →
P983–P988 train / P989/P990 holdout, part name rs_multilinkipv6
→ rs_vifipv6, profile titles prefixed "Vif " (rule
texts, nouns, predicates and question values unchanged),
finalize base-file set extended through v268, coverage dir
v263cov → v269cov, tranche 260 → 266, RS precedent lists
extended through v267, finalize blocker text updated for the
v264 Vif probe (27 GO / 5 NO-GO) plus the PCS_PARENT_MUST
blocker; the stale v263 paths-comment probe reference (v252)
corrected to the v264 probe). The adapted generator was diffed
against gen_corpus_v263.py (normalizing the renamed tokens)
before any generation: the only differences are the intended
version/scope/profile changes above (the three adapted
verifiers diffed identically clean in kind). The class
derivation was re-run pre-generation on 2026-12-13
(derive_v269.py + derive_out.txt in hidden_files/v269probe/):
the v268 class filter re-applied on the cached pyang wide
facts — all 3 leaves present with ranges identical to plan §1
and present in the v268 records, ALL_LEAVES_OK True (the
scoped-module/stmt narrowing to exactly these 3 GO classes was
asserted 3/3 by gen_corpus_v268.classes() in the v268 build;
a full load_schema re-run was not repeated this run). All files
passed py_compile before any generation.

Baseline (counted on disk 2026-12-13, manifest accounting):
train 195,066 / dev 12,302 / holdouts 38,059; coverage 75,189
raw / 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v269 (generated FIRST)

Generator: `gen_corpus_v269.py holdout`. Reservations: profiles
P989/P990 only.

- generated **120**: RS 120 (P989 60 / P990 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v269
- independent verification `verify_v269_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v269.py`, `verify_v269_common.py`,
`verify_v269_holdout.py` and `verify_v269_rs.py` were written
after the plan commit ce3fe665a and are committed with this batch
(same as v20–v268 practice); no v269 generation preceded the
plan commit.

## Batch 2 — RS (`rs_vifipv6`)

Generator: `gen_corpus_v269.py rs_vifipv6`. Profiles P983–P988.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts
  allowed 232 / not_allowed 128
- independent verification `verify_v269_rs.py`: **360 checked,
  0 errors** (first run clean)
- holdout re-verified after the train part landed:
  **120 checked, 0 errors**
