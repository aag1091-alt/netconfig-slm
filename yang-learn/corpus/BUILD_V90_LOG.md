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

## Finalize (2026-12-05)

`gen_corpus_v90.py finalize` assembled the IV part (497) and the
SR/TE part (258) into `train_v90_additions.jsonl` (**703**) and
`dev_v90_additions.jsonl` (**52**) and wrote
`manifest_v90_addendum.json`. By family: train = IV 471 / SR 116 /
TE 116; dev = IV 26 / SR 13 / TE 13.

Strict coverage (v3_coverage.py accounting, file set = v89 set +
v90 train/dev additions): **75,111 raw / 39,775 normalized**
(of 154,052 / 68,248 eligible; 75,111 raw = 97.5% of the
77,026-path 50% goal) — **+7/+7 vs v89**: seven leaves first
evidenced by v90 IV/SR/TE records; the remaining v90 leaves were
already evidenced by PM breadth (v5/v6), the usual depth pattern.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v90 (gated in-generator; independently verified by
verify_v90_holdout.py / verify_v90_iv.py / verify_v90_srte.py,
all 0 errors; holdout re-verified after both train parts landed:
206 checked, 0 errors). Git freeze check: since the v89 coverage
commit 7c3c0261, only the v90 plan (+ its pre-generation
amendment), generator, verifiers and v90 files were created —
no v1–v89 corpus file, generator, or the scoped library was
touched (the untracked docs/CLARIFY_BENCHMARK_SCOPE.md, outputs/
and yang-learn/tinker-* entries predate or are unrelated to this
build).

Corpus totals after v90: **train 112,973 + 703 = 113,676**;
dev (incl. base) 5,417 + 52 = 5,469; holdouts 13,427 + 206
(v90) = 13,633.

Blockers carried (unchanged): B1 (BGP/RIP PM-only — scoped
library unmodified; the same absence documented in v61 for
EIGRP, NHRP, Cisco-IOS-XE-ip and Cisco-IOS-XE-umbrella, in the
v72 plan inventory for most other never-probed subtrees, in the
v76 plan §1 for Cisco-IOS-XE-mdns-gateway, in the v78 plan §1
for Cisco-IOS-XE-track, in the v80 plan §1 for the three direct
radius-server leaves, in the v84 plan §1 for the five snmp
pimstdmib period classes, in the v86 plan §1 for all 19
buffers candidates, in the v88 plan §1 for the four mac NO-GO
classes and the two system mmode NO-GO classes, and in the
v90 plan §1 for the 83 NO-GO classes across the remaining
smaller subtrees), VRF_DEF_MUST, NO_RENDERER for PV on the new
families. MILESTONE: with v90 the final smaller-subtree sweep
is complete — every smaller /native subtree with
yangson-arbitrable classes on the current probe map now has
IV/SR/TE depth (the 65 v90 classes: 38 with SR/TE, 27 IV-only).
Next frontier: RS profiles over the v90 range classes (v91);
after that the smaller-subtree arbitrable supply is exhausted
and what remains is cross-family compositions, the large
interface/ip/ipv6 trees, or a scoped-library extension (B1,
held). The 20,220 interface facts at the reserved lists stay
holdout-only by design, as do the 2,300 non-interface facts in
the v5/v6 reserved hash slices. Token counts not computed
(tokenizer file absent on this VM, same as v4–v89).
