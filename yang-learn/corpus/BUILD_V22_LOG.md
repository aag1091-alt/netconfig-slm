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
