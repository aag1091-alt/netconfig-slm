# Corpus v244 build log — DEPTH tranche 241 (IV + SR/TE, ucse/ipv6)

Plan: `yang-learn/CORPUS_V244_PLAN.md` (commit 7aa5f9f65,
committed BEFORE any v244 generation). Built 2026-12-12 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v242 supplied IV/SR/TE depth over the 68
ucse interface-native GO classes and v243 their RS profiles.
This tranche supplies IV/SR/TE over the 3 ipv6-under-ucse GO
classes deferred from v242, RS deferred to v245. This tranche
launches NO training, spends $0, and publishes nothing to
Hugging Face — its records land in later snapshots.

Generator: `gen_corpus_v244.py` (adapted from gen_corpus_v242.py;
disclosed adaptations in CORPUS_V244_PLAN.md §3: scope
interface-native subtrees → ipv6 subtree only (SCOPE_SUBTREE,
classes() filter replaced from the DEFERRED_SUBTREES check to
the != SCOPE_SUBTREE check), NO_GO set replaced with the three
ucse ipv6 entries, class-count assertions 68/37 → 3/3, part
names iv_ucse/srte_ucse → iv_ucseipv6/srte_ucseipv6, holdout IP
10.242.0.1 → 10.244.0.1, finalize base-file set extended
through v243, probe references stay v242, RS deferral
v243 → v245, tranche 239 → 241, coverage dir v242cov → v244cov,
and residual provenance texts corrected; no labels changed).
The adapted generator was diffed against gen_corpus_v242.py
(normalizing the renamed tokens) before any generation: the
only differences are the intended version/scope/count changes
above (the four adapted verifiers diffed identically clean).
The class derivation was re-run pre-generation on 2026-12-12
(derive_v244.py + derive_out.txt in hidden_files/v244probe/):
exactly 3 classes (2 range / 1 enumeration), 3 SR/TE-eligible,
0 PRE_EXCLUDED — matching the v242 probe's ipv6 GO count.
All files passed py_compile before any generation.

Baseline (counted on disk 2026-12-12, manifest accounting):
train 188,375 / dev 11,404 / holdouts 35,825; coverage 75,189 raw
/ 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v244 (generated FIRST)

Generator: `gen_corpus_v244.py holdout`. Reservations:
ucse name 1/0/24 only, holdout IP 10.244.0.1.

- generated **12**: IV 6 + SR 3 + TE 3
- yangson drops **0**
- prompt-overlap drops **0**
- final **12**: split held_out_v244
- independent verification `verify_v244_holdout.py`: **12
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v244.py`, `verify_v244_common.py`,
`verify_v244_holdout.py`, `verify_v244_iv.py` and
`verify_v244_srte.py` were written after the plan commit
7aa5f9f65 and are committed with this batch (same as
v20–v243 practice); no v244 generation preceded the plan
commit.

## Batch 2 — IV (`iv_ucseipv6`)

Generator: `gen_corpus_v244.py iv_ucseipv6`. All 3 classes.

- generated **23**; yangson drops **0**
- prompt dedupes **0**
- final **23**: splits train 0 / dev 23; verdicts
  invalid 10 / valid 13
- split note: the per-part dev quota (26) is filled with whole
  scenario groups (the v3/v4 `assign_splits` discipline), and
  this small part's groups total 23 records — under the quota —
  so the whole IV part lands in dev. No records were moved by
  hand; this is the established method applied to a 3-class
  tranche, disclosed here (the v230/v240 precedent, predicted
  in plan §2).
- independent verification `verify_v244_iv.py`: **23 checked,
  0 errors** (first run clean); holdout re-verified after the
  IV part landed: **12 checked, 0 errors**

## Batch 3 — SR/TE (`srte_ucseipv6`)

Generator: `gen_corpus_v244.py srte_ucseipv6`. The 3
eligible classes, 4 variants each.

- generated **24**; yangson drops **0**
- prompt dedupes **0**
- final **24**: SR 12 / TE 12; splits train 0 / dev 24 (same
  whole-group dev-quota effect as batch 2 — the part totals 24
  records, under the 26 quota, so every scenario group lands
  in dev; established method, no hand moves)
- independent verification `verify_v244_srte.py`: **24 checked,
  0 errors** (first run clean); holdout re-verified after the
  SR/TE train part landed: **12 checked, 0 errors**
