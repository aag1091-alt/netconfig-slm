# Corpus v196 build log — DEPTH tranche 193 (IV + SR/TE, Tunnel interface-native subtrees)

Plan: `yang-learn/CORPUS_V196_PLAN.md` (commit 50907dfee,
committed BEFORE any v196 generation). Built 2026-12-10 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v195 completed the Port-channel tree (the
twelfth interface type) at full depth; this tranche opens the
thirteenth — **Tunnel**, the largest remaining non-reserved
interface list type (1,729 wide facts) — following the v186
pattern: interface-native subtrees only (40 GO classes of the
fresh v196 probe), the 190 protocol-subtree GO classes
(ospfv3 103, isis 41, ip 35, ipv6 11) deferred to their own
later tranches, RS deferred to v197. This tranche launches NO
training, spends $0, and publishes nothing to Hugging Face — its
records land in later snapshots.

Generator: `gen_corpus_v196.py` (adapted from gen_corpus_v186.py;
disclosed adaptations in CORPUS_V196_PLAN.md §3: scope
Port-channel → Tunnel interface-native subtrees, NO_GO set
replaced with the 81 v196-probe Tunnel NO-GO classes,
class-count assertions 106/71 → 40/16, part names
iv_portchannel/srte_portchannel → iv_tunnel/srte_tunnel,
holdout IP 10.186.0.1 → 10.196.0.1, finalize base-file set
extended through v195, RS deferral v187 → v197, tranche
183 → 193, key-type texts updated to Tunnel's uint32
0..2147483647, probe/count/date texts updated to the v196 probe
values). The adapted generator was diffed against
gen_corpus_v186.py (normalizing the renamed tokens) before any
generation: the only differences are the intended
version/scope/count changes above. The class derivation was
re-run pre-generation on 2026-12-10 (derive_v196.py +
derive_out.txt in hidden_files/v196probe/): exactly 40 classes
(36 range / 4 enumeration), 16 SR/TE-eligible, 0 PRE_EXCLUDED —
matching the v196 probe's interface-native GO count. No
generator bring-up fixes were needed; all files passed
py_compile before any generation.

Baseline (counted on disk 2026-12-10, manifest accounting):
train 168,119 / dev 9,534 / holdouts 29,665; coverage 75,168 raw
/ 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v196 (generated FIRST)

Generator: `gen_corpus_v196.py holdout`. Reservations: Tunnel
name 24 only, holdout IP 10.196.0.1.

- generated **112**: IV 80 + SR 16 + TE 16
- yangson drops **4** (all on the lisp
  mobility/dynamic-eid/nbr-proxy-reply/requests class — the same
  class that dropped in v186: IV HIV-019 node-mismatch +
  HIV-020 verdict, SR/TE pair HSR-009/HTE-010 before:invalid;
  dropped, never relabeled)
- prompt-overlap drops **0**
- final **108**: IV 78 / SR 15 / TE 15, split held_out_v196
- independent verification `verify_v196_holdout.py`: **108
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v196.py`, `verify_v196_common.py`,
`verify_v196_holdout.py`, `verify_v196_iv.py` and
`verify_v196_srte.py` were written after the plan commit
50907dfee and are committed with this batch (same as v186–v195
practice); no v196 generation preceded the plan commit.

## Batch 2 — IV (`iv_tunnel`)

Generator: `gen_corpus_v196.py iv_tunnel`. All 40 classes.

- generated **341**; yangson drops **9** — all 9 records of the
  lisp mobility/dynamic-eid/nbr-proxy-reply/requests class
  (node-mismatch 4 / verdict 5; the v186 precedent for this
  class, dropped never relabeled); prompt dedupes **0**
- final **332**: splits train 301 / dev 31; verdicts
  invalid 148 / valid 184
- independent verification `verify_v196_iv.py`: **332 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **108 checked, 0 errors**

## Batch 3 — SR/TE (`srte_tunnel`)

Generator: `gen_corpus_v196.py srte_tunnel`. The 16 eligible
classes, 4 variants each.

- generated **128**; yangson drops **8** — all 8 records (4
  SR/TE pairs) of the lisp nbr-proxy-reply/requests class
  (before:invalid; same class as batches 1–2, dropped never
  relabeled); prompt dedupes **2**
- final **118**: SR 59 / TE 59; splits train 92 / dev 26
- independent verification `verify_v196_srte.py`: **118
  checked, 0 errors** (first run clean)

## Drops summary (whole build)

- yangson drops: **21** — holdout 4, IV 9, SR/TE 8; every drop
  is the lisp mobility/dynamic-eid/nbr-proxy-reply/requests
  class (the v186 precedent class: its fuller train/holdout
  states yangson rejects at a node other than the target leaf
  or as before:invalid, although its 2 probe cases arbitrated
  GO); dropped, never relabeled
- prompt-collision dedupes: 2 (both SR/TE)
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred to
  v197; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +393 / dev +57; holdout-v196 108
- corpus total after v196: **train 168,512** / dev 9,591 /
  holdouts 29,773
- coverage (strict, v3_coverage.py): before v196 75,168 raw /
  39,775 normalized → after v196 additions **75,168 raw /
  39,775 normalized** (flat — every in-scope leaf was already
  evidenced by the v5–v21 PM breadth; 97.6% of the 77,026 goal;
  the v186 Port-channel-native tranche was likewise flat)
- manifest: `corpus/manifest_v196_addendum.json`
- git freeze check: no v1–v195 corpus file modified by this
  build (all v196 work in new files)
- MILESTONE: with v196 the Tunnel interface-native subtrees
  have IV/SR/TE depth over the v196 probe map (40 GO classes;
  the lisp nbr-proxy-reply class keeps probe-level evidence
  only — all its generated records yangson-dropped, as in
  v186). Next frontier: RS profiles over these classes (v197),
  then the deferred Tunnel protocol subtrees (ospfv3 first —
  190 GO classes), the remaining non-reserved interface list
  types, cross-family compositions, or the held B1 library
  extension. Blockers unchanged (B1, VRF_DEF_MUST,
  NO_RENDERER); reserved pools stay holdout-only; training
  held, $0 spend.
