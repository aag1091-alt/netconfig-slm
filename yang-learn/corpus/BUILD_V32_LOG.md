# Corpus v32 build log — DEPTH tranche 30 (IV + SR/TE, AAA)

Plan: `yang-learn/CORPUS_V32_PLAN.md` (commit 57444a0, before any
v32 generation). Direction: Avinash's standing dataset-only
direction (2026-11-30), clarified 2026-12-02 — generation runs
freely; AAA is the next depth frontier after IS-IS (v22
IV/SR/TE, v23 RS), LISP (v24 IV/SR/TE, v25 RS), policy (v26
IV/SR/TE, v27 RS), crypto (v28 IV/SR/TE, v29 RS) and SNMP (v30
IV/SR/TE, v31 RS). Method: pyang facts only; yangson verdicts
only, scoped library unmodified (B1 stands, BGP/RIP PM-only);
this tranche is IV + SR/TE only for `/native/aaa` (PV
NO_RENDERER, RS deferred per plan §3). $0 spend, no training.
Publishing: push + coverage Pages refresh authorized
(2026-12-02); the slm.aag1091.com public-log clone is not
touched.

Baseline (line-counted 2026-12-03): train 80,336 (v1 1,047 + v2
371 + v3 2,782 + v4 5,213 + v5 22,419 + v6 19,732 + v7 3,562 +
v8 3,508 + v9 3,283 + v10 2,833 + v11 2,317 + v12 1,626 + v13
1,280 + v14 1,244 + v15 1,244 + v16 1,231 + v17 1,217 + v18
1,203 + v19 968 + v20 217 + v21 20 + v22 120 + v23 334 + v24
192 + v25 335 + v26 297 + v27 335 + v28 426 + v29 335 + v30
310 + v31 335); dev (incl. base) 3,451; holdouts 250 (v3) +
223 (v4) + 307 (v5) + 162 (v6) + 90 (v7) + 90 (v8) + 90 (v9) +
90 (v10) + 90 (v11) + 90 (v12) + 90 (v13) + 90 (v14) + 90 (v15)
+ 90 (v16) + 90 (v17) + 90 (v18) + 90 (v19) + 90 (v20) + 90
(v21) + 43 (v22) + 120 (v23) + 69 (v24) + 120 (v25) + 104 (v26)
+ 120 (v27) + 126 (v28) + 120 (v29) + 96 (v30) + 120 (v31)
= 3,330.
Coverage after v31: 74,950 raw / 39,614 normalized of 154,052 /
68,248 eligible (97.3% of the 77,026-path 50% goal). This is a
depth tranche over leaves already PM-evidenced in v5/v6, so
coverage is expected to stay ~flat; the gain is IV/SR/TE depth
on a previously PM-only family.

Probes (plan §1, run pre-generation 2026-12-03, 107 instances in
three rounds, yangson via validate_instances.py): round 1
established the encoding — the `aaa` container key is
unqualified, every DIRECT child of `aaa` is a qualified
`Cisco-IOS-XE-aaa:` member, descendants below that level are
unqualified (unqualified children and the qualified-container
form both fail with RawMemberError). Rounds 2–3 arbitrated 36
GO classes: 29 range classes (max-sessions; accounting jitter
maximum / update periodic / delay-start extended-delay;
authentication attempts login; login success-track-conf-time;
route download update-period; dynamic-author port; local
max-fail; memory threshold accounting disable / authentication
reject; eight common-criteria leaves incl. lifetime day/hours;
radius deadtime / dscp acct; tacacsplus timeout; accounting
and authorization commands level), 4 enumerations (session-id,
login display, tacacsplus pick-method, radius mac-delimiter)
and 3 duplicate-key rejections (common-criteria, radius group,
tacacsplus group). The IV rotation uses 24 of the range
classes; five probed-GO common-criteria classes (special-case,
lifetime minutes/month/seconds/year) are disclosed headroom,
not generated. NO-GO: unqualified members, union-typed
group/cache leaves (no clean invalid form), all must/when
facts — excluded at plan time, never relabeled.

Reservations (plan §2, fixed before generation): holdout names
POL-HOLDOUT / POL-HOLDOUT-KEEP, GRP-HOLDOUT / GRP-HOLDOUT-KEEP,
CMD-HOLDOUT and per-class holdout value pools are disjoint from
the train pools (train names POL-CORE / POL-EDGE, GRP-CORE /
GRP-EDGE, CMD-CORE / CMD-EDGE). The generator asserts no
holdout marker ("HOLDOUT") appears in any train/dev record.
Where a range is too narrow for disjoint valid values
(extended-delay, character-repetition), holdout states carry
the holdout-only companion leaf max-sessions 4242 (plan §2).
Holdout-v32 is generated FIRST.


## Batch 1 — Holdout-v32 (2026-12-03)

Generator: `gen_corpus_v32.py holdout`. IV + SR/TE from reserved
material only (plan §2): holdout names/values.

- total **96**: instance_validity 62, state_reconstruction 17,
  typed_edit 17 (17 AAA scenarios × SR/TE pair)
- yangson drops: 0 (IV 0, SR/TE 0 — every intended label
  confirmed, every SR/TE pair apply-checked in-generator)
- zero-overlap gate inside the generator (against all v1–v31
  train/dev files, parts_v3–parts_v31, holdout-v3–v31, bench
  v1) passed before writing: 0 dropped
- independent verification: `verify_v32_holdout.py` (fresh code:
  split field, train-name exclusion, zero overlap vs all prior
  files, yangson re-validation of every on-disk
  instance/before/after file, independent apply-check with a
  keys-based list-selecting applier): **96 checked, 0 errors**
  (first run clean)

Note: `gen_corpus_v32.py`, `verify_v32_holdout.py`,
`verify_v32_iv.py`, `verify_v32_srte.py` and
`verify_v32_common.py` were written after the plan commit
57444a0 and are committed with this batch (same as v20–v31); no
v32 generation preceded the plan commit. One generator fix
during this batch, before the first successful run (no record
label changed): the duplicate-key IV records first pointed
their provenance path at the LIST path
(`/native/aaa/common-criteria`), which has no entry in the
pyang module map; they now use the key-leaf paths
(`.../common-criteria/policy`, `.../radius/name`,
`.../tacacsplus/name`), the v30 precedent (its dup records used
the key leaf, e.g. community-config/name).


## Batch 2 — IV AAA (2026-12-03)

Generator: `gen_corpus_v32.py iv_aaa`. The 24 probed range
classes plus 7 special classes (plan §1), each with matched
valid controls, two rounds over the train name/value domains
(round B bads and valids carry a companion leaf so prompts stay
distinct — the companion also covers the one narrow range whose
valid values repeat across rounds, delay-start 1..2).

- generated **220** records: invalid 110 / valid 110
- by class: twenty-four range classes (max-sessions,
  accounting jitter maximum, accounting update periodic,
  accounting delay-start extended-delay, authentication
  attempts login, login success-track-conf-time, route download
  update-period, dynamic-author port, local max-fail, memory
  accounting disable, memory authentication reject,
  common-criteria min-length / char-changes /
  character-repetition / lower-case / upper-case /
  numeric-count / lifetime day / lifetime hours, radius
  deadtime, radius dscp acct, tacacsplus timeout, accounting
  commands level, authorization commands level) = 192; seven
  special classes (session-id, login display, tacacsplus
  pick-method and radius mac-delimiter enumerations, and the
  common-criteria / radius / tacacsplus duplicate-key classes)
  4 each = 28
- yangson drops: **0** — every intended verdict confirmed,
  every invalid rejected at the expected node
- prompt dedupe vs all prior files + holdout-v32: 0 dropped
- splits: train 204 / dev 16 (group-ordered quota 12 — whole
  groups to dev until the quota is met; two 8-record range
  groups landed in dev)
- independent verification `verify_v32_iv.py` (fresh code:
  zero overlap vs prior files and holdout-v32, holdout-marker
  exclusion, yangson re-validation of every on-disk instance
  file): **220 checked, 0 errors**


## Batch 3 — SR/TE AAA (2026-12-03)

Generator: `gen_corpus_v32.py srte_aaa`. Seventeen scenario
templates (set max-sessions, set session-id, set accounting
jitter maximum, set accounting update periodic, set
authentication attempts login, set login display, set login
success-track-conf-time, set common-criteria min-length, set
radius deadtime, set radius mac-delimiter, set tacacsplus
timeout, set tacacsplus pick-method, set route update-period,
add common-criteria entry, remove common-criteria entry, add
radius group entry, remove radius group entry) × 4 variants,
each as a state_reconstruction + typed_edit pair, apply-checked
in-generator with the v32 transparent-path applier (`_apply32`,
plan/batch-1 note pattern from v30: the qualified direct-child
leaf is resolved before assignment). The set-session-id
scenarios carry a per-variant max-sessions companion value in
both states (preserved by the edit): only two enum directions
exist, so the companion keeps the four variants' prompts
distinct by construction.

- generated **136** records; yangson drops: **0** (every
  before/after state valid, every pair apply-checked)
- prompt dedupe: **0 dropped** after one generator fix — the
  first run deduped 2 records: the train v2 set-login-display
  scenario (number-failures → last-failure, single-leaf state)
  produced prompts identical to the HOLDOUT variant's display
  scenario, which shares that ordered pair. The holdout
  variant's display pair is now (last-success → last-failure),
  an ordered pair no train variant uses; holdout-v32 was
  regenerated (96 records, 0 drops, 0 overlap) and re-verified
  before this batch was regenerated — no record label changed
  (the holdout's IV records are untouched by the fix; only its
  two display-scenario SR/TE records changed)
- final **136**: state_reconstruction 68 / typed_edit 68;
  splits train 126 / dev 10 (group-ordered quota 10)
- independent verification `verify_v32_srte.py` (fresh code:
  zero overlap vs prior files, holdout-v32 and the IV part,
  holdout-marker exclusion, yangson re-validation of every
  on-disk before/after file, independent apply-check):
  **136 checked, 0 errors**; holdout-v32 re-verified in the
  same session after its regeneration: **96 checked, 0 errors**


## Drops summary (whole build)

- yangson drops: 0 in the final parts (holdout 0, IV 0, SR/TE
  0 — every intended label confirmed by yangson; intended
  labels are dropped, never relabeled, when yangson disagrees
  — none did)
- prompt-collision dedupes: 0 in the final parts (the SR/TE
  first run's 2 in-batch collisions against the holdout's
  display scenario were fixed generator-side — the holdout
  variant's display pair changed and both files regenerated,
  see Batch 3; holdout generated first, every train prompt
  distinct by construction — companion leaves and per-variant
  values)
- ambiguous-schema exclusions: none new; the probe NO-GO
  classes (unqualified members, union-typed group/cache
  leaves, all must/when facts) were excluded at plan time,
  never generated. Five probed-GO common-criteria classes
  (special-case, lifetime minutes/month/seconds/year) were
  left as disclosed headroom to keep the tranche at v30 scale.
- relabels: 0; padding: none
- PM / PV / RS: not generated in this tranche — depth-only
  scope per plan (PV NO_RENDERER; RS deferred to v33, needs
  new declarative predicate design over AAA instances)

## Finalize (2026-12-03)

`gen_corpus_v32.py finalize` assembled the IV part (220) and
the SR/TE part (136) into `train_v32_additions.jsonl` (**330**)
and `dev_v32_additions.jsonl` (**26**) and wrote
`manifest_v32_addendum.json`. By family: train = IV 204, SR 63,
TE 63; dev = IV 16, SR 5, TE 5.

Strict coverage (v3_coverage.py accounting, file set = v31
set + v32 train/dev additions): **74,950 → 74,955 raw** and
**39,614 → 39,619 normalized** (of 154,052 / 68,248 eligible;
74,955 raw = 97.3% of the 77,026-path 50% goal). The plan
expected coverage to stay ~flat (the AAA leaves were already
PM-evidenced); strict accounting in fact credits +5 raw / +5
normalized — leaves whose first direct evidence is an
IV/SR/TE record rather than a PM record (the v24/v28/v30
pattern). The tranche's gain is depth, not breadth, either way.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v32 (gated in-generator; independently verified by
verify_v32_iv.py / verify_v32_srte.py / verify_v32_holdout.py).
Git freeze check: since the v31 coverage commit 64a992e, only
v32 files were created — no v1–v31 corpus file, generator, or
the scoped library was touched (the untracked
docs/CLARIFY_BENCHMARK_SCOPE.md and outputs/ entries predate
this build and are unrelated).

Corpus totals after v32: **train 80,336 + 330 = 80,666**;
dev (incl. base) 3,451 + 26 = 3,477; holdouts 3,330 + 96
(v32) = 3,426.

Blockers carried (unchanged): B1 (BGP/RIP PM-only — scoped
library unmodified), VRF_DEF_MUST, NO_RENDERER for PV on the
new families. Remaining frontiers for later tranches: RS
profiles over AAA (deferred from this tranche), the five
probed-GO AAA headroom classes (plan §1), the 20,220 interface
facts at the reserved lists (holdout-only by design), and the
2,300 non-interface facts in the v5/v6 reserved hash slices
(same caveat). Token counts not computed (tokenizer file
absent on this VM, same as v4–v31).
