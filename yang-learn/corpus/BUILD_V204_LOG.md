# Corpus v204 build log — DEPTH tranche 201 (IV + SR/TE, ipv6-under-Tunnel)

Plan: `yang-learn/CORPUS_V204_PLAN.md` (commit 9a6f7e2eb,
committed BEFORE any v204 generation). Built 2026-12-10 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v202 completed IV/SR/TE over the 35
ip-under-Tunnel GO classes of the v196 probe and v203 their RS
profiles; this tranche takes the fourth and last deferred
protocol subtree (ipv6, 11 GO classes) and defers RS to v205
(the v202→v203 pattern). This tranche launches NO training,
spends $0, and publishes nothing to Hugging Face — its records
land in later snapshots.

Generator: `gen_corpus_v204.py` (adapted from gen_corpus_v202.py;
disclosed adaptations in CORPUS_V204_PLAN.md §3: scope
ip → ipv6, version v202 → v204 throughout, NO_GO replaced by
the 14 Tunnel ipv6 entries of the v196 generator, class-count
assertions 35/27 → 11/10, part names iv_tunnelip/srte_tunnelip
→ iv_tunnelipv6/srte_tunnelipv6, holdout IP 10.202.0.1 →
10.204.0.1, finalize base-file set extended through v203,
RS deferral v203 → v205, tranche 199 → 201, coverage dir
v202cov → v204cov). The adapted generator was diffed against
gen_corpus_v202.py before any generation: the differences are
only the intended version/scope/profile changes above plus the
rewritten docstring/manifest scope sentences. The class
derivation was re-run pre-generation on 2026-12-10
(derive_v204.py + derive_out.txt in hidden_files/v204probe/):
exactly 11 classes (9 range / 2 enumeration), 10 SR/TE-eligible,
0 PRE_EXCLUDED — matching the v196 probe. No generator bring-up
fixes were needed; all files passed py_compile before any
generation.

Baseline (counted on disk 2026-12-10, manifest accounting):
train 172,113 / dev 9,853 / holdouts 30,843; coverage 75,168 raw
/ 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v204 (`holdout`)

Generator: `gen_corpus_v204.py holdout`. Reservations: interface
name 24 only, holdout IP 10.204.0.1.

- generated **42** (IV 22 / SR 10 / TE 10); prompt overlap dropped **0**
- yangson drops: IV 0, SR/TE 0
- final **42**: split `held_out_v204`
- independent verification `verify_v204_holdout.py`: **42 checked,
  0 errors** (first run clean)

Note: `gen_corpus_v204.py`, `verify_v204_common.py`,
`verify_v204_holdout.py`, `verify_v204_iv.py` and
`verify_v204_srte.py` were written after the plan commit
9a6f7e2eb and are committed with this batch (same as v20–v203
practice); no v204 generation preceded the plan commit.

## Batch 2 — IV (`iv_tunnelipv6`)

Generator: `gen_corpus_v204.py iv_tunnelipv6`. All 11 classes.

- generated **89**; yangson drops **0**; prompt dedupes **0**
- final **89**: splits train 57 / dev 32; verdicts invalid 40 / valid 49
- independent verification `verify_v204_iv.py`: **89 checked,
  0 errors** (first run clean); holdout re-verified after the
  IV part landed: **42 checked, 0 errors**

## Batch 3 — SR/TE (`srte_tunnelipv6`)

Generator: `gen_corpus_v204.py srte_tunnelipv6`. The 10 eligible
classes only.

- generated **80**; yangson drops **0**; prompt dedupes **0**
- final **80**: splits train 54 / dev 26; families SR 40 / TE 40
- independent verification `verify_v204_srte.py`: **80 checked,
  0 errors** (first run clean)
