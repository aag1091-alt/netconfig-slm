# Corpus v267 build log — DEPTH tranche 264 (RS, Vif ip profiles)

Plan: `yang-learn/CORPUS_V267_PLAN.md` (commit cbe5188d7,
committed BEFORE any v267 generation). Built 2026-12-13 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v266 supplied IV/SR/TE depth over the 18
ip-under-Vif GO classes of the v264 fresh probe and deferred RS
to this tranche (the v260→v261 pattern). This tranche supplies
that RS over the same 18 classes: hand-authored profiles
P975–P980 train, P981/P982 holdout. This tranche launches NO
training, spends $0, and publishes nothing to Hugging Face — its
records land in later snapshots.

Generator: `gen_corpus_v267.py` (adapted from
gen_corpus_v261.py; disclosed adaptations in
CORPUS_V267_PLAN.md §3: scope Multilink ip → Vif ip, version
v261 → v267, supply v260 → v266, profile ids P951–P956/P957/P958
→ P975–P980 train / P981/P982 holdout, part name rs_multilinkip
→ rs_vifip, finalize base-file set extended through v266,
coverage dir v261cov → v267cov, tranche 258 → 264, RS precedent
lists extended through v265, the stale v261 holdout-id reference
(P949/P950) corrected, finalize blocker text updated for the
v264 probe (27 GO / 5 NO-GO)). The adapted generator was diffed
against gen_corpus_v261.py (normalizing the renamed tokens)
before any generation: the only differences are the intended
version/scope/profile changes above plus the documented
NO-GO-count and holdout-id corrections (the adapted verifiers
diffed identically clean in kind). The class derivation was
re-run pre-generation on 2026-12-13 (derive_v267.py +
derive_out.txt in hidden_files/v267probe/): exactly 18 classes
(18 range / 0 enumeration), all 18 present in the v266 records
with ranges identical to plan §1 — ALL_LEAVES_OK. All files
passed py_compile before any generation.

Baseline (counted on disk 2026-12-13, manifest accounting):
train 194,731 / dev 12,230 / holdouts 37,927; coverage 75,189
raw / 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v267 (generated FIRST)

Generator: `gen_corpus_v267.py holdout`. Reservations: profiles
P981/P982 only.

- generated **120**: RS 120 (2 profiles × 4 rules × 15)
- prompt-overlap drops **0**
- final **120**: split held_out_v267
- independent verification `verify_v267_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v267.py`, `verify_v267_common.py`,
`verify_v267_holdout.py` and `verify_v267_rs.py` were written
after the plan commit cbe5188d7 and are committed with this
batch (same as v20–v266 practice); no v267 generation preceded
the plan commit.

## Batch 2 — RS (`rs_vifip`)

Generator: `gen_corpus_v267.py rs_vifip`. Profiles P975–P980.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts
  allowed 233 / not_allowed 127
- independent verification `verify_v267_rs.py`: **360 checked,
  0 errors** (first run clean)
- holdout re-verified after the train part landed:
  **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: n/a for RS (profile rules, `validation:
  {tool: none}` — v23–v265 RS precedent)
- prompt dedupes: **0** (holdout 0, RS 0)
- relabels: 0; padding: none
- IV / SR/TE / PM / PV: not generated in this tranche — IV/SR/TE
  depth landed in v266; PM breadth exhausted at v21; PV
  NO_RENDERER

## Finalize

- additions: train +335 / dev +25; holdout-v267 120
- corpus total after v267: **train 195,066** / dev 12,255 /
  holdouts 38,047
- coverage (strict, v3_coverage.py): before v267 75,189 raw /
  39,775 normalized → after v267 additions **75,189 raw /
  39,775 normalized** (flat — every RS rule-target leaf was
  already evidenced by v266; 97.6% of the 77,026 goal). This
  tranche's gain is RS depth over 18 classes, reported as such.
- manifest: `corpus/manifest_v267_addendum.json`
- git freeze check: no v1–v266 corpus file modified by this
  build (all v267 work in new files)
- MILESTONE: with v267 the Vif ip subtree has full
  IV/SR/TE/RS depth. Next frontier: the deferred Vif ipv6
  subtree (3 GO classes) in its own IV/SR/TE + RS tranches,
  completing Vif on the v264 probe map; then overlay and
  smaller remaining non-reserved interface types. Blockers
  unchanged (B1, VRF_DEF_MUST, NO_RENDERER, PCS_PARENT_MUST);
  reserved pools stay holdout-only; training held, $0 spend.
