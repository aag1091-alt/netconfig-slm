# Corpus v225 build log — DEPTH tranche 222 (RS, ipv6-under-Vlan profiles)

Plan: `yang-learn/CORPUS_V225_PLAN.md` (commit 576e27935,
committed BEFORE any v225 generation). Built 2026-12-11 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v224 completed IV/SR/TE over the 11
ipv6-under-Vlan GO classes of the v216 probe and deferred RS
to this tranche (the v204→v205 pattern). This tranche
launches NO training, spends $0, and publishes nothing to
Hugging Face — its records land in later snapshots.

Generator: `gen_corpus_v225.py` (adapted from gen_corpus_v205.py;
disclosed adaptations in CORPUS_V225_PLAN.md §3: scope
Tunnel → Vlan, version v205 → v225 throughout, supply
v204 → v224, profile ids P735–P740/P741/P742 →
P815–P820 train / P821/P822 holdout, part name rs_tunnelipv6 →
rs_vlanipv6, finalize base-file set extended through v224,
coverage dir v205cov → v225cov, tranche 202 → 222, RS precedent
lists extended through v223, finalize blocker text updated for
the 56 NO-GO Vlan classes of the v216 probe (the 11 ipv6 ones
via NO_GO in v224), and the v205 file's leftover v103 strings
in finalize cleaned (all_v103 variable and the 'v103 additions
(tranche 100…' corpus string) so the v225 addendum correctly
says v225 / tranche 222 / Vlan / P815–P820). The adapted
generator was diffed against gen_corpus_v205.py (normalizing
the renamed tokens) before any generation: the only differences
are the intended version/scope/profile changes above. The class
derivation was re-run pre-generation on 2026-12-11
(derive_v225.py + derive_out.txt in hidden_files/v225probe/):
exactly 11 classes (9 range / 2 enumeration), all 9 chosen
paths present in the v224 classes() table and in the v224
train/dev/holdout records, ranges identical to the v205 §1
values after list-type normalization, every class must/when-free
by the v224 class filter. All question values lie inside each
leaf's base schema range, so every verdict is decided by the
profile predicate alone. All files passed py_compile before any
generation.

Baseline (counted on disk 2026-12-11, manifest accounting):
train 181,712 / dev 10,703 / holdouts 33,735; coverage 75,182 raw
/ 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v225 (`holdout`)

Generator: `gen_corpus_v225.py holdout`. Profiles P821/P822 only.

- generated **120**; prompt overlap dropped **0**
- final **120**: all revised_schema, split `held_out_v225`
- independent verification `verify_v225_holdout.py`: **120 checked,
  0 errors** (first run clean)

Note: `gen_corpus_v225.py`, `verify_v225_common.py`,
`verify_v225_holdout.py` and `verify_v225_rs.py` were written
after the plan commit 576e27935 and are committed with this batch
(same as v20–v224 practice); no v225 generation preceded the plan
commit.

## Batch 2 — RS (`rs_vlanipv6`)

Generator: `gen_corpus_v225.py rs_vlanipv6`. Profiles P815–P820.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts allowed 227 /
  not_allowed 133
- independent verification `verify_v225_rs.py`: **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: n/a (RS tranche — profile rules, no yangson
  arbitration; RS records carry `validation: {tool: none}`)
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche —
  IV/SR/TE for these classes landed in v224; PM breadth
  exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +335 / dev +25; holdout-v225 120
- corpus total after v225: **train 182,047** / dev 10,728 /
  holdouts 33,855
- coverage (strict, v3_coverage.py): before v225 75,182 raw /
  39,775 normalized → after v225 additions **75,182 raw /
  39,775 normalized** (flat by design — every RS rule-target
  leaf was already evidenced by v224; 97.6% of the 77,026 goal)
- manifest: `corpus/manifest_v225_addendum.json`
- git freeze check: no v1–v224 corpus file modified by this
  build (all v225 work in new files)
- MILESTONE: with v225 the ipv6-under-Vlan subtree has full
  IV/SR/TE/RS depth over the v216 probe map (RS over all 9 range
  leaves), completing all four deferred Vlan protocol subtrees
  (ospfv3 v218/v219, isis v220/v221, ip v222/v223, ipv6
  v224/v225) — the Vlan map is complete. Next frontier: the
  remaining non-reserved interface list types, cross-family
  compositions, or the held B1 library extension. Blockers
  unchanged (B1, VRF_DEF_MUST, NO_RENDERER); reserved pools
  stay holdout-only; training held, $0 spend.
