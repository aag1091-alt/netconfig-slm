# Corpus v187 build log — DEPTH tranche 184 (RS, Port-channel interface-native profiles)

Plan: `yang-learn/CORPUS_V187_PLAN.md` (commit 799939b1c, committed
BEFORE any v187 generation).
Standing direction: Avinash, 2026-12-02 — dataset generation runs
freely; the ONLY thing held is model TRAINING ($0 spend, no paid
jobs, no Hugging Face publishing). Codex coordinates on the Muse
Board; generation never waits on the board.

Baseline (counted on disk 2026-12-09): train 164,094 / dev 9,181 /
holdouts 28,437; coverage strict 75,161 raw / 39,775 normalized
(97.6% of the 77,026 goal).

Generator `gen_corpus_v187.py` and verifiers `verify_v187_common.py`,
`verify_v187_holdout.py`, `verify_v187_rs.py` were written after the
plan commit and are committed with batch 1 (same as v20–v186
practice); no v187 generation preceded the plan commit. The generator
is adapted from gen_corpus_v185.py (the ipv6-under-Dialer RS
tranche): paths/nouns replaced with the 25 Port-channel
interface-native range leaves, profile ids P663–P668 train /
P669/P670 holdout, part rs_dialeripv6 → rs_portchannel, finalize
base-file set extended through v186, validation-method list extended
with v185, blocker text updated with the v186 outcome; the adapted
generator was diffed against gen_corpus_v185.py (normalizing the
renamed tokens) before any generation — only the intended token,
tranche, precedent-list, profile/path and finalize base-set changes
differ. The 25 rule leaves were re-verified before generation
against the v186 classes() derivation (106 classes, 79 range /
27 enumeration; all 25 chosen paths present in the v186
train/dev/holdout records, ranges identical to the plan §1 values;
derive_v187.py + derive_out.txt in hidden_files/v187probe/). With
79 range leaves in the v186 supply (78 evidenced — the lisp
nbr-proxy-reply class dropped in full in v186), train rules touch
25 leaf-slots over 25 distinct leaves with no cross-profile reuse,
disclosed in the plan §1 supply note.

## Batch 1 — holdout-v187 (`holdout`)

Generator: `gen_corpus_v187.py holdout`. Profiles P669/P670 only.

- generated **120**; prompt overlap dropped **0**
- final **120**: all revised_schema, split `held_out_v187`
- independent verification `verify_v187_holdout.py`: **120 checked,
  0 errors** (first run clean)

## Batch 2 — RS (`rs_portchannel`)

Generator: `gen_corpus_v187.py rs_portchannel`. Profiles P663–P668.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts allowed 238 /
  not_allowed 122
- independent verification `verify_v187_rs.py`: **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: n/a (RS tranche — profile rules, no yangson
  arbitration; RS records carry `validation: {tool: none}`)
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche —
  IV/SR/TE for these classes landed in v186; PM breadth
  exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +335 / dev +25; holdout-v187 120
- corpus total after v187: **train 164,429** / dev 9,206 /
  holdouts 28,557
- coverage (strict, v3_coverage.py): before v187 75,161 raw /
  39,775 normalized → after v187 additions **75,161 raw /
  39,775 normalized** (flat by design — every RS rule-target
  leaf was already evidenced by v186; 97.6% of the 77,026 goal)
- manifest: `corpus/manifest_v187_addendum.json`
- git freeze check: no v1–v186 corpus file modified by this
  build (all v187 work in new files)
- MILESTONE: with v187 the Port-channel interface-native
  subtrees have full IV/SR/TE/RS depth over the v186 probe map
  (RS over 25 of the 78 evidenced range classes; the lisp
  nbr-proxy-reply range class dropped in full by yangson in
  v186 keeps no depth in any family). Next frontier: the
  deferred Port-channel protocol subtrees (ospfv3 first, then
  isis/ip/ipv6 — 191 GO classes), then the remaining
  non-reserved interface list types. Blockers unchanged (B1,
  VRF_DEF_MUST, NO_RENDERER); reserved pools stay holdout-only;
  training held, $0 spend.
