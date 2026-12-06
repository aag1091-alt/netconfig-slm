# Corpus v93 build log — DEPTH tranche 91 (IV + SR/TE, /native/interface/GigabitEthernet, interface-native subtrees)

Plan: `yang-learn/CORPUS_V93_PLAN.md` (c0c27afb; amendment 2deff713 —
SR/TE-eligible corrected 79 → 77 by the v90 IV-only single-member-enum
rule). Built 2026-12-05 by the hourly self-check
(netconfig-dataset-hourly-progress) under Avinash's standing direction
as clarified 2026-12-02: dataset generation runs freely; the ONLY
thing held is model TRAINING ($0 spend, no paid jobs, no Hugging Face
publishing). Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. RS deferred to v94.

Generator: `gen_corpus_v93.py` (adapted from gen_corpus_v90.py;
disclosed adaptations: Gi subtree filter + deferred protocol
subtrees, 64-class NO_GO set from the fresh probe, the unqualified
`interface` member encoding of plan §1, interface-name reservations,
class-slug width 60 → 100 after a collision check).

## Probe (pre-generation, plan §1)

- Inventory: 368 GigabitEthernet candidates (of 8,410 transp classes
  in the full interface tree), 1 PRE_EXCLUDED (evpn ethernet-segment
  identifier-type, multi-range).
- First probe (v90 chain builder unchanged): 0 GO / 368 NO-GO.
- Control check (v92 discipline; 5 diverse classes, both encodings):
  the qualified `Cisco-IOS-XE-interfaces:interface` member fails every
  class; the UNQUALIFIED `interface` member — the encoding of every
  known-valid Gi instance (v3 corpus, Phase 2 access-port probe) —
  arbitrated carrier-delay/msec and access-session/limit/max-limit
  correctly; duplex failed under both encodings.
- Re-probe (736 instances): **304 GO / 64 NO-GO**. Scope of this
  tranche: the **113 interface-native GO classes** (86 range / 27
  enumeration; 77 SR/TE-eligible). Deferred, not NO-GO: 191
  protocol-subtree GO classes (ospfv3 103, isis 42, ip 35, ipv6 11).

## Batch 1 — holdout-v93 (generated FIRST)

Generator: `gen_corpus_v93.py holdout`. Reservations: interface name
1/0/24 only (plus disjoint holdout value pools).

- IV 226 + SR 77 + TE 77 = **380** records, split held_out_v93
- yangson drops **0** (IV and SR/TE), prompt-overlap drops **0**
- independent verification `verify_v93_holdout.py` (fresh code: split
  field, reservation tokens, no train-context name, zero overlap vs
  prior files, yangson re-validation, SR/TE apply-check): **380
  checked, 0 errors** (first run clean); re-checked after the train
  parts landed by direct prompt-set intersection: holdout ∩ IV = 0,
  holdout ∩ SR/TE = 0

## Batch 2 — IV (`iv_gi`)

Generator: `gen_corpus_v93.py iv_gi`. All 113 classes.

- generated **907**; yangson drops **0**; prompt dedupes **0**
- final **907**: valid 509 / invalid 398; splits train 881 / dev 26
- independent verification `verify_v93_iv.py`: **907 checked,
  0 errors** (first run clean)

## Batch 3 — SR/TE (`srte_gi`)

Generator: `gen_corpus_v93.py srte_gi`. 77 eligible classes, op
rotation set/add/unset, 4 variants per class.

- generated **616**; yangson drops **0**; prompt dedupes **10**
  (dropped, not relabeled — the in-generator dedupe gate against
  prior files, holdout-v93 and the IV part)
- final **606**: state_reconstruction 303 / typed_edit 303;
  splits train 580 / dev 26
- independent verification `verify_v93_srte.py` (incl. independent
  apply-check): **606 checked, 0 errors** (first run clean)

## Drops summary (whole build)

- yangson drops: 0 across all batches
- prompt-collision dedupes: holdout 0, IV 0, SR/TE 10
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred to v94;
  PM breadth exhausted at v21; PV NO_RENDERER

## Finalize (2026-12-05)

`gen_corpus_v93.py finalize` assembled the parts (IV 907 + SR/TE 606)
into `train_v93_additions.jsonl` (**1,461**) and
`dev_v93_additions.jsonl` (**52**) and wrote
`manifest_v93_addendum.json`. By family: train = IV 881, SR 290,
TE 290; dev = IV 26, SR 13, TE 13.

Strict coverage (v3_coverage.py accounting, file set = v91 set + v93
train/dev additions; v92 added no files): **75,111 raw / 39,775
normalized** (of 154,052 / 68,248 eligible; 75,111 raw = 97.5% of the
77,026-path 50% goal) — **flat vs v91**, the usual depth pattern:
every Gi leaf in scope was already direct-evidenced by the v5–v21
interface PM breadth, so this tranche adds IV/SR/TE depth, not new
paths.

Final cross-checks: additions contain 0 internal duplicate prompts
and 0 prompts shared with any earlier file or with holdout-v93
(gated in-generator; independently verified by verify_v93_holdout.py
/ verify_v93_iv.py / verify_v93_srte.py, all 0 errors). Git freeze
check: since the v92 plan commit a8f0bd72, only the v93 plan,
generator, verifiers and v93 corpus files were created — no v1–v92
corpus file, generator, or the scoped library was touched (the
untracked docs/CLARIFY_BENCHMARK_SCOPE.md, outputs/ and
yang-learn/tinker-* entries predate or are unrelated to this build).

Corpus totals after v93: **train 114,011 + 1,461 = 115,472**;
dev (incl. base) 5,494 + 52 = 5,546; holdouts 13,753 + 380
(v93) = 14,133.

Blockers carried (unchanged): B1 (BGP/RIP PM-only — scoped library
unmodified; the same absence documented for ip/ipv6 top-level trees
in v92, and now for the 64 NO-GO GigabitEthernet classes of plan §1),
VRF_DEF_MUST, NO_RENDERER for PV on the new families. Next frontiers:
RS profiles over the v93 range classes (v94), the deferred
protocol-under-Gi subtrees (ospfv3 first), the other interface list
types, cross-family compositions, or the held B1 library extension.
The 20,220 interface facts at the reserved lists stay holdout-only
by design, as do the 2,300 non-interface facts in the v5/v6 reserved
hash slices. Token counts not computed (tokenizer file absent on
this VM, same as v4–v92).
