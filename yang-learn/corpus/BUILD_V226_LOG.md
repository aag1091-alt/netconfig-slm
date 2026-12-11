# Corpus v226 build log — DEPTH tranche 223 (IV + SR/TE, Loopback interface-native subtrees)

Plan: `yang-learn/CORPUS_V226_PLAN.md` (commit 057814589,
committed BEFORE any v226 generation). Built 2026-12-11 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v225 completed the Vlan map (the 15th
interface type) and named the next frontier: the remaining
non-reserved interface list types. This tranche opens the
sixteenth interface type — **Loopback**, the largest remaining
non-reserved single-level list type (1,277 wide facts;
Port-channel-subinterface deferred as a nested two-level list,
per the v216 tie-break) — following the v216 pattern:
interface-native subtrees only (15 GO classes of the fresh v226
probe), the 153 protocol-subtree GO classes (ospfv3 103, isis 4,
ip 35, ipv6 11) deferred to their own later tranches, RS
deferred to v227. This tranche launches NO training, spends $0,
and publishes nothing to Hugging Face — its records land in
later snapshots.

Generator: `gen_corpus_v226.py` (adapted from gen_corpus_v216.py;
disclosed adaptations in CORPUS_V226_PLAN.md §3: scope
Vlan → Loopback interface-native subtrees, NO_GO set replaced
with the 33 v226-probe Loopback NO-GO classes, class-count
assertions 94/59 → 15/8, part names
iv_vlan/srte_vlan → iv_loopback/srte_loopback, holdout IP
10.216.0.1 → 10.226.0.1, finalize base-file set extended
through v225, RS deferral v217 → v227, tranche 213 → 223,
key-type texts updated to Loopback's uint32 0..2147483647).
The adapted generator was diffed against gen_corpus_v216.py
(normalizing the renamed tokens) before any generation: the
only differences are the intended version/scope/count changes
above (the four adapted verifiers diffed identically clean).
The class derivation was re-run pre-generation on 2026-12-11
(derive_v226.py + derive_out.txt in hidden_files/v226probe/):
exactly 15 classes (12 range / 3 enumeration), 8 SR/TE-eligible,
0 PRE_EXCLUDED — matching the v226 probe's interface-native GO
count. All files passed py_compile before any generation.

Baseline (counted on disk 2026-12-11, manifest accounting):
train 182,047 / dev 10,728 / holdouts 33,855; coverage 75,182 raw
/ 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v226 (generated FIRST)

Generator: `gen_corpus_v226.py holdout`. Reservations:
Loopback name 24 only, holdout IP 10.226.0.1.

- generated **46**: IV 30 + SR 8 + TE 8
- yangson drops **4** — all four from the single class
  `/native/interface/Loopback/lisp/mobility/dynamic-eid/nbr-proxy-reply/requests`
  (uint8 range 0..5): its two holdout IV cases (bad −2:
  node-mismatch; valid 3: verdict invalid) and its holdout
  SR/TE pair (before: invalid) were dropped, never relabeled —
  the same class that dropped in every context in v216. The
  class's train-context probe cases were GO and it stays in
  scope for the train batches; it simply has no holdout
  coverage in v226, disclosed here.
- prompt-overlap drops **0**
- final **42**: IV 28 / SR 7 / TE 7, split held_out_v226
- independent verification `verify_v226_holdout.py`: **42
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v226.py`, `verify_v226_common.py`,
`verify_v226_holdout.py`, `verify_v226_iv.py` and
`verify_v226_srte.py` were written after the plan commit
057814589 and are committed with this batch (same as
v20–v225 practice); no v226 generation preceded the plan
commit.

## Batch 2 — IV (`iv_loopback`)

Generator: `gen_corpus_v226.py iv_loopback`. All 15 classes.

- generated **122**; yangson drops **9** — all 9 are the
  train cases of the same lisp class as the holdout drops
  (`/native/interface/Loopback/lisp/mobility/dynamic-eid/nbr-proxy-reply/requests`,
  record IDs V226-IV-0037–0045: 4 node-mismatch / 5 verdict);
  its fuller generator states are rejected by yangson in
  every context, so the class contributes no IV records to
  v226 — dropped, never relabeled, disclosed here (the
  established drop mechanism; cf. the v216 precedent, where
  the same class dropped identically under Vlan)
- prompt dedupes **0**
- final **113**: splits train 81 / dev 32; verdicts
  invalid 50 / valid 63
- independent verification `verify_v226_iv.py`: **113 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **42 checked, 0 errors**

## Batch 3 — SR/TE (`srte_loopback`)

Generator: `gen_corpus_v226.py srte_loopback`. The 8
eligible classes, 4 variants each.

- generated **64**; yangson drops **8** — 4 scenario pairs
  (before: invalid), all 4 variants of the same lisp class
  as batches 1–2 (`/native/interface/Loopback/lisp/mobility/dynamic-eid/nbr-proxy-reply/requests`);
  the class contributes no SR/TE records to v226 either
- prompt dedupes **2** — the crypto/ipsec/fragmentation v2
  scenario pair (group accounting: every other eligible class
  retains all 4 variants)
- final **54**: SR 27 / TE 27; splits train 28 / dev 26
- independent verification `verify_v226_srte.py`: **54
  checked, 0 errors** (first run clean)

## Drops summary (whole build)

- yangson drops: **21** — holdout 4, IV 9, SR/TE 8, every
  one from the single lisp nbr-proxy-reply/requests class
  (the v216 Vlan precedent: the same class dropped in every
  context there too; dropped, never relabeled)
- prompt dedupes: **2** (SR/TE fragmentation v2 pair)
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred
  to v227; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +109 / dev +58; holdout-v226 42
- corpus total after v226: **train 182,156** / dev 10,786 /
  holdouts 33,897
- coverage (strict, v3_coverage.py): before v226 75,182 raw /
  39,775 normalized → after v226 additions **75,182 raw /
  39,775 normalized** (flat by design — every in-scope
  Loopback leaf was already evidenced by PM breadth; 97.6% of
  the 77,026 goal)
- manifest: `corpus/manifest_v226_addendum.json`
- git freeze check: no v1–v225 corpus file modified by this
  build (all v226 work in new files)
- MILESTONE: with v226 the Loopback interface-native subtrees
  have full IV/SR/TE depth over the v226 probe map (14 of 15
  classes evidenced; the lisp nbr-proxy-reply/requests class
  arbitrated GO in the probe's minimal states but drops in
  every fuller generator context, as in v216). Next frontier:
  RS profiles over the Loopback native classes (v227), then
  the deferred Loopback protocol subtrees (ospfv3 first),
  the other non-reserved interface list types, cross-family
  compositions, or the held B1 library extension. Blockers
  unchanged (B1, VRF_DEF_MUST, NO_RENDERER); reserved pools
  stay holdout-only; training held, $0 spend.
