# Corpus v216 build log — DEPTH tranche 213 (IV + SR/TE, Vlan interface-native subtrees)

Plan: `yang-learn/CORPUS_V216_PLAN.md` (commit 6e43378f1,
committed BEFORE any v216 generation). Built 2026-12-11 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v215 completed all four deferred
Virtual-Template protocol subtrees, completing the
Virtual-Template map (the 14th interface type), and named the
next frontier: the remaining non-reserved interface list types.
This tranche opens the fifteenth interface type — **Vlan**,
tied-largest remaining non-reserved list type (1,654 wide facts,
tied with Port-channel-subinterface; re-verified 2026-12-11:
NOT one of the twenty-nine reserved holdout lists,
NO_TRAIN_LISTS21 in gen_corpus_v21.py; tie-break disclosed in
the plan: Port-channel-subinterface is a nested two-level list
whose chain handling is not in the established generator, while
Vlan is a single-level list matching it exactly) — following
the v206 pattern: interface-native subtrees only (94 GO classes
of the fresh v216 probe), the 191 protocol-subtree GO classes
(ospfv3 103, isis 42, ip 35, ipv6 11) deferred to their own
later tranches, RS deferred to v217. This tranche launches NO
training, spends $0, and publishes nothing to Hugging Face —
its records land in later snapshots.

Generator: `gen_corpus_v216.py` (adapted from gen_corpus_v206.py;
disclosed adaptations in CORPUS_V216_PLAN.md §3: scope
Virtual-Template → Vlan interface-native subtrees, NO_GO set
replaced with the 56 v216-probe Vlan NO-GO classes, class-count
assertions 60/32 → 94/59, part names
iv_virtualtemplate/srte_virtualtemplate → iv_vlan/srte_vlan,
holdout IP 10.206.0.1 → 10.216.0.1, finalize base-file set
extended through v215, RS deferral v207 → v217, tranche
203 → 213, key-type texts updated to Vlan's uint16 1..4094,
probe/count/date texts updated to the v216 probe values; three
residual split-string counts — the docstring's "the 60"
in-scope count, the docstring's "226 GO" probe count and the
finalize blocker text's "(327 candidates)" — were corrected
in-place before any generation, no labels changed). The adapted
generator was diffed against gen_corpus_v206.py (normalizing the
renamed tokens) before any generation: the only differences are
the intended version/scope/profile changes above (the four
adapted verifiers diffed identically clean). The class
derivation was re-run pre-generation on 2026-12-11
(derive_v216.py + derive_out.txt in hidden_files/v216probe/):
exactly 94 classes (71 range / 23 enumeration), 59
SR/TE-eligible, 0 PRE_EXCLUDED — matching the v216 probe's
interface-native GO count. All files passed py_compile before
any generation.

Baseline (counted on disk 2026-12-11, manifest accounting):
train 176,870 / dev 10,322 / holdouts 32,325; coverage 75,175 raw
/ 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v216 (generated FIRST)

Generator: `gen_corpus_v216.py holdout`. Reservations:
Vlan name 24 only, holdout IP 10.216.0.1.

- generated **306**: IV 188 + SR 59 + TE 59
- yangson drops **4** — all four from the single class
  `/native/interface/Vlan/lisp/mobility/dynamic-eid/nbr-proxy-reply/requests`
  (uint8 range 0..5): its two holdout IV cases (bad −2:
  node-mismatch; valid 3: verdict invalid) and its holdout
  SR/TE pair (before: invalid) were dropped, never relabeled.
  The class's train-context probe cases were GO and it stays
  in scope for the train batches; it simply has no holdout
  coverage in v216, disclosed here.
- prompt-overlap drops **0**
- final **302**: IV 186 / SR 58 / TE 58, split held_out_v216
- independent verification `verify_v216_holdout.py`: **302
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v216.py`, `verify_v216_common.py`,
`verify_v216_holdout.py`, `verify_v216_iv.py` and
`verify_v216_srte.py` were written after the plan commit
6e43378f1 and are committed with this batch (same as v20–v215
practice); no v216 generation preceded the plan commit.

## Batch 2 — IV (`iv_vlan`)

Generator: `gen_corpus_v216.py iv_vlan`. All 94 classes.

- generated **756**; yangson drops **9** — all 9 are the
  train cases of the same lisp class as the holdout drops
  (`/native/interface/Vlan/lisp/mobility/dynamic-eid/nbr-proxy-reply/requests`,
  record IDs V216-IV-0319–0327: 4 node-mismatch / 5 verdict);
  its fuller generator states are rejected by yangson in
  every context, so the class contributes no IV records to
  v216 — dropped, never relabeled, disclosed here (the
  established drop mechanism; cf. the SR/TE drop precedents
  in earlier tranches)
- prompt dedupes **0**
- final **747**: splits train 720 / dev 27; verdicts
  invalid 326 / valid 421
- independent verification `verify_v216_iv.py`: **747 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **302 checked, 0 errors**

## Batch 3 — SR/TE (`srte_vlan`)

Generator: `gen_corpus_v216.py srte_vlan`. The 59
eligible classes, 4 variants each.

- generated **472**; yangson drops **8** — 4 scenario pairs
  (before: invalid), all 4 variants of the same lisp class
  as batches 1–2 (`/native/interface/Vlan/lisp/mobility/dynamic-eid/nbr-proxy-reply/requests`);
  the class contributes no SR/TE records to v216 either
- prompt dedupes **6**
- final **458**: SR 229 / TE 229; splits train 432 / dev 26
- independent verification `verify_v216_srte.py`: **458
  checked, 0 errors** (first run clean)

## Drops summary (whole build)

- yangson drops: **21** — holdout 4, IV 9, SR/TE 8, every
  one from the single lisp nbr-proxy-reply/requests class
  disclosed in each batch above; that class has no v216
  depth (its minimal probe cases passed, its fuller
  generator states do not — dropped, never relabeled)
- prompt-collision dedupes: 6 (all SR/TE)
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred to
  v217; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +1,152 / dev +53; holdout-v216 302
- corpus total after v216: **train 178,022** / dev 10,375 /
  holdouts 32,627
- coverage (strict, v3_coverage.py): before v216 75,175 raw /
  39,775 normalized → after v216 additions **75,175 raw /
  39,775 normalized** (flat — every in-scope leaf was already
  evidenced by the v5–v21 PM breadth; 97.6% of the 77,026 goal;
  the v206 Virtual-Template-native tranche was likewise flat)
- manifest: `corpus/manifest_v216_addendum.json`
- git freeze check: no v1–v215 corpus file modified by this
  build (all v216 work in new files)
- MILESTONE: with v216 the Vlan interface-native subtrees have
  IV/SR/TE depth over the v216 probe map (94 GO classes, one
  class — lisp nbr-proxy-reply/requests — contributing no
  records after yangson drops, disclosed above). Next
  frontier: RS profiles over these classes (v217), then the
  deferred Vlan protocol subtrees (ospfv3 first — 191 GO
  classes), the remaining non-reserved interface list types,
  cross-family compositions, or the held B1 library
  extension. Blockers unchanged (B1, VRF_DEF_MUST,
  NO_RENDERER); reserved pools stay holdout-only; training
  held, $0 spend.
