# Corpus v234 build log — DEPTH tranche 231 (RS, ipv6-under-Loopback profiles)

Plan: `yang-learn/CORPUS_V234_PLAN.md` (commit 1cafcc025,
committed BEFORE any v234 generation). Built 2026-12-11 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v233 completed IV/SR/TE depth over the
ipv6-under-Loopback classes and named the next frontier: RS
profiles over these classes (v234). This tranche supplies that
RS over all 9 range leaves, following the v83/v103 small-supply
pattern (the v225 ipv6-under-Vlan precedent: leaves reused across
profiles with different predicates, never within one profile).
This tranche launches NO training, spends $0, and publishes
nothing to Hugging Face — its records land in later snapshots.

Generator: `gen_corpus_v234.py` (adapted from gen_corpus_v225.py;
disclosed adaptations in CORPUS_V234_PLAN.md §3: scope
Vlan → Loopback, version v225 → v234, supply references
v224 → v233, probe references v216 → v226, profile ids P815–P820/P821/P822 →
P847–P852 train / P853/P854 holdout, part name rs_vlanipv6 →
rs_loopbackipv6, finalize base-file set extended through v233,
coverage dir v225cov → v234cov, tranche 222 → 231, RS precedent
lists extended through v232, finalize blocker text updated for
the v226 Loopback probe (33 NO-GO), and the v225 file's leftover
v205 finalize strings corrected by hand (plan/build-log
references, before/after coverage filenames) before any
generation; no labels changed). The adapted generator was diffed
against gen_corpus_v225.py (normalizing the renamed tokens)
before any generation: the only differences are the intended
version/scope/profile changes above (the three adapted verifiers
diffed identically clean). The class derivation was re-run
pre-generation on 2026-12-11 (derive_v234.py + derive_out.txt in
hidden_files/v234probe/): exactly 11 classes (9 range /
2 enumeration), all 9 chosen paths present in the v233 classes()
table and in the v233 train/dev/holdout records, ranges identical
to the v225 §1 values after list-type normalization, every class
must/when-free by the v233 class filter. All files passed
py_compile before any generation.

Baseline (counted on disk 2026-12-11, manifest accounting):
train 185,102 / dev 11,069 / holdouts 34,769; coverage 75,189 raw
/ 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v234 (generated FIRST)

Generator: `gen_corpus_v234.py holdout`. Reservations:
profiles P853/P854 only.

- generated **120**: RS 120 (P853 60 / P854 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v234
- independent verification `verify_v234_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v234.py`, `verify_v234_common.py`,
`verify_v234_holdout.py` and `verify_v234_rs.py` were written
after the plan commit 1cafcc025 and are committed with this batch
(same as v20–v233 practice); no v234 generation preceded the plan
commit.

## Batch 2 — RS (`rs_loopbackipv6`)

Generator: `gen_corpus_v234.py rs_loopbackipv6`. Profiles P847–P852,
9 distinct range leaves (small-supply pattern).

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts
  allowed 227 / not_allowed 133
- independent verification `verify_v234_rs.py`: **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: **0** — RS records carry no yangson arbitration
  (profile rules, `validation: {tool: none}`)
- prompt-collision dedupes: 0
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche —
  IV/SR/TE were v233; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +335 / dev +25; holdout-v234 120
- corpus total after v234: **train 185,437** / dev 11,094 /
  holdouts 34,889
- coverage (strict, v3_coverage.py): before v234 75,189 raw /
  39,775 normalized → after v234 additions **75,189 raw /
  39,775 normalized** (flat — every RS rule-target leaf was
  already evidenced by v233; 97.6% of the 77,026 goal)
- manifest: `corpus/manifest_v234_addendum.json`
- git freeze check: no v1–v233 corpus file modified by this
  build (all v234 work in new files)
- MILESTONE: with v234 the ipv6-under-Loopback subtree has
  full IV/SR/TE/RS depth over the v226 probe map (RS over all 9
  range leaves; the remaining 2 enumeration leaves keep their
  v233 IV/SR/TE depth only), completing all four deferred
  Loopback protocol subtrees (ospfv3 v228/v229, isis v230,
  ip v231/v232, ipv6 v233/v234) — the Loopback map is complete.
  Next frontier: the remaining non-reserved interface list types
  (Port-channel-subinterface, deferred for its nested two-level
  list shape), cross-family compositions, or the held B1 library
  extension. Blockers unchanged (B1, VRF_DEF_MUST, NO_RENDERER);
  reserved pools stay holdout-only; training held, $0 spend.
