# Corpus v76 build log — DEPTH tranche 74 (IV + SR/TE, cef + device-tracking + vlan trees)

Plan: `yang-learn/CORPUS_V76_PLAN.md` (commit 1203cace, committed
BEFORE any v76 generation). IV + SR/TE only for `/native/cef/`,
`/native/device-tracking/` and `/native/vlan/` (Cisco-IOS-XE-cef /
Cisco-IOS-XE-device-tracking / Cisco-IOS-XE-vlan, all in the scoped
library); RS deferred to v77. Probes: 63 candidates, 54 GO classes
(19 cef / 21 device-tracking / 14 vlan), 9 NO-GO excluded at plan
time (all under `/native/vlan/configuration-entry/`). Method:
pyang facts only, yangson verdicts only, fresh reserved holdout
first with zero overlap, independent verification per batch,
direct-to-main commits, no Co-Authored-By trailer, $0 spend, no
training.

Baseline: train 107,452 / dev 4,887 / holdouts 11,625; coverage
75,081 raw / 39,745 normalized (97.4% of the 77,026 goal).

## Batch 1 — Holdout-v76 (2026-12-04)

Generator: `gen_corpus_v76.py holdout`. IV + SR/TE from the plan §2
reservations only (HOLD76VC / pid 7600 / 10.98.0.1 + disjoint value
pools; 43 context-invariant classes waived per plan §2, the v72
pattern).

- total **191**: instance_validity 107, state_reconstruction 42,
  typed_edit 42
- yangson drops: IV 1 (node-mismatch — the
  `/native/vlan/filter/vlan-lists` bad case: yangson rejects the
  leaf-list value but its rejection detail does not name the
  expected node in the form validate4 requires), SR/TE 2 (one
  pair, apply-mismatch — the same leaf-list class: the transparent
  applier does not reproduce leaf-list edits). Both drops are the
  single leaf-list class in the GO supply; reported, never
  relabeled, no state enriched to rescue the class
- prompt-overlap dedupes: **0** — zero-overlap gate inside the
  generator (against all v1–v75 train/dev files, parts_v3–v75,
  holdout-v3–v75, held_out_v3, bench v1) passed before writing
- independent verification: `verify_v76_holdout.py` (fresh code:
  split field, reservation — HOLD76VC tokens where the class is
  not context-invariant, zero overlap vs all other files, every
  verdict re-evaluated against the on-disk instance files):
  **191 checked, 0 errors** (first run clean)

Note: `gen_corpus_v76.py`, `verify_v76_holdout.py`,
`verify_v76_iv.py`, `verify_v76_srte.py` and
`verify_v76_common.py` were written after the plan commit 1203cace
and are committed with this batch (same as v20–v75 practice); no
v76 generation preceded the plan commit.

## Batch 2 — IV cef+device-tracking+vlan (2026-12-04)

Generator: `gen_corpus_v76.py iv_vdtc`. All 54 GO classes, matched
train-context cases (range: both boundary bads + valids split
across two contexts; enumeration: bad + all members).

- generated **445** records; yangson drops **4** (all
  node-mismatch, all the `/native/vlan/filter/vlan-lists`
  leaf-list bad cases — same shape as the holdout drop, reported
  never relabeled)
- prompt dedupes **84** — for the 43 context-invariant classes the
  two train contexts build identical states, so the duplicated
  bad-value cases collapse under dedupe (counted, not padded)
- final **357**: instance_validity 357 (invalid 116 / valid 241);
  splits train 325 / dev 32
- independent verification `verify_v76_iv.py` (fresh code: zero
  overlap vs prior files and holdout-v76, no holdout marker, every
  verdict re-evaluated against the on-disk instance files):
  **357 checked, 0 errors** (first run clean)

## Batch 3 — SR/TE cef+device-tracking+vlan (2026-12-04)

Generator: `gen_corpus_v76.py srte_vdtc`. Paired
state_reconstruction / typed_edit over the 43 eligible classes,
op rotation set/add/unset by class index, 4 variants each.

- generated **344** records; yangson drops **8** (all
  apply-mismatch, all four scenario pairs of the
  `/native/vlan/filter/vlan-lists` leaf-list class — the
  transparent applier does not reproduce leaf-list edits; same
  disclosed shape as the holdout pair drop, never relabeled)
- prompt dedupes **24** (variant collisions on context-invariant
  classes with small value pools, incl. the single-member
  pref-limit enumerations — counted, not padded)
- final **312**: state_reconstruction 156 / typed_edit 156;
  splits train 286 / dev 26
- independent verification `verify_v76_srte.py` (fresh code: zero
  overlap vs prior files, holdout-v76 and the IV part, no holdout
  marker, yangson validity of every before/after file,
  independent apply-check): **312 checked, 0 errors** (first run
  clean); holdout re-verified after both train parts landed in
  the finalize cross-check below

## Drops summary (whole build)

- yangson drops: IV 4 + SR/TE 8 (train parts), IV 1 + SR/TE 2
  (holdout) — every drop is the single leaf-list class
  `/native/vlan/filter/vlan-lists` (node-mismatch on its bad
  cases, apply-mismatch on its SR/TE pairs); reported, never
  relabeled
- prompt-collision dedupes: holdout 0, IV 84, SR/TE 24 (the
  context-invariant two-context / variant collapses disclosed in
  batches 2–3)
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS
  cef/device-tracking/vlan profiles are deferred to v77; PM
  breadth exhausted at v21, PV NO_RENDERER

## Finalize (2026-12-04)

`gen_corpus_v76.py finalize` assembled the IV part (357) and the
SR/TE part (312) into `train_v76_additions.jsonl` (**611**) and
`dev_v76_additions.jsonl` (**58**) and wrote
`manifest_v76_addendum.json`. By family: train = IV 325, SR 143,
TE 143; dev = IV 32, SR 13, TE 13.

Strict coverage (v3_coverage.py accounting, file set = v75 set +
v76 train/dev additions): **75,085 raw / 39,749 normalized**
(of 154,052 / 68,248 eligible; 75,085 raw = 97.4% of the
77,026-path 50% goal) — **+4/+4 vs v75**: four leaves first
directly evidenced by v76 IV/SR/TE records; the rest of the
tranche is depth over leaves already PM-evidenced, as planned.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v76 (gated in-generator; independently verified by
verify_v76_holdout.py / verify_v76_iv.py / verify_v76_srte.py,
all 0 errors; holdout re-verified after both train parts
landed: 191 checked, 0 errors). Git freeze check: since the v75
coverage commit e8aad7e8, only the v76 plan, generator, verifiers
and v76 files were created — no v1–v75 corpus file, generator,
or the scoped library was touched (the untracked
docs/CLARIFY_BENCHMARK_SCOPE.md, outputs/ and yang-learn/tinker-*
entries predate or are unrelated to this build).

Corpus totals after v76: **train 107,452 + 611 = 108,063**;
dev (incl. base) 4,887 + 58 = 4,945; holdouts 11,625 + 191
(v76) = 11,816.

Blockers carried (unchanged): B1 (BGP/RIP PM-only — scoped
library unmodified; the same absence documented in v61 for
EIGRP, NHRP, Cisco-IOS-XE-ip and Cisco-IOS-XE-umbrella, in the
v72 plan inventory for most other never-probed subtrees, and in
the v76 plan §1 for Cisco-IOS-XE-mdns-gateway),
VRF_DEF_MUST, NO_RENDERER for PV on the new families.
MILESTONE: with v76 the cef, device-tracking and vlan trees have
IV/SR/TE depth over all 54 yangson-arbitrable classes probed in
the v76 plan §1 (RS over the range classes is deferred to v77;
the vlan/filter/vlan-lists leaf-list class keeps IV-valid depth
only — its bad cases and SR/TE pairs are the build's only drops).
Next frontiers: RS profiles over the v76 range classes (v77),
cross-family compositions, or new arbitrable ground. The 20,220
interface facts at the reserved lists stay holdout-only by
design, as do the 2,300 non-interface facts in the v5/v6
reserved hash slices.
Token counts not computed (tokenizer file absent on this VM,
same as v4–v75).
