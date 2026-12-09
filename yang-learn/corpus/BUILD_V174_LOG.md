# Corpus v174 build log — DEPTH tranche 171 (IV + SR/TE, Cellular)

Plan: `yang-learn/CORPUS_V174_PLAN.md` (commit bbe695b8c, committed
BEFORE any v174 generation). Built 2026-12-09 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v173 completed the AppGigabitEthernet interface-type
map at full depth (eighth interface type finished); this tranche
opens the remaining interface list types with Cellular — a small
slice (41 candidates, 29 GO in the fresh v174 probe), scoped as
the WHOLE Cellular tree in one pass (no protocol subtrees to
defer; RS profiles deferred to v175). This tranche launches NO
training, spends $0, and publishes nothing to Hugging Face — its
records land in later snapshots.

Generator: `gen_corpus_v174.py` (adapted from gen_corpus_v172.py;
disclosed adaptations in CORPUS_V174_PLAN.md §3: scope
AppGigabitEthernet/ipv6 → the whole Cellular tree, NO_GO set
replaced with the 12 v174-probe Cellular NO-GO classes,
class-count assertions 11/10 → 29/17, part names
iv_ageipv6/srte_ageipv6 → iv_cell/srte_cell, holdout IP
10.172.0.1 → 10.174.0.1, finalize base-file set extended with
the v172–v173 additions, probe references v164 → v174, RS
deferral v173 → v175, tranche 169 → 171). The adapted generator
was diffed against gen_corpus_v172.py (normalizing the renamed
tokens) before any generation: the only differences are the
intended version/scope/count changes above. The class derivation
was run pre-generation as a confirmation count on 2026-12-09:
exactly 29 classes (27 range / 2 enumeration), 17 SR/TE-eligible,
0 PRE_EXCLUDED — identical to the v174 probe GO list. No
generator bring-up fixes were needed; all files passed py_compile
before any generation. (One pre-generation classes() invocation
failed transiently with a ValueError on a plain-uint32 key-leaf
type; the identical code then ran clean twice, including the
confirmation count above — no code change was made.)

Baseline (counted on disk 2026-12-09, manifest accounting):
train 158,366 / dev 8,681 / holdouts 26,729; coverage 75,154 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — holdout-v174 (generated FIRST)

Generator: `gen_corpus_v174.py holdout`. Reservations:
Cellular name 1/0/24 only, holdout IP 10.174.0.1.

- generated **92 final**: IV 58 / SR 17 / TE 17 (split
  held_out_v174)
- yangson drops: **0** (IV 0, SR/TE 0); prompt-overlap drops 0
- independent verification `verify_v174_holdout.py`: **92
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v174.py`, `verify_v174_holdout.py`,
`verify_v174_iv.py`, `verify_v174_srte.py` and
`verify_v174_common.py` were written after the plan commit
bbe695b8c and are committed with this batch (same as v20–v173
practice); no v174 generation preceded the plan commit.

## Batch 2 — IV (`iv_cell`)

Generator: `gen_corpus_v174.py iv_cell`. All 29 classes.

- generated **250**; yangson drops **0**; prompt dedupes **0**
- final **250**: splits train 223 / dev 27; verdicts invalid
  112 / valid 138
- independent verification `verify_v174_iv.py`: **250 checked,
  0 errors** (first run clean)

## Batch 3 — SR/TE (`srte_cell`)

Generator: `gen_corpus_v174.py srte_cell`. The 17 eligible
classes only.

- generated **136**; yangson drops **0**; prompt dedupes **2**
  → **134 final**: SR 67 / TE 67; splits train 108 / dev 26
  (the 2 dedupes are the small-enum variant collisions: with
  2-member enumerations the v0/v2 variants share a train context
  and an old→new pair, so their prompts coincide — dropped by
  the dedupe gate, never relabeled or padded)
- independent verification `verify_v174_srte.py`: **134
  checked, 0 errors** (first run clean); holdout re-verified
  after the SR/TE batch landed: **92 checked, 0 errors**

## Finalize

- additions: train +331 / dev +53; holdout-v174 92
- corpus total after v174: **train 158,697** / dev 8,734 /
  holdouts 26,821
- coverage (strict, v3_coverage.py): before v174 75,154 raw /
  39,775 normalized → after v174 additions **75,154 raw /
  39,775 normalized** (flat by design — all 825
  /native/interface/Cellular leaves were already evidenced by
  the v5–v21 PM breadth; verified directly in the before/after
  coverage files: 825 Cellular leaves covered in both, 0 new;
  97.5% of the 77,026 goal)
- manifest: `corpus/manifest_v174_addendum.json`
- git freeze check: no v1–v173 corpus file modified by this
  build (all v174 work in new files)
- MILESTONE: with v174 the Cellular tree has IV/SR/TE depth
  over the v174 probe map (all 29 GO classes; the 12
  choice-ancestor classes have IV depth only). Next frontier:
  RS profiles over the Cellular range classes (v175), then the
  remaining non-reserved interface list types. Blockers
  unchanged (B1, VRF_DEF_MUST, NO_RENDERER); reserved pools
  stay holdout-only; training held, $0 spend.
