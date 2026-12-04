# Corpus v52 plan — DEPTH tranche 50 (SR/TE, policy SR/TE headroom)

Status: written 2026-12-03 BEFORE any v52 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v49 gave IV depth to 97 policy
new-ground classes and SR/TE depth to 11 of them; v50 added RS over
the v49 range classes; v51 closed the 144 application headroom
classes with IV. This tranche takes the frontier the v49/v50/v51
logs all named next: SR/TE over the remaining eligible plain v49
classes. No Codex gate. Corpus v1–v51 files are FROZEN. All v52
work lands as new files: `gen_corpus_v52.py`,
`corpus/parts_v52/`, `corpus/instances_v52/`,
`corpus/train_v52_additions.jsonl`,
`corpus/dev_v52_additions.jsonl`, `corpus/holdout_v52.jsonl`,
`corpus/BUILD_V52_LOG.md`, `corpus/manifest_v52_addendum.json`,
`verify_v52_holdout.py`, `verify_v52_srte.py`
(+ `verify_v52_common.py`).

Method is v49's, unchanged: facts ONLY from pyang (wide load via
`gen_corpus_v4.wide_facts`); verdicts ONLY from yangson against
the scoped library (`scoped-library.json`, 64 modules, UNMODIFIED
— blocker B1 stands: BGP/RIP PM-only). SR/TE records are checked
by the transparent-path applier (`gen_corpus_v4.apply_edit`) at
generation and by a fresh independent applier at verification.
Intended labels yangson disagrees with are DROPPED and reported,
never relabeled. Every batch is verified by fresh independent
checker code (`verify_v52_*.py`). PV is skipped (NO_RENDERER for
policy); IV and RS are not owed over this ground (IV: every class
already has v49 IV depth; RS targets the v49 range classes and
was completed in v50 — these classes' RS coverage, where a class
is a range leaf, already exists via v50 profiles or stays as
disclosed headroom, not padded here).

Baseline (verified 2026-12-03 by line count): corpus total
**87,389 train**, dev (incl. base) 3,941, holdouts total 5,829.
Coverage after v51 (strict, v3_coverage.py): **75,013 raw /
39,677 normalized** of 154,052 / 68,248 eligible (goal 77,026 raw
= 50%; 75,013 = 97.4% of the goal). This is a DEPTH tranche over
leaves already IV-evidenced, so coverage is expected to stay
flat — the gain is SR/TE depth, reported as such.

## 1. Eligible classes (measured 2026-12-03, pre-generation)

The v49 §3 SR/TE eligibility filter — plain (non-key, non-choice)
classes among the 49 non-application generation classes in
`gen_corpus_v49.CLASSES`, excluding the event activate precedence
class (three keyed list levels) — yields **37 classes** measured
(the v49 plan's "38 eligible" was its own count; the filter as
implemented in the v49 class table gives 37 — the difference is
reported here, not padded). v49 SR/TE used 11 of them
(SET_RELS 6 + ADD_RELS 3 + UNSET_RELS 2). The remaining **26
classes** (the v49–v51 logs' shorthand "27" is this same set
under the 38 count) are this tranche's ground:

- class-map/match/not/access-group/index (leaf, union range)
- class-map/match/not/access-group/index_list (leaf-list, union)
- class-map/match/not/current-method-priority/equal (leaf-list)
- class-map/match/not/current-method-priority/greater-than
- class-map/match/not/current-method-priority/less-than
- class-map/match/not/destination-address/mac (leaf-list, mac)
- class-map/match/not/discard-class (leaf-list, range 0..7)
- class-map/match/not/dscp (leaf-list, union range/enum)
- class-map/match/not/fr-dlci (leaf-list, range 16..1007)
- class-map/match/not/identity/source/user-group (leaf-list, len)
- class-map/match/not/ip/precedence (leaf-list, union)
- class-map/match/not/packet/length/max (leaf, range 1..2000)
- class-map/match/not/packet/length/min (leaf, range 1..2000)
- class-map/match/not/precedence (leaf-list, union)
- class-map/match/not/qos-group (leaf-list, range 0..99)
- class-map/match/not/source-address/mac (leaf-list, mac)
- class-map/match/not/vlan/inner (leaf-list, union)
- class-map/match/not/vlan/value (leaf-list, union)
- class-map/no-match/authorizing-method-priority/equal
- class-map/no-match/authorizing-method-priority/less-than
- class-map/no-match/client-type-list (leaf-list, enumeration)
- class-map/no-match/current-method-priority/gt
- class-map/no-match/current-method-priority/lt
- class-map/no-match/ip-address-list (leaf-list, ipv4 pattern)
- class-map/no-match/oui-list (leaf-list, cisco-mac pattern)
- class-map/no-match/port-type-list (leaf-list, enumeration)

Pre-generation probe (2026-12-03, fresh code, NOT generation):
for every one of the 26 classes, a set scenario, an add scenario
and an unset scenario were constructed with the v49 chain-driven
builder (`gen_corpus_v49.build_state`) and checked with
`gen_corpus_v4.apply_edit` — **26/26 classes apply-match on all
three ops, 0 failures**. Every class also already arbitrated GO
as an IV class in v49 §1 (yangson, scoped library, unmodified).

Op assignment (fixed here, before generation): classes rotate
set / add / unset in the order listed above (index mod 3:
0 = set, 1 = add, 2 = unset) — 9 set, 9 add, 8 unset classes.
Each class gets 4 variants (the v49 variant contexts: CM-CORE,
CM-EDGE, CM-CORE + description companion on set scenarios,
CM-EDGE + companion) with values from the v49 SR/TE pools
(`gen_corpus_v49._srte_pool`): 26 classes × 4 variants = 104
scenarios = **208 records expected** (SR 104 / TE 104).

## 2. Reservations (fixed BEFORE any train generation)

Holdout-v52 is generated FIRST (batch 1), from reserved material
only; train generation mechanically excludes it:

- **Names**: train class-maps CM-CORE / CM-EDGE, policy-maps
  PM-CORE / PM-EDGE (the v26/v47/v49 TRAIN names — train
  material, reused as state companions only). Holdout names are
  NEW, disjoint from all prior reservations AND from train:
  CM-HOLDOUT52 / PM-HOLDOUT52 — the string "HOLDOUT52" never
  appears in any train/dev record (the generator asserts this
  on the train batch).
- **Scenarios**: holdout-v52 = SR/TE on the reserved names only,
  one scenario per class (26 scenarios = 52 records), each
  class keeping its §1 op, with reserved value picks disjoint
  from the train variant picks (set: pool[3] → pool[0]; add:
  pool[4]; unset: pool[4] — the train variants use pool[0..3]
  as old/first values; the HOLDOUT52 name additionally makes
  every holdout prompt distinct by construction). Split field
  `held_out_v52`, verified zero prompt overlap against every
  v1–v51 train/dev file, holdout-v3–v51, bench v1 and test, in
  the generator AND by independent checker code, before it is
  committed.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v52** — SR/TE from reserved material (§2), 52
   records expected.
2. **SR/TE policy headroom** — the 26 §1 classes, op rotation
   per §1, 4 variants each, 208 records expected; splits by
   the v4 group-ordered quota (quota 26: 208 records → train
   182 / dev 26 expected).
3. **Finalize** — additions assembly, manifest_v52_addendum
   with strict coverage before/after, BUILD_V52_LOG completion,
   git freeze check on v1–v51 files.

Every batch: generate → yangson validate + apply-check (drops
reported, never relabeled) → prompt dedupe against ALL prior
splits/parts/holdouts → independent verification (fresh checker
per batch) → BUILD_V52_LOG.md entry → commit, direct to main. No
"Co-Authored-By: Muse" trailer on any commit. Publishing: push
to origin + coverage Pages refresh is authorized (Avinash,
2026-12-02); the slm.aag1091.com public-log clone is NOT touched
in this tranche. Hugging Face publishing still waits for
milestones.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: Cisco-IOS-XE-bgp / Cisco-IOS-XE-rip absent
  from the scoped yangson library → no BGP/RIP instance
  arbitration; BGP/RIP remain PM-only. Library unmodified. The
  v49 isg-class NO-GO is the same class of blocker
  (Cisco-IOS-XE-isg absent).
- **VRF_DEF_MUST**: VRF static routes need a full /native/vrf
  definition subtree in-state; out of scope, unchanged.
- **NO_RENDERER**: no deterministic CLI renderer for the new
  families → PV skipped for them, unchanged.
- Reserved holdout pools (reserved-list interface facts,
  reserved-hash facts) stay holdout-only — never reused for
  train (hard rule).

## 5. After v52

With v52 every plain v49 class has SR/TE depth and the policy
tree's probed arbitrable ground is fully covered on every
family (IV v49/v51, SR/TE v49/v52, RS v50). Remaining frontiers:
cross-family compositions, or new arbitrable ground (new probes
into unprobed subtrees). Training stays held until Avinash says
run it; the future run's base model is NOT Qwen (US model,
"Thinking Systems Inkling 2 Mini", name as he stated it).
