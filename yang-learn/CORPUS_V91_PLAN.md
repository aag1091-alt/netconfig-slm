# Corpus v91 plan — DEPTH tranche 89 (RS, tail-tree profiles)

Status: written 2026-12-05 BEFORE any v91 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v90 supplied IV/SR/TE depth over
the 65 yangson-arbitrable classes of the 36 tail trees and explicitly
deferred RS to this tranche (the v88→v89 pattern). This tranche
supplies that RS: hand-authored deployment profiles embedded in the
prompt, each rule a simple declarative predicate over one (or two)
v90-ground range leaves, 15 questions per rule, verdicts computed by
the predicate in the generator and re-evaluated independently by
fresh checker code that parses the rule text and the tested value(s)
back out of the prompt. RS records carry `validation: {tool: none}` —
no yangson arbitration applies to profile rules (v23/v25/v27/v29/
v31/v33/v36/v38/v40/v42/v44/v46/v48/v50/v54/v56/v58/v60/v62/v64/
v66/v68/v70/v73/v75/v77/v79/v81/v83/v85/v87/v89 precedent); the base
schema facts (ranges) come from pyang only, via
`gen_corpus_v4.wide_facts`, and every rule's source path is a real
constrained fact in that supply (re-verified 2026-12-05, §1 — all
chosen paths present, ranges identical to the v90 §1 yangson-probed
values, every class must/when-free). Supply note: the v90 GO set
carries **40 range classes** (the other GO classes are enumerations,
which are NOT RS targets — numeric predicates only, the
v38/v40/v75/v81/v85/v87/v89 convention), so the standard 6-profile ×
4-rule train shape is filled with **24 leaf-disjoint train rules**
(25 distinct leaves, the one train pair rule counting two leaves in
their profile slots — see §1 accounting: 23 single-leaf rules + 1
pair rule = 24 rules over 25 leaf slots, no leaf reused anywhere in
train). Holdout profiles re-predicate train leaves with different
predicates, thresholds and question values (the v23 precedent), so
holdout prompts are disjoint from train prompts by construction as
well as by the zero-overlap gate. No Codex gate. Corpus v1–v90 files
are FROZEN. All v91 work lands as new files: `gen_corpus_v91.py`,
`corpus/parts_v91/`, `corpus/train_v91_additions.jsonl`,
`corpus/dev_v91_additions.jsonl`, `corpus/holdout_v91.jsonl`,
`corpus/BUILD_V91_LOG.md`, `corpus/manifest_v91_addendum.json`,
`verify_v91_rs.py`, `verify_v91_holdout.py`, `verify_v91_common.py`.

Baseline (verified 2026-12-05 by line count): corpus total
**113,676 train**, dev (incl. base) 5,469, holdouts total 13,633.
Coverage after v90 (strict, v3_coverage.py): **75,111 raw /
39,775 normalized** of 154,052 / 68,248 eligible (goal 77,026 raw
= 50%; 75,111 = 97.5% of the goal). This is a DEPTH tranche over
leaves already evidenced in v90, so coverage is expected to stay
flat — the gain is RS depth, reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-05)

All 25 train rule leaf slots (the P292/P294 pair rules' two leaves
each included) were re-checked in the wide pyang supply
(`gen_corpus_v4.wide_facts`, repo `.venv`, via the v90 generator's
`classes()` table, which derives exactly the v90 §1 GO set): every
path present (transparent form), type/range identical to the v90 §1
yangson-probed values, `must=[]` / `when=[]` on every leaf:

Alarm / boot / hardware (4 range classes used):

- `/native/alarm-contact/name` — uint8 1..4
- `/native/boot/manual/switch` — uint8 1..9
- `/native/boot/system/switch/switch-number/range` — uint8 1..16
- `/native/hw-switch/switch/switch-number/switch-number` — uint8 1..9

Sampler / stack (4 range classes used):

- `/native/sampler/mode/deterministic/out-of` — uint16 2..32768
- `/native/sampler/mode/hash/out-of` — uint16 1..65535
- `/native/stack-mac/persistent/timer` — uint8 0..60
- `/native/stack-power/switch/switch-id` — uint8 1..8

Network-policy (4 range classes used):

- `/native/network-policy-v2/profile-v2/profile-id` — uint32 1..4294967295
- `/native/network-policy-v2/profile-v2/voice/vlan/vlan-id-parameters/vlan-id` — uint16 1..4094
- `/native/network-policy-v2/profile-v2/voice/vlan/dot1p/cos` — uint8 0..7
- `/native/network-policy-v2/profile-v2/voice/vlan/dot1p/dscp` — uint8 0..63

L2 / service-group / rep (4 range classes used):

- `/native/l2/vfi/bridge-domain` — uint16 1..16384
- `/native/l2protocol-tunnel/global/drop-threshold` — uint16 100..20000
- `/native/service-group/group-id` — uint16 1..65532
- `/native/rep/admin/vlan/name` — uint16 2..4094

Clock / subscriber / time-range (4 range classes used):

- `/native/network-clock/input-source/interface/Loopback` — uint32 0..2147483647
- `/native/subscriber-config/policy/recording/rules-limit/rules/limit` — uint8 0..100
- `/native/subscriber-config/redundancy/bulk/limit/time` — uint32 1..3000
- `/native/time-range/absolute/start/year` — uint16 1993..2035

Mixed pair + tail singles (6 range classes used):

- `/native/l2protocol-tunnel/cos` — uint8 0..7 (pair, P292 rule 1)
- `/native/network-policy-v2/profile-v2/voice-signaling/vlan/dot1p/dscp` — uint8 0..63 (pair, P292 rule 1)
- `/native/authentication/critical/recovery/delay` — uint32 1..10000
- `/native/device-sensor/tlv/limit` — uint16 1..1024
- `/native/file/privilege` — uint8 1..15

Profiles: P287–P292 train (6 profiles × 4 rules × 15 questions =
360 records), P293/P294 holdout (2 profiles × 4 rules × 15 = 120
records). Every profile targets at least four DISTINCT leaves (the
v23 P32 collision lesson); no leaf is reused anywhere in train.
The remaining 14 v90 range classes and all enumeration classes keep
their v90 IV/SR/TE depth only.

## 2. Reservations (holdout first)

Holdout-v91 is generated BEFORE any train part, from profiles
P293/P294 only (plan §1); their profile ids never appear in
train/dev (asserted in-generator). Reserved holdout pools from
earlier tranches (the 20,220 reserved-list interface facts, the
2,300 reserved-hash non-interface facts) stay holdout-only and are
NOT used here — holdout-v91 reservations are the fresh P293/P294
profile material.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v91** — RS from P293/P294 only, split `held_out_v91`,
   zero prompt overlap against every v1–v90 file, gated
   in-generator.
2. **RS tail trees** — profiles P287–P292.
3. **Finalize** — additions assembly, manifest_v91_addendum with
   strict coverage before/after, BUILD_V91_LOG completion, git
   freeze check on v1–v90 files.

Split quota: RS tranches v23–v89 used quota 24 for the 360-record
RS part (realized train 335 / dev 25); carried unchanged.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V91_LOG.md entry → commit, direct
to main. No "Co-Authored-By: Muse" trailer. Publishing: push to
origin + coverage Pages refresh is authorized (Avinash, 2026-12-02);
the slm.aag1091.com public-log clone is NOT touched in this tranche.
Hugging Face publishing still waits.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson library
  → PM-only. The same absence holds for the modules/classes
  documented in v61/v65/v72/v76/v78/v80/v84/v86/v88 and the v90
  plan §1 (83 NO-GO classes across the remaining smaller subtrees).
  Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v91

With v91 the 36 tail trees have full IV/SR/TE/RS depth over the
v90 probe map (RS over 25 of the 40 range leaves; the remaining 15
range leaves and the enumeration classes keep IV/SR/TE depth only).
After v91 the smaller-subtree arbitrable supply is exhausted on the
current probe map: what remains is cross-family compositions, the
large interface/ip/ipv6 trees, or a scoped library extension (B1 —
re-validating all prior verdicts, held). Training stays held until
Avinash says run it; the future run's base model is NOT Qwen (US
model, "Thinking Systems Inkling 2 Mini", name as he stated it).
(The full-corpus Tinker run launched 2026-12-04 at Avinash's direct
word in chat is separate work, observed and left untouched by this
job; this tranche does no training, $0 spend.)
