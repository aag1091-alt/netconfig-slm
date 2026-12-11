# Corpus v231 build log — DEPTH tranche 228 (IV + SR/TE, Loopback/ip only)

Plan: `yang-learn/CORPUS_V231_PLAN.md` (commit 1bdc0a75e,
committed BEFORE any v231 generation). Built 2026-12-11 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v230 completed IV/SR/TE depth over the
isis-under-Loopback classes and named the next frontier: RS over
those classes (thin — 1 range leaf) or the deferred Loopback
protocol subtrees (ip 35, then ipv6 11). The plan §0 methodology
call: a standalone isis RS tranche is NOT built (the standard RS
shape needs four distinct range leaves per profile; the isis
supply is one leaf, which keeps its v230 IV/SR/TE depth), and
this tranche supplies IV/SR/TE over the **ip-under-Loopback**
classes (35 GO classes of the v226 probe); RS over these classes
is deferred to v232. This tranche launches NO training, spends
$0, and publishes nothing to Hugging Face — its records land in
later snapshots.

Generator: `gen_corpus_v231.py` (adapted from gen_corpus_v230.py;
disclosed adaptations in CORPUS_V231_PLAN.md §3: scope Loopback
isis subtree → Loopback ip subtree only (SCOPE_SUBTREE value),
NO_GO set replaced with the seven Loopback ip entries of
gen_corpus_v226.py, class-count assertions 4/3 → 35/27, part
names iv_loopbackisis/srte_loopbackisis →
iv_loopbackip/srte_loopbackip, holdout IP 10.230.0.1 →
10.231.0.1, finalize base-file set extended through v230, RS
deferral v231 → v232, tranche 227 → 228, coverage dir v230cov →
v231cov; two residual provenance texts the adaptation script
missed — the SCOPE_SUBTREE comment and the finalize blocker
text's "Loopback isis RS" — were corrected by hand before any
generation, no labels changed).
The adapted generator was diffed against gen_corpus_v230.py
(normalizing the renamed tokens) before any generation: the
only differences are the intended version/scope/count changes
above (the four adapted verifiers diffed identically clean).
The class derivation was re-run pre-generation on 2026-12-11
(derive_v231.py + derive_out.txt in hidden_files/v231probe/):
exactly 35 classes (35 range / 0 enumeration), 27 SR/TE-eligible,
0 PRE_EXCLUDED — matching the v226 probe's ip GO count. All
files passed py_compile before any generation.

Baseline (counted on disk 2026-12-11, manifest accounting):
train 184,180 / dev 10,933 / holdouts 34,483; coverage 75,182 raw
/ 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v231 (generated FIRST)

Generator: `gen_corpus_v231.py holdout`. Reservations:
interface name 24 ONLY, holdout IP 10.231.0.1.

- generated **124**: IV 70 / SR 27 / TE 27
- yangson drops **0**
- prompt-overlap drops **0**
- final **124**: IV 70 / SR 27 / TE 27, split held_out_v231
- independent verification `verify_v231_holdout.py`: **124
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v231.py`, `verify_v231_common.py`,
`verify_v231_holdout.py`, `verify_v231_iv.py` and
`verify_v231_srte.py` were written after the plan commit
1bdc0a75e and are committed with this batch (same as v20–v230
practice); no v231 generation preceded the plan commit.

## Batch 2 — IV (`iv_loopbackip`)

Generator: `gen_corpus_v231.py iv_loopbackip`. IV over all 35
ip classes.

- generated **313**; yangson drops **0**; prompt dedupes **0**
- final **313**: splits train 286 / dev 27; verdicts
  invalid 140 / valid 173
- independent verification `verify_v231_iv.py`: **313 checked,
  0 errors** (first run clean); holdout re-verified after the
  IV part landed: **124 checked, 0 errors**

## Batch 3 — SR/TE (`srte_loopbackip`)

Generator: `gen_corpus_v231.py srte_loopbackip`. SR/TE over
the 27 eligible classes only.

- generated **216**; yangson drops **0**; prompt dedupes **0**
- final **216**: splits train 190 / dev 26; SR 108 / TE 108
- independent verification `verify_v231_srte.py`: **216 checked,
  0 errors** (first run clean)

## Drops summary (whole build)

- yangson drops: **0**
- prompt-collision dedupes: 0
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred to
  v232; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +476 / dev +53; holdout-v231 124
- corpus total after v231: **train 184,656** / dev 10,986 /
  holdouts 34,607
- coverage (strict, v3_coverage.py): before v231 75,182 raw /
  39,775 normalized → after v231 additions **75,182 raw /
  39,775 normalized** (flat — every in-scope leaf was already
  evidenced by the v5–v21 PM breadth; 97.6% of the 77,026 goal;
  depth tranches over interface subtrees are flat by design)
- manifest: `corpus/manifest_v231_addendum.json`
- git freeze check: no v1–v230 corpus file modified by this
  build (all v231 work in new files)
- MILESTONE: with v231 the ip-under-Loopback classes have
  full IV/SR/TE depth over the v226 probe map (35 GO classes).
  Next frontier: RS profiles over these classes (v232 — 35
  range leaves, ample supply for the standard 24-rule shape),
  then the deferred Loopback protocol subtree (ipv6 — 11 GO
  classes), the remaining non-reserved interface list types,
  cross-family compositions, or the held B1 library extension.
  Blockers unchanged (B1, VRF_DEF_MUST, NO_RENDERER); reserved
  pools stay holdout-only; training held, $0 spend.
