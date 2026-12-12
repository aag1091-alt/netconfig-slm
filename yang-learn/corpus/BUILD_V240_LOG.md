# Corpus v240 build log — DEPTH tranche 237 (IV + SR/TE, VirtualPortGroup/ipv6)

Plan: `yang-learn/CORPUS_V240_PLAN.md` (commit d8ddac8e3,
committed BEFORE any v240 generation; §1 correction commit
6ff2a2cd5, also before any v240 generation landed — see plan §1).
Built 2026-12-12 by the hourly self-check
(netconfig-dataset-hourly-progress) under Avinash's standing
direction as clarified 2026-12-02: dataset generation runs
freely; the ONLY thing held is model TRAINING ($0 spend, no paid
jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v236 supplied IV/SR/TE depth over the 57
VirtualPortGroup interface-native GO classes, v237 their RS,
v238 IV/SR/TE over ip and v239 its RS. This tranche supplies
IV/SR/TE over the 3 ipv6-under-VirtualPortGroup GO classes, RS
deferred to v241. This tranche launches NO training, spends $0,
and publishes nothing to Hugging Face — its records land in
later snapshots.

Generator: `gen_corpus_v240.py` (adapted from gen_corpus_v238.py;
disclosed adaptations in CORPUS_V240_PLAN.md §3: scope ip subtree
→ ipv6 subtree only (SCOPE_SUBTREE), NO_GO set replaced with the
three VirtualPortGroup ipv6 entries, class-count assertions
18/12 → 3/3, part names iv_vpgip/srte_vpgip →
iv_vpgipv6/srte_vpgipv6, holdout IP 10.238.0.1 → 10.240.0.1,
finalize base-file set extended through v239 (and the v238
generator's self-inclusion of its own additions in the
before-coverage base set corrected), RS deferral v239 → v241,
tranche 235 → 237, coverage dir v238cov → v240cov, and residual
provenance texts corrected; no labels changed). The adapted
generator was diffed against gen_corpus_v238.py (normalizing the
renamed tokens) before any generation: the only differences are
the intended version/scope/count changes above (the four adapted
verifiers diffed identically clean except the holdout verifier's
v3..v239 range text). The class derivation was re-run
pre-generation on 2026-12-12 (derive_v240.py + derive_out.txt in
hidden_files/v240probe/): exactly 3 classes (2 range /
1 enumeration), 3 SR/TE-eligible, 0 PRE_EXCLUDED — matching the
v236 probe's ipv6 GO count. Disclosed plan error: the initial
plan commit d8ddac8e3 listed three ipv6/ospf classes in §1,
written from the Loopback/ipv6 pattern before the derivation
output was read; the derivation (and the generator's runtime
class table) supply the ipv6/nd/ra trio. The plan was corrected
(commit 6ff2a2cd5) before any v240 generation landed — a first
holdout attempt started under the uncorrected plan was stopped
before completion, its partial instance files deleted, and
generation restarted from the corrected plan. All files passed
py_compile before any generation.

Baseline (counted on disk 2026-12-12, manifest accounting):
train 186,939 / dev 11,250 / holdouts 35,363; coverage 75,189 raw
/ 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v240 (generated FIRST)

Generator: `gen_corpus_v240.py holdout`. Reservations:
VirtualPortGroup name 24 only, holdout IP 10.240.0.1.

- generated **12**: IV 6 + SR 3 + TE 3
- yangson drops **0**
- prompt-overlap drops **0**
- final **12**: split held_out_v240
- independent verification `verify_v240_holdout.py`: **12
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v240.py`, `verify_v240_common.py`,
`verify_v240_holdout.py`, `verify_v240_iv.py` and
`verify_v240_srte.py` were written after the plan commit
d8ddac8e3 and are committed with this batch (same as
v20–v239 practice); no v240 generation preceded the plan
commit, and no generation landed before the §1 correction
commit 6ff2a2cd5.

## Batch 2 — IV (`iv_vpgipv6`)

Generator: `gen_corpus_v240.py iv_vpgipv6`. All 3 classes.

- generated **23**; yangson drops **0**
- prompt dedupes **0**
- final **23**: splits train 0 / dev 23; verdicts
  invalid 10 / valid 13
- split note: the per-part dev quota (26) is filled with whole
  scenario groups (the v3/v4 `assign_splits` discipline), and
  this small part's groups total 23 records — under the quota —
  so the whole IV part lands in dev. No records were moved by
  hand; this is the established method applied to a 3-class
  tranche, disclosed here (the v230 precedent, predicted in
  plan §2).
- independent verification `verify_v240_iv.py`: **23 checked,
  0 errors** (first run clean); holdout re-verified after the
  IV part landed: **12 checked, 0 errors**

## Batch 3 — SR/TE (`srte_vpgipv6`)

Generator: `gen_corpus_v240.py srte_vpgipv6`. The 3
eligible classes, 4 variants each.

- generated **24**; yangson drops **0**
- prompt dedupes **0**
- final **24**: SR 12 / TE 12; splits train 0 / dev 24 (same
  whole-group dev-quota effect as batch 2 — the part totals 24
  records, under the 26 quota, so every scenario group lands
  in dev; established method, no hand moves)
- independent verification `verify_v240_srte.py`: **24 checked,
  0 errors** (first run clean); holdout re-verified after the
  SR/TE train part landed: **12 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: **0**
- prompt dedupes: **0**
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred
  to v241; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +0 / dev +47; holdout-v240 12
- corpus total after v240: **train 186,939** / dev 11,297 /
  holdouts 35,375
- train +0 is the whole-group dev-quota outcome disclosed in
  batches 2–3 (both parts total 47 records in groups under
  the 26 quota): every v240 train/dev record lands in dev, and
  `train_v240_additions.jsonl` is an empty file by
  construction. The tranche's gain is IV/SR/TE depth in the
  dev/holdout splits over the 3 ipv6-under-VirtualPortGroup
  classes, reported as such — not padded, not hand-moved into
  train (the v230 precedent).
- coverage (strict, v3_coverage.py): before v240 75,189 raw /
  39,775 normalized → after v240 additions **75,189 raw /
  39,775 normalized** (flat by design — every in-scope
  VirtualPortGroup/ipv6 leaf was already evidenced by PM
  breadth; 97.6% of the 77,026 goal)
- manifest: `corpus/manifest_v240_addendum.json`
- git freeze check: no v1–v239 corpus file modified by this
  build (all v240 work in new files; v235 added no files)
- MILESTONE: with v240 the VirtualPortGroup tree is complete
  on the v236 probe map — interface-native (v236/v237), ip
  (v238/v239) and ipv6 (v240) all have depth; no
  protocol-subtree GO classes remain deferred. Next frontier:
  RS profiles over the VirtualPortGroup/ipv6 classes (v241 —
  very thin supply: only 2 range leaves, so the v241 plan must
  choose a reduced profile shape or fold ipv6 RS into a later
  combined tranche, as flagged in the v240 plan §5), then the
  other remaining non-reserved single-level interface list
  types (ucse, Serial, vmi, LISP, Multilink, Vif, overlay and
  smaller types), cross-family compositions, or a planned
  companion-state extension for the v235
  Port-channel-subinterface ground. Blockers unchanged (B1,
  VRF_DEF_MUST, NO_RENDERER, PCS_PARENT_MUST); reserved pools
  stay holdout-only; training held, $0 spend.
