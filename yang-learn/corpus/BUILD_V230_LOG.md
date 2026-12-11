# Corpus v230 build log — DEPTH tranche 227 (IV + SR/TE, Loopback/isis only)

Plan: `yang-learn/CORPUS_V230_PLAN.md` (commit 23c33baf1,
committed BEFORE any v230 generation). Built 2026-12-11 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v228 completed IV/SR/TE depth over the
ospfv3-under-Loopback classes and v229 their RS profiles; the
v229 log named the next frontier: the deferred Loopback protocol
subtrees (isis 4, then ip/ipv6 — 50 GO classes). This tranche
supplies IV/SR/TE over the **isis-under-Loopback** classes (4 GO
classes of the v226 probe), mirroring v220's isis-under-Vlan
tranche; RS over these classes is deferred to v231. This tranche
launches NO training, spends $0, and publishes nothing to Hugging
Face — its records land in later snapshots.

Generator: `gen_corpus_v230.py` (adapted from gen_corpus_v228.py;
disclosed adaptations in CORPUS_V230_PLAN.md §3: scope Loopback
ospfv3 subtree → Loopback isis subtree only (SCOPE_SUBTREE
value), NO_GO set replaced with the six Loopback isis entries of
gen_corpus_v226.py, class-count assertions 103/67 → 4/3, part
names iv_loopbackospf/srte_loopbackospf →
iv_loopbackisis/srte_loopbackisis, holdout IP 10.228.0.1 →
10.230.0.1, finalize base-file set extended through v229, RS
deferral v229 → v231, coverage dir v228cov → v230cov; the
generator's tranche label stays 227 — v228's generator text
carried 227 in error for its own tranche 225, and 227 is v230's
correct tranche number, so no change was needed there; residual
provenance texts — the docstring's ospfv3 scope description, the
class-table and finalize blocker texts' deferred-subtree counts,
and the probe attribution (the probe was v226's, reused as the
arbitration basis; v228's text misattributed it to v228 in two
places) — were corrected in the adaptation, no labels changed).
The adapted generator was diffed against gen_corpus_v228.py
(normalizing the renamed tokens) before any generation: the
only differences are the intended version/scope/count changes
above (the four adapted verifiers diffed identically clean).
One generator fix disclosed: the first make_gen pass's
tranche-protection placeholder leaked a literal
`__KEEP…__` token into the docstring/finalize tranche strings;
caught by the normalized diff BEFORE any generation, corrected
to `tranche 227`, and re-diffed clean — no records existed yet,
no labels changed. The class derivation was re-run
pre-generation on 2026-12-11 (derive_v230.py + derive_out.txt in
hidden_files/v230probe/): exactly 4 classes (1 range /
3 enumeration), 3 SR/TE-eligible, 0 PRE_EXCLUDED — matching the
v226 probe's isis GO count. All files passed py_compile before
any generation.

Baseline (counted on disk 2026-12-11, manifest accounting):
train 184,180 / dev 10,889 / holdouts 34,469; coverage 75,182 raw
/ 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v230 (generated FIRST)

Generator: `gen_corpus_v230.py holdout`. Reservations:
interface name 24 ONLY, holdout IP 10.230.0.1.

- generated **14**: IV 8 / SR 3 / TE 3
- yangson drops **0**
- prompt-overlap drops **0**
- final **14**: IV 8 / SR 3 / TE 3, split held_out_v230
- independent verification `verify_v230_holdout.py`: **14
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v230.py`, `verify_v230_common.py`,
`verify_v230_holdout.py`, `verify_v230_iv.py` and
`verify_v230_srte.py` were written after the plan commit
23c33baf1 and are committed with this batch (same as v20–v229
practice); no v230 generation preceded the plan commit.

## Batch 2 — IV (`iv_loopbackisis`)

Generator: `gen_corpus_v230.py iv_loopbackisis`. IV over all 4
isis classes.

- generated **22**; yangson drops **0**; prompt dedupes **0**
- final **22**: splits train 0 / dev 22; verdicts
  invalid 10 / valid 12
- split note: the per-part dev quota (26) is filled with whole
  scenario groups (the v3/v4 `assign_splits` discipline), and
  this small part's groups total 22 records — under the quota —
  so the whole IV part lands in dev. No records were moved by
  hand; this is the established method applied to a 4-class
  tranche, disclosed here (compare the SR/TE part below, whose
  groups cross the quota and split train/dev normally).
- independent verification `verify_v230_iv.py`: **22 checked,
  0 errors** (first run clean); holdout re-verified after the
  IV part landed: **14 checked, 0 errors**

## Batch 3 — SR/TE (`srte_loopbackisis`)

Generator: `gen_corpus_v230.py srte_loopbackisis`. SR/TE over
the 3 eligible classes only.

- generated **24**; yangson drops **0**; prompt dedupes **2**
- final **22**: splits train 0 / dev 22 (same whole-group
  dev-quota effect as batch 2 — the part totals 22 records,
  under the 26 quota, so every scenario group lands in dev;
  established method, no hand moves); SR 11 / TE 11
- independent verification `verify_v230_srte.py`: **22 checked,
  0 errors** (first run clean)

## Drops summary (whole build)

- yangson drops: **0**
- prompt-collision dedupes: 2 (SR/TE batch; IV and holdout 0)
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred to
  v231; PM breadth exhausted at v21; PV NO_RENDERER
