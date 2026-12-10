# Corpus v186 build log — DEPTH tranche 183 (IV + SR/TE, Port-channel interface-native)

Plan: `yang-learn/CORPUS_V186_PLAN.md` (commit f87bd388c, committed
BEFORE any v186 generation). Built 2026-12-09 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v185 completed the Dialer RS profiles (Dialer tree
at full depth, eleventh interface type finished); this tranche
continues the remaining interface list types with Port-channel —
the largest remaining non-reserved list type, following the v93
pattern: interface-native subtrees only (106 GO classes of the
fresh v186 probe: 297 GO / 67 NO-GO / 1 PRE_EXCLUDED of 364
candidates), the 191 protocol-subtree GO classes (ospfv3 103,
isis 42, ip 35, ipv6 11) deferred to their own later tranches,
RS profiles deferred to v187. This tranche launches NO training,
spends $0, and publishes nothing to Hugging Face — its records
land in later snapshots.

Generator: `gen_corpus_v186.py` (adapted from gen_corpus_v178.py;
disclosed adaptations in CORPUS_V186_PLAN.md §3: scope
Dialer → Port-channel interface-native subtrees, NO_GO set
replaced with the 67 v186-probe Port-channel NO-GO classes,
class-count assertions 6/0 → 106/71, part names
iv_dialer/srte_dialer → iv_portchannel/srte_portchannel, holdout
IP 10.178.0.1 → 10.186.0.1, finalize base-file set extended
through v185, probe references v178 → v186, RS deferral
v179 → v187, tranche 175 → 183). The adapted generator was
diffed against gen_corpus_v178.py (normalizing the renamed
tokens) before any generation: the only differences are the
intended version/scope/count changes above. The class
derivation was run pre-generation as a confirmation count on
2026-12-09: exactly 106 classes (79 range / 27 enumeration), 71
SR/TE-eligible, 1 PRE_EXCLUDED (the evpn ethernet-segment
identifier-type class, matching the probe) — identical to the
v186 plan §1 scope. No generator bring-up fixes were needed;
all files passed py_compile before any generation.

Baseline (counted on disk 2026-12-09, manifest accounting):
train 162,761 / dev 9,128 / holdouts 28,087; coverage 75,161 raw
/ 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v186 (generated FIRST)

Generator: `gen_corpus_v186.py holdout`. Reservations:
Port-channel name 24 only, holdout IP 10.186.0.1.

- generated **354**; final **350**: IV 210, SR 70, TE 70
  (split held_out_v186); prompt-overlap drops 0
- yangson drops: **4** — IV 2 (both cases of one class:
  /native/interface/Port-channel/lisp/mobility/dynamic-eid/
  nbr-proxy-reply/requests — node-mismatch on the bad case,
  verdict disagreement on the valid case, in the holdout
  context) and SR/TE 2 (the same class's holdout scenario pair,
  before-state invalid). Dropped, never relabeled (plan §3);
  the class remains in scope for the train batches, whose
  contexts yangson arbitrates independently (the v182
  precedent)
- independent verification `verify_v186_holdout.py`: **350
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v186.py`, `verify_v186_holdout.py`,
`verify_v186_iv.py`, `verify_v186_srte.py` and
`verify_v186_common.py` were written after the plan commit
f87bd388c and are committed with this batch (same as v20–v185
practice); no v186 generation preceded the plan commit.

## Batch 2 — IV (`iv_portchannel`)

Generator: `gen_corpus_v186.py iv_portchannel`. All 106 in-scope classes.

- generated **845**; yangson drops **9**; prompt dedupes **0**
- the 9 drops are one class's full train rotation
  (V186-IV-0278–0286): /native/interface/Port-channel/lisp/
  mobility/dynamic-eid/nbr-proxy-reply/requests — the same
  class whose holdout cases dropped in batch 1; yangson
  disagrees with its intended labels in the train contexts
  too (node-mismatch / verdict), so the class contributes no
  v186 records. Dropped, never relabeled (plan §3)
- final **836**: splits train 809 / dev 27; verdicts invalid
  366 / valid 470
- independent verification `verify_v186_iv.py`: **836 checked,
  0 errors** (first run clean)

## Batch 3 — SR/TE (`srte_portchannel`)

Generator: `gen_corpus_v186.py srte_portchannel`. The 71 eligible classes only.

- generated **568**; yangson drops **8**; prompt dedupes **10**
- the 8 drops are 4 scenarios (V186-SR/TE-0169–0176, all
  before-state invalid): the lisp/mobility/dynamic-eid/
  nbr-proxy-reply/requests class's SR/TE variants — the same
  class dropped in batches 1–2; it contributes no v186
  records in any family. Dropped, never relabeled (plan §3)
- final **550**: splits train 524 / dev 26; families SR 275 /
  TE 275
- independent verification `verify_v186_srte.py`: **550
  checked, 0 errors** (first run clean)

## Drops summary (whole build)

- yangson drops: 21 total (holdout 4, IV 9, SR/TE 8) — every
  drop is the single class /native/interface/Port-channel/
  lisp/mobility/dynamic-eid/nbr-proxy-reply/requests, whose
  intended labels yangson disagrees with in every context
  probed here despite its 2/2 GO in the v186 probe's first
  bad/valid pair; dropped, never relabeled, so the class
  contributes no v186 records
- prompt-collision dedupes: 10 (all in the SR/TE batch)
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred
  to v187; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +1,333 / dev +53; holdout-v186 350
- corpus total after v186: **train 164,094** / dev 9,181 /
  holdouts 28,437
- coverage (strict, v3_coverage.py): before v186 75,161 raw /
  39,775 normalized → after v186 additions **75,161 raw /
  39,775 normalized** (flat by design — every
  /native/interface/Port-channel leaf was already evidenced
  by the v5–v21 PM breadth; 97.6% of the 77,026 goal)
- manifest: `corpus/manifest_v186_addendum.json`
- git freeze check: no v1–v185 corpus file modified by this
  build (all v186 work in new files)
- holdout re-verified after all train parts landed: **350
  checked, 0 errors**
- MILESTONE: with v186 the Port-channel interface-native
  subtrees have full IV/SR/TE depth over the v186 probe map
  (105 of 106 GO classes evidenced; the lisp nbr-proxy-reply
  class dropped in full, above). Next frontier: RS profiles
  over the Port-channel range classes (v187), then the
  deferred Port-channel protocol subtrees (ospfv3 first,
  then isis/ip/ipv6 — 191 GO classes) and the remaining
  non-reserved interface list types. Blockers unchanged
  (B1, VRF_DEF_MUST, NO_RENDERER); reserved pools stay
  holdout-only; training held, $0 spend.
