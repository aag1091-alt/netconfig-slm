# Corpus v206 build log — DEPTH tranche 203 (IV + SR/TE, Virtual-Template interface-native subtrees)

Plan: `yang-learn/CORPUS_V206_PLAN.md` (commit 204cee7b0,
committed BEFORE any v206 generation). Built 2026-12-10 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v205 completed all four deferred Tunnel
protocol subtrees and named the next frontier: the remaining
non-reserved interface list types. This tranche opens the
fourteenth interface type — **Virtual-Template**, the largest
remaining non-reserved interface list type (1,709 wide facts;
re-verified 2026-12-10: NOT one of the twenty-nine reserved
holdout lists, NO_TRAIN_LISTS21 in gen_corpus_v21.py) — following
the v196 pattern: interface-native subtrees only (60 GO classes
of the fresh v206 probe), the 166 protocol-subtree GO classes
(ospfv3 103, isis 42, ip 18, ipv6 3) deferred to their own later
tranches, RS deferred to v207. This tranche launches NO
training, spends $0, and publishes nothing to Hugging Face — its
records land in later snapshots.

Generator: `gen_corpus_v206.py` (adapted from gen_corpus_v196.py;
disclosed adaptations in CORPUS_V206_PLAN.md §3: scope
Tunnel → Virtual-Template interface-native subtrees, NO_GO set
replaced with the 101 v206-probe Virtual-Template NO-GO classes,
class-count assertions 40/16 → 60/32, part names
iv_tunnel/srte_tunnel → iv_virtualtemplate/srte_virtualtemplate,
holdout IP 10.196.0.1 → 10.206.0.1, finalize base-file set
extended through v205, RS deferral v197 → v207, tranche
193 → 203, key-type texts updated to Virtual-Template's uint16
1..4095, probe/count/date texts updated to the v206 probe
values). The adapted generator was diffed against
gen_corpus_v196.py (normalizing the renamed tokens) before any
generation: the only differences are the intended
version/scope/count changes above (the four adapted verifiers
diffed identically clean). One generator bring-up fix,
disclosed: the blanket Tunnel → Virtual-Template rename also
rewrote the final segment of one NO_GO path — the leaf
literally named `Tunnel` in
`/native/interface/Virtual-Template/tunnel/mpls/traffic-eng/exp-bundle/member/Tunnel`
(a list key referencing Tunnel interfaces, kept 0/2 in the
probe) — so the first derivation run counted 61 classes against
the probe's 60; the path was restored to the probe's exact
NO-GO transp and the derivation then matched. The class
derivation was re-run pre-generation on 2026-12-10
(derive_v206.py + derive_out.txt in hidden_files/v206probe/):
exactly 60 classes (39 range / 21 enumeration), 32
SR/TE-eligible, 0 PRE_EXCLUDED — matching the v206 probe's
interface-native GO count. All files passed py_compile before
any generation.

Baseline (counted on disk 2026-12-10, manifest accounting):
train 172,559 / dev 9,936 / holdouts 31,005; coverage 75,175 raw
/ 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v206 (generated FIRST)

Generator: `gen_corpus_v206.py holdout`. Reservations:
Virtual-Template name 24 only, holdout IP 10.206.0.1.

- generated **184**: IV 120 + SR 32 + TE 32
- yangson drops **0**
- prompt-overlap drops **0**
- final **184**: IV 120 / SR 32 / TE 32, split held_out_v206
- independent verification `verify_v206_holdout.py`: **184
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v206.py`, `verify_v206_common.py`,
`verify_v206_holdout.py`, `verify_v206_iv.py` and
`verify_v206_srte.py` were written after the plan commit
204cee7b0 and are committed with this batch (same as v186–v205
practice); no v206 generation preceded the plan commit.

## Batch 2 — IV (`iv_virtualtemplate`)

Generator: `gen_corpus_v206.py iv_virtualtemplate`. All 60
classes.

- generated **458**; yangson drops **0**; prompt dedupes **0**
- final **458**: splits train 428 / dev 30; verdicts
  invalid 198 / valid 260
- independent verification `verify_v206_iv.py`: **458 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **184 checked, 0 errors**

## Batch 3 — SR/TE (`srte_virtualtemplate`)

Generator: `gen_corpus_v206.py srte_virtualtemplate`. The 32
eligible classes, 4 variants each.

- generated **256**; yangson drops **0**; prompt dedupes **6**
- final **250**: SR 125 / TE 125; splits train 224 / dev 26
- independent verification `verify_v206_srte.py`: **250
  checked, 0 errors** (first run clean)

## Drops summary (whole build)

- yangson drops: **0** — holdout 0, IV 0, SR/TE 0 (unlike v196,
  no class's fuller generated states were rejected by yangson;
  every intended label was confirmed)
- prompt-collision dedupes: 6 (all SR/TE)
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred to
  v207; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +652 / dev +56; holdout-v206 184
- corpus total after v206: **train 173,211** / dev 9,992 /
  holdouts 31,189
- coverage (strict, v3_coverage.py): before v206 75,175 raw /
  39,775 normalized → after v206 additions **75,175 raw /
  39,775 normalized** (flat — every in-scope leaf was already
  evidenced by the v5–v21 PM breadth; 97.6% of the 77,026 goal;
  the v196 Tunnel-native tranche was likewise flat)
- manifest: `corpus/manifest_v206_addendum.json`
- git freeze check: no v1–v205 corpus file modified by this
  build (all v206 work in new files)
- MILESTONE: with v206 the Virtual-Template interface-native
  subtrees have IV/SR/TE depth over the v206 probe map (60 GO
  classes, zero yangson drops across all batches). Next
  frontier: RS profiles over these classes (v207), then the
  deferred Virtual-Template protocol subtrees (ospfv3 first —
  166 GO classes), the remaining non-reserved interface list
  types, cross-family compositions, or the held B1 library
  extension. Blockers unchanged (B1, VRF_DEF_MUST,
  NO_RENDERER); reserved pools stay holdout-only; training
  held, $0 spend.
