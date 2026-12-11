# Corpus v220 build log — DEPTH tranche 217 (IV + SR/TE, Vlan/isis only)

Plan: `yang-learn/CORPUS_V220_PLAN.md` (commit 65c443c6e,
committed BEFORE any v220 generation). Built 2026-12-11 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v218 completed IV/SR/TE depth over the
ospfv3-under-Vlan classes and v219 their RS profiles; the v219
log named the next frontier: the deferred Vlan protocol
subtrees (isis 42, then ip/ipv6 — 88 GO classes). This tranche
supplies IV/SR/TE over the **isis-under-Vlan** classes (42 GO
classes of the v216 probe), mirroring v210's
isis-under-Virtual-Template tranche; RS over these classes is
deferred to v221. This tranche launches NO training, spends $0,
and publishes nothing to Hugging Face — its records land in
later snapshots.

Generator: `gen_corpus_v220.py` (adapted from gen_corpus_v218.py;
disclosed adaptations in CORPUS_V220_PLAN.md §3: scope Vlan
ospfv3 subtree → Vlan isis subtree only (SCOPE_SUBTREE value),
NO_GO set replaced with the 21 Vlan isis entries of
gen_corpus_v216.py, class-count assertions 103/67 → 42/24, part
names iv_vlanospf/srte_vlanospf → iv_vlanisis/srte_vlanisis,
holdout IP 10.218.0.1 → 10.220.0.1, finalize base-file set
extended through v219, RS deferral v219 → v221, tranche
215 → 217, coverage dir v218cov → v220cov; two residual
provenance texts were corrected in-place before any generation
— the tranche token in the docstring and manifest (a numeric
replacement cascade had rendered it 219) and the two
deferred-subtree comments (now ip/ipv6 only) — no labels
changed). The adapted generator was diffed against
gen_corpus_v218.py (normalizing the renamed tokens) before any
generation: the only differences are the intended
version/scope/count changes above (the four adapted verifiers
diffed identically clean). The class derivation was re-run
pre-generation on 2026-12-11 (derive_v220.py + derive_out.txt
in hidden_files/v220probe/): exactly 42 classes (24 range / 18
enumeration), 24 SR/TE-eligible, 0 PRE_EXCLUDED — matching the
v216 probe's isis GO count. All files passed py_compile before
any generation.

Baseline (counted on disk 2026-12-11, manifest accounting):
train 180,043 / dev 10,481 / holdouts 33,199; coverage 75,175 raw
/ 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v220 (generated FIRST)

Generator: `gen_corpus_v220.py holdout`. Reservations:
interface name 24 ONLY, holdout IP 10.220.0.1.

- generated **132**: IV 84 / SR 24 / TE 24
- yangson drops **2** (1 SR/TE pair: after:invalid — a class
  whose SR/TE after-state yangson rejects; dropped, never
  relabeled)
- prompt-overlap drops **0**
- final **130**: IV 84 / SR 23 / TE 23, split held_out_v220
- independent verification `verify_v220_holdout.py`: **130
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v220.py`, `verify_v220_common.py`,
`verify_v220_holdout.py`, `verify_v220_iv.py` and
`verify_v220_srte.py` were written after the plan commit
65c443c6e and are committed with this batch (same as v20–v219
practice); no v220 generation preceded the plan commit.

## Batch 2 — IV (`iv_vlanisis`)

Generator: `gen_corpus_v220.py iv_vlanisis`. IV over all 42
isis classes.

- generated **289**; yangson drops **0**; prompt dedupes **0**
- final **289**: splits train 255 / dev 34; verdicts
  invalid 132 / valid 157
- independent verification `verify_v220_iv.py`: **289 checked,
  0 errors** (first run clean); holdout re-verified after the
  IV part landed: **130 checked, 0 errors**

## Batch 3 — SR/TE (`srte_vlanisis`)

Generator: `gen_corpus_v220.py srte_vlanisis`. SR/TE over the
24 eligible classes only.

- generated **192**; yangson drops **8** (after:invalid ×8 —
  4 pairs from classes whose SR/TE after-states yangson
  rejects; dropped, never relabeled); prompt dedupes **0**
- final **184**: splits train 158 / dev 26; SR 92 / TE 92
- independent verification `verify_v220_srte.py`: **184
  checked, 0 errors** (first run clean)

## Drops summary (whole build)

- yangson drops: **10** — holdout SR/TE 2 (after:invalid,
  1 pair) + SR/TE 8 (after:invalid, 4 pairs), all classes
  whose SR/TE after-states yangson rejects; IV drops 0.
  Dropped, never relabeled.
- prompt-collision dedupes: 0
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred to
  v221; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +413 / dev +60; holdout-v220 130
- corpus total after v220: **train 180,456** / dev 10,541 /
  holdouts 33,329
- coverage (strict, v3_coverage.py): before v220 75,175 raw /
  39,775 normalized → after v220 additions **75,175 raw /
  39,775 normalized** (flat — every in-scope leaf was already
  evidenced by the v5–v21 PM breadth; 97.6% of the 77,026 goal;
  depth tranches over interface subtrees are flat by design)
- manifest: `corpus/manifest_v220_addendum.json`
- git freeze check: no v1–v219 corpus file modified by this
  build (all v220 work in new files)
- MILESTONE: with v220 the isis-under-Vlan classes have
  IV/SR/TE depth over the v216 probe map (42 GO classes;
  SR/TE depth realized over the classes whose states yangson
  accepts, the rejecting classes' pairs dropped and disclosed
  above). Next frontier: RS profiles over these classes
  (v221), then the deferred Vlan protocol subtrees (ip, then
  ipv6 — 46 GO classes), the remaining non-reserved interface
  list types, cross-family compositions, or the held B1
  library extension. Blockers unchanged (B1, VRF_DEF_MUST,
  NO_RENDERER); reserved pools stay holdout-only; training
  held, $0 spend.
