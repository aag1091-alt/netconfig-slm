# Corpus v22 build log — DEPTH tranche 20 (IV + SR/TE, router IS-IS)

Plan: `yang-learn/CORPUS_V22_PLAN.md` (commit 1881f77, before any
v22 generation). Direction: Avinash, in chat 2026-11-30 — focus
only on generating the dataset, do not wait for Codex's review.
Launched by the hourly self-check 2026-12-01 ~16:25 PT. Method:
pyang facts only; yangson verdicts only, scoped library
unmodified (B1 stands, BGP/RIP PM-only); this tranche is IV +
SR/TE only for `/native/router/isis` (PV NO_RENDERER, RS
deferred per plan §3). $0 spend, no training, no publishing.

Baseline (line-counted 2026-12-01): train 77,317 (v1 1,047 + v2
371 + v3 2,782 + v4 5,213 + v5 22,419 + v6 19,732 + v7 3,562 +
v8 3,508 + v9 3,283 + v10 2,833 + v11 2,317 + v12 1,626 + v13
1,280 + v14 1,244 + v15 1,244 + v16 1,231 + v17 1,217 + v18
1,203 + v19 968 + v20 217 + v21 20); dev (incl. base) 3,211;
holdouts 250 (v3) + 223 (v4) + 307 (v5) + 162 (v6) + 90 (v7) +
90 (v8) + 90 (v9) + 90 (v10) + 90 (v11) + 90 (v12) + 90 (v13) +
90 (v14) + 90 (v15) + 90 (v16) + 90 (v17) + 90 (v18) + 90 (v19)
+ 90 (v20) + 90 (v21) = 2,292.
Coverage after v21: 74,932 raw / 39,596 normalized of 154,052 /
68,248 eligible (97.3% of the 77,026-path 50% goal). This is a
depth tranche over leaves already PM-evidenced in v5/v6, so
coverage is expected to stay flat; the gain is IV/SR/TE depth
on a previously PM-only family.

Probes (plan §1, run pre-generation 2026-12-01, 37 instances,
yangson via validate_instances.py): all ten classes GO —
lsp-mtu / lsp-refresh-interval / max-lsp-lifetime /
max-area-addresses / fast-flood/number / psnp-interval/number
ranges (YangTypeError at the leaf), is-type/levels enumeration,
is-type/backdoor when-gate (SchemaError at /is-type}),
protocol/shutdown must (SemanticError), nsf cisco/ietf musts
(SemanticError, incl. the both-true mutual-exclusion trap).
NO-GO: a NET-pattern class — `net/tag` typedef isis-net is a
plain string with no pattern; yangson accepted "49.0001.123",
so no such class is generated.

Reservations (plan §2, fixed before generation): holdout NETs
49.0099.1000.0000.9901.00 + 49.0099.1000.0000.9902.00 and
per-class holdout value pools disjoint from train pools; train
NETs 49.0001.1921.6800.1001.00 / 49.0001.1921.6800.1002.00 /
49.0002.1921.6800.2001.00. Holdout-v22 is generated FIRST.


## Batch 1 — Holdout-v22 (2026-12-01)

Generator: `gen_corpus_v22.py holdout`. IV + SR/TE from
reserved material only (plan §2): holdout NETs
49.0099.1000.0000.9901.00 / 49.0099.1000.0000.9902.00 and
per-class holdout value pools.

- total **43**: instance_validity 23, state_reconstruction 10,
  typed_edit 10 (10 IS-IS scenarios × SR/TE pair)
- yangson drops: 0 (IV 0, SR/TE 0 — every intended label
  confirmed, every SR/TE pair apply-checked in-generator)
- zero-overlap gate inside the generator (against all v1–v21
  train/dev files, parts_v4–parts_v21, holdout-v3–v21, bench
  v1) passed before writing: 0 dropped
- independent verification: `verify_v22_holdout.py` (fresh
  code: zero overlap vs all prior files, train-NET exclusion,
  yangson re-validation of every on-disk instance/before/after
  file, independent apply-check): **43 checked, 0 errors**

Note: `gen_corpus_v22.py`, `verify_v22_holdout.py`,
`verify_v22_iv.py`, `verify_v22_srte.py` and
`verify_v22_common.py` were written after the plan commit
1881f77 and are committed with this batch (same as v20/v21);
no v22 generation preceded the plan commit.


## Batch 2 — IV IS-IS (2026-12-01)

Generator: `gen_corpus_v22.py iv_isis`. The ten probed classes
(plan §1), each with matched valid controls, two rounds over
the train NET/value domains (round B range bads carry a NET
companion so prompts stay distinct).

- generated **65** records: invalid 33 / valid 32
- by class: six range classes (lsp-mtu, lsp-refresh-interval,
  max-lsp-lifetime, max-area-addresses, fast-flood/number,
  psnp-interval/number) 8 each = 48; levels enumeration 5;
  backdoor when-gate 3; shutdown must 4; nsf musts 5
- yangson drops: **0** — every intended verdict confirmed,
  every invalid rejected at the expected node
- prompt dedupe vs all prior files + holdout-v22: 0 dropped
- splits: train 54 / dev 11 (group-ordered quota 10)
- independent verification `verify_v22_iv.py` (fresh code:
  zero overlap vs prior files and holdout-v22, holdout-NET
  exclusion, yangson re-validation of every on-disk instance
  file): **65 checked, 0 errors**


## Batch 3 — SR/TE IS-IS (2026-12-01)

Generator: `gen_corpus_v22.py srte_isis`. Ten scenario
templates (set lsp-mtu, set lsp-refresh-interval, set
max-area-addresses, add fast-flood, add psnp-interval, add
NET entry, remove NET entry, set is-type levels, add protocol
shutdown with NET present, unset lsp-mtu) × 4 variants, each
as a state_reconstruction + typed_edit pair, apply-checked
in-generator with the v4 transparent-path applier.

- generated **80** records; yangson drops: **0** (every
  before/after state valid, every pair apply-checked)
- prompt dedupe: **6 dropped**, all legitimate collisions,
  reported not padded:
  - `isis_set_levels:v1` pair — its NET-free before state +
    sentence are identical to holdout-v22's reserved
    set_levels scenario (level-1 → level-2-only); the holdout
    was generated first and wins, exactly as designed
  - `isis_add_net:v3` pair — identical to v1 (same base
    lsp-mtu 1492, same NET added)
  - `isis_add_shutdown:v3` pair — identical to v1 (same base
    NET, same sentence)
- final **74**: state_reconstruction 37 / typed_edit 37;
  splits train 66 / dev 8 (group-ordered quota 8)
- independent verification `verify_v22_srte.py` (fresh code:
  zero overlap vs prior files, holdout-v22 and the IV part,
  holdout-NET exclusion, yangson re-validation of every
  on-disk before/after file, independent apply-check):
  **74 checked, 0 errors**


## Drops summary (whole build)

- yangson drops: 0 (holdout 0, IV 0, SR/TE 0 — every intended
  label confirmed by yangson; intended labels are dropped,
  never relabeled, when yangson disagrees — none did)
- prompt-collision dedupes: 6, all in SR/TE (detailed in
  batch 3: one train pair lost to the earlier holdout's
  identical reserved scenario, two pairs intra-train
  duplicates) — reported, not padded
- ambiguous-schema exclusions: none new; both ATM
  load-interval paths remain excluded by construction in the
  PM generators (not touched by this depth tranche)
- relabels: 0; padding: none
- PM / PV / RS: not generated in this tranche — depth-only
  scope per plan (PV NO_RENDERER; RS deferred, needs new
  declarative predicate design over IS-IS instances)

## Finalize (2026-12-01)

`gen_corpus_v22.py finalize` assembled the IV part (65) and
the SR/TE part (74) into `train_v22_additions.jsonl` (**120**)
and `dev_v22_additions.jsonl` (**19**) and wrote
`manifest_v22_addendum.json`. By family: train = IV 54, SR 33,
TE 33; dev = IV 11, SR 4, TE 4.

Strict coverage (v3_coverage.py accounting, file set = v21
set + v22 train/dev additions): **74,932 → 74,934 raw** and
**39,596 → 39,598 normalized** (of 154,052 / 68,248 eligible;
74,934 raw = 97.3% of the 77,026-path 50% goal). The plan
expected coverage to stay flat (the IS-IS leaves were already
PM-evidenced); strict accounting in fact credits +2 raw /
+2 normalized — two leaves whose first direct evidence is an
IV/SR/TE record rather than a PM record. The tranche's gain
is depth, not breadth, either way.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v22 (gated in-generator; independently verified by
verify_v22_iv.py / verify_v22_srte.py / verify_v22_holdout.py).
Git freeze check: since the v21 finalize commit bd2d476, only
v22 files were created — no v1–v21 corpus file, generator, or
the scoped library was touched (the untracked
docs/CLARIFY_BENCHMARK_SCOPE.md and outputs/ entries predate
this build and are unrelated).

Corpus totals after v22: **train 77,317 + 120 = 77,437**;
dev (incl. base) 3,211 + 19 = 3,230; holdouts 2,292 + 43
(v22) = 2,335.

Blockers carried (unchanged): B1 (BGP/RIP PM-only — scoped
library unmodified), VRF_DEF_MUST, NO_RENDERER for PV on the
new families. Remaining frontiers for later tranches:
IV/SR/TE/RS depth for the other families PM-covered in
v5–v21 (new yangson probes per family, plan-first — LISP,
policy, crypto, SNMP, AAA modules are in the scoped library),
RS profiles over IS-IS, the 20,220 interface facts at the
twenty-nine reserved lists (holdout-only; train reuse would
break holdout disjointness and needs Avinash's word), and the
2,300 non-interface facts in the v5/v6 reserved hash slices
(same caveat). Token counts not computed (tokenizer file
absent on this VM, same as v4–v21).
