# Corpus v195 build log — DEPTH tranche 192 (RS, ipv6-under-Port-channel profiles)

Plan: `yang-learn/CORPUS_V195_PLAN.md` (commit 719c319b8, committed
BEFORE any v195 generation). Built 2026-12-10 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v194 completed IV/SR/TE over the 11
ipv6-under-Port-channel GO classes of the v186 probe and deferred
RS to this tranche (the v188→v189 / v190→v191 / v192→v193
pattern). This tranche launches NO training, spends $0, and
publishes nothing to Hugging Face — its records land in
later snapshots.

Generator: `gen_corpus_v195.py` (adapted from gen_corpus_v103.py,
the ipv6-under-GigabitEthernet RS generator — the same 9 range
leaves with the same ranges: disclosed adaptations are the scope
paths GigabitEthernet → Port-channel, version v103 → v195
throughout, profile ids P327–P332/P333/P334 → P695–P700 train /
P701/P702 holdout, part name rs_gi → rs_portchannelipv6, finalize
base-file set extended with the v103–v194 additions, coverage dir
v103cov → v195cov, tranche 100 → 192, and the finalize
validation/blocker texts extended to the v193 level). The adapted
generator was diffed against gen_corpus_v103.py (normalizing the
renamed tokens) before any generation: the only differences are
the intended version/scope/profile/path changes above — in
particular no question value was altered by the rename (the v103
build's own disclosed 101→103 corruption class was checked for
and is absent). The profiles themselves are the v103 ipv6 profile
set carried over verbatim in predicates, thresholds and question
values (plan §2), over the Port-channel source paths. The class
derivation was re-run pre-generation on 2026-12-10
(derive_v195.py + derive_out.txt in hidden_files/v195probe/):
exactly 11 classes (9 range / 2 enumeration), all 9 chosen paths
present with ranges identical to the plan §1 values, every class
must/when-free by the v194 class filter. All question values lie
inside each leaf's base schema range, so every verdict is decided
by the profile predicate alone. No generator bring-up fixes were
needed; all files passed py_compile before any generation.

Baseline (counted on disk 2026-12-10, manifest accounting):
train 167,784 / dev 9,509 / holdouts 29,545; coverage 75,168 raw
/ 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v195 (`holdout`)

Generator: `gen_corpus_v195.py holdout`. Profiles P701/P702 only.

- generated **120**; prompt overlap dropped **0**
- final **120**: all revised_schema, split `held_out_v195`
- independent verification `verify_v195_holdout.py`: **120 checked,
  0 errors** (first run clean)

Note: `gen_corpus_v195.py`, `verify_v195_common.py`,
`verify_v195_holdout.py` and `verify_v195_rs.py` were written
after the plan commit 719c319b8 and are committed with this batch
(same as v20–v194 practice); no v195 generation preceded the plan
commit.

## Batch 2 — RS (`rs_portchannelipv6`)

Generator: `gen_corpus_v195.py rs_portchannelipv6`. Profiles
P695–P700.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts allowed 227 /
  not_allowed 133
- independent verification `verify_v195_rs.py`: **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: n/a (RS tranche — profile rules, no yangson
  arbitration; RS records carry `validation: {tool: none}`)
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche —
  IV/SR/TE for these classes landed in v194; PM breadth
  exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +335 / dev +25; holdout-v195 120
- corpus total after v195: **train 168,119** / dev 9,534 /
  holdouts 29,665
- coverage (strict, v3_coverage.py): before v195 75,168 raw /
  39,775 normalized → after v195 additions **75,168 raw /
  39,775 normalized** (flat by design — every RS rule-target
  leaf was already evidenced by v194; 97.6% of the 77,026 goal)
- manifest: `corpus/manifest_v195_addendum.json`
- git freeze check: no v1–v194 corpus file modified by this
  build (all v195 work in new files)
- MILESTONE: with v195 the ipv6-under-Port-channel subtree has
  full IV/SR/TE/RS depth over the v186 probe map (RS over all 9
  range leaves, cross-profile reuse per the v83/v103
  small-supply pattern; the 2 enumeration leaves keep their
  v194 IV/SR/TE depth only), and with it ALL FOUR deferred
  Port-channel protocol subtrees (ospfv3 v188/v189, isis
  v190/v191, ip v192/v193, ipv6 v194/v195) are complete — the
  Port-channel tree is mined out on the current probe map.
  Next frontier: the remaining non-reserved interface list
  types, cross-family compositions, or the held B1 library
  extension. Blockers unchanged (B1, VRF_DEF_MUST,
  NO_RENDERER); reserved pools stay holdout-only; training
  held, $0 spend.
