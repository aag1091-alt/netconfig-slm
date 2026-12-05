# Corpus v90 build log — DEPTH tranche 88 (IV + SR/TE, final smaller-subtree sweep: 36 tail trees)

Plan: `yang-learn/CORPUS_V90_PLAN.md` (commit d83095b7, committed
BEFORE any v90 generation; pre-generation amendment 5e23cca9 —
the generator's `classes()` applies the plan §1 scoped-module
filter exactly as probed). IV + SR/TE only over the 65
yangson-arbitrable classes of the 36 tail trees (alarm-contact,
arp, authentication, boot, device-sensor, eap, enable, energywise,
fabric, facility-alarm, fhrp, file, hw-switch, iox, key, l2,
l2protocol-tunnel, l2tp-class, l2vpn-config, mab, macro,
network-clock, network-policy-v2, port-channel, rep, sampler,
service-group, stack-mac, stack-power, standby, subscriber-config,
switch, switch-global-config, tacacs-server, time-range,
transport-map): hand-built instances per class, verdicts ONLY from
yangson against the scoped library, SR/TE pairs additionally
apply-checked. Method: pyang facts only, fresh reserved holdout
first with zero overlap, independent verification per batch,
direct-to-main commits, no Co-Authored-By trailer, $0 spend, no
training. Supply disclosure (plan §1): the fresh probe inventoried
148 candidates across all remaining smaller subtrees — 65 GO /
83 NO-GO + 2 PRE_EXCLUDED; the chosen trees carry 85 candidates
(65 GO / 18 NO-GO + 2 PRE_EXCLUDED). 38 of the 65 GO classes are
SR/TE-eligible; 27 are IV-only (9 key-target, 15 choice/case in
chain, 3 single-member enumerations).

Baseline: train 112,973 / dev 5,417 / holdouts 13,427; coverage
75,104 raw / 39,768 normalized (97.5% of the 77,026 goal).

## Batch 1 — Holdout-v90 (2026-12-05)

Generator: `gen_corpus_v90.py holdout`. Reservations only
(plan §2: HOLD90TAIL name, pid 9000, ip 10.90.0.1 + disjoint
holdout value pools), generated BEFORE any train part.

- generated **206**: IV 130 / SR 38 / TE 38
- yangson drops **0** (IV 0, SR/TE 0)
- prompt-overlap dedupes **0** — zero-overlap gate inside the
  generator (against all v1–v89 train/dev files, parts, holdouts,
  bench v1) passed before writing
- final **206**: instance_validity 130, state_reconstruction 38,
  typed_edit 38
- independent verification: `verify_v90_holdout.py` (fresh code:
  split field, reservation tokens waived only for the 48 computed
  CTX_INVARIANT_PATHS, zero overlap vs all other files, yangson
  re-validation of every instance file, independent apply-check):
  **206 checked, 0 errors** (first run clean)

Note: `gen_corpus_v90.py`, `verify_v90_holdout.py`,
`verify_v90_iv.py`, `verify_v90_srte.py` and
`verify_v90_common.py` were written after the plan commit
d83095b7 and are committed with this batch (same as v20–v89
practice); no v90 generation preceded the plan commit. One
generator bring-up fix, disclosed in the plan amendment
5e23cca9: the first `classes()` draft omitted the plan §1
scoped-module filter (100 classes by prefix alone); the filter
was applied exactly as probed and the class table verifies at
65 classes / 38 SR/TE-eligible with PRE_EXCLUDED exactly the two
planned classes, all before any record was generated.

## Batch 2 — IV tail trees (2026-12-05)

Generator: `gen_corpus_v90.py iv_tail`. The §1 classes, each with
matched train-context cases (range: both boundary bads + valids
split across two contexts; enumeration: bad + all members).

- generated **595** records
- yangson drops **0**
- prompt dedupes **98** — the disclosed context-invariance
  pattern: 48 of the 65 classes are context-invariant (computed
  at bring-up, listed in `verify_v90_holdout.py`), so their bad
  cases recur identically under both train contexts, and the
  enumeration first-member valids collide with holdout-v90;
  duplicates are removed by the dedupe gate, never padded
  (plan §2)
- final **497**: instance_validity 497; verdicts invalid 129 /
  valid 368; splits train 471 / dev 26 (quota 26)
- independent verification `verify_v90_iv.py` (fresh code: zero
  overlap vs prior files and holdout-v90, no holdout marker,
  yangson re-validation of every instance file): **497 checked,
  0 errors** (first run clean)

## Batch 3 — SR/TE tail trees (2026-12-05)

Generator: `gen_corpus_v90.py srte_tail`. Paired
state_reconstruction / typed_edit over the 38 eligible classes
(plan §1), op rotation set/add/unset by class index, 4 variants
each.

- generated **304** records (38 classes × 4 variants × 2)
- yangson drops **0** (validate4 with the v4 transparent-path
  applier)
- prompt dedupes **46** — the disclosed pattern: variants v0/v2
  share train context A, so for context-invariant classes with
  small value pools the repeated scenarios are identical and are
  removed by the dedupe gate, never padded
- final **258**: state_reconstruction 129 / typed_edit 129;
  splits train 232 / dev 26 (quota 26)
- independent verification `verify_v90_srte.py` (fresh code:
  zero overlap vs prior files, holdout-v90 and the IV part, no
  holdout marker, yangson validity of every before/after file,
  independent apply-check): **258 checked, 0 errors** (first run
  clean)

## Drops summary (whole build)

- yangson drops: IV 0, SR/TE 0, holdout 0
- prompt-collision dedupes: holdout 0, IV 98, SR/TE 46 (all the
  disclosed context-invariance / shared-context patterns above,
  reported not padded)
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS tail-tree
  profiles are deferred to v91; PM breadth exhausted at v21,
  PV NO_RENDERER
