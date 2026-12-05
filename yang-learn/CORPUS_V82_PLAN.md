# Corpus v82 plan — DEPTH tranche 80 (IV + SR/TE, clock tree)

Status: written 2026-12-05 BEFORE any v82 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v80/v81 closed the
radius-server / ldap / access-session trees (full IV/SR/TE/RS depth
over the v80 probe map) and named the next frontier as further new
arbitrable ground: the `/native/clock/` tree, probed in the v80
session (14 candidates, 14 GO) but NOT built there — the first
three v80 trees already yielded 33 GO classes, above the ~30-GO
threshold for adding clock, so clock was deferred whole (v80 plan
§1, disclosed). This tranche builds that deferred ground, with a
FRESH inventory + probe session (2026-12-05, this plan §1):
**14 candidates, 14 GO / 0 NO-GO** — the fresh probe agrees with
the v80 session exactly, no discrepancy. The clock tree has PM
breadth only (v5/v6) and never IV/SR/TE/RS depth. RS profiles over
this ground are deferred to v83 (the v80→v81 pattern). No Codex
gate. Corpus v1–v81 files are FROZEN. All v82 work lands as new
files: `gen_corpus_v82.py`, `corpus/parts_v82/`,
`corpus/instances_v82/`, `corpus/train_v82_additions.jsonl`,
`corpus/dev_v82_additions.jsonl`, `corpus/holdout_v82.jsonl`,
`corpus/BUILD_V82_LOG.md`, `corpus/manifest_v82_addendum.json`,
`verify_v82_holdout.py`, `verify_v82_iv.py`, `verify_v82_srte.py`
(+ `verify_v82_common.py`).

Method is v80's, unchanged: facts ONLY from pyang (wide load via
`gen_corpus_v4.wide_facts`); verdicts ONLY from yangson against the
scoped library (`scoped-library.json`, 64 modules, UNMODIFIED —
blocker B1 stands: BGP/RIP PM-only). States are built by a generic
chain-driven builder (the v49/v53/v57/v74/v76/v78/v80 pattern: each
class carries its pyang schema chain — containers/lists/keys,
choice and case nodes elided in instance JSON exactly as yangson
expects — and states are built by walking the chain, qualifying
each node's JSON key iff its defining module differs from its
parent's). Intended labels yangson disagrees with are DROPPED and
reported, never relabeled. Every batch is verified by fresh
independent checker code (`verify_v82_*.py`). PV is skipped
(NO_RENDERER).

Baseline (verified 2026-12-05 by line count): corpus total
**109,983 train**, dev (incl. base) 5,131, holdouts total 12,459.
Coverage after v81 (strict, v3_coverage.py): **75,096 raw /
39,760 normalized** of 154,052 / 68,248 eligible (goal 77,026 raw
= 50%; 75,096 = 97.5% of the goal). This is a DEPTH tranche over
leaves already PM-evidenced, so coverage is expected to stay
~flat — the gain is instance-family depth, reported as such.

## 1. Yangson arbitration probes (run pre-generation, 2026-12-05)

Inventory: candidates are the wide pyang facts (via
`gen_corpus_v4.wide_facts`) with a range or enumeration type, no
must/when, no union, under the prefix `/native/clock/` — 14
candidates (summer-time 12, timezone 2), matching the v80 §1
clock inventory exactly. Every candidate was probed FRESH in this
session with yangson against the scoped library (via
`validate_instances.py`; states built by the v80 chain-driven
builder with a probe context): per class one valid value (first
train valid) and one bad value (first train bad), 28 instances.
**All 14 classes arbitrated exactly as intended** (valid accepted;
bad rejected with an error citing the target leaf); **0 NO-GO** —
the NO_GO set in `gen_corpus_v82.py` is empty. No class was
relabelled and no state was enriched to rescue a class — the
v53/v55/v61/v76/v78/v80 discipline. No multi-part-range
pre-exclusions occurred (every candidate's value pool derives
cleanly with the established `_values_for`; the enumeration type
strings carry a " -> enumeration {...}" suffix in the wide facts
and the established regex takes the first enumeration group, as
in v80).

SR/TE eligibility (the v49 §3 filter): no GO class has a list-key
target, but **12 GO classes carry a choice/case node in their
chain** (all twelve summer-time classes — the date / recurring
choice branches) — those **12 classes are IV-only**, disclosed,
not padded. The remaining **2 plain classes** (timezone hours /
minutes, no key target, no choice/case in chain) are IV + SR/TE
eligible. All 14 GO classes are plain `leaf` kind — there is no
leaf-list class in this tranche, so the v78 group/vpn citation /
applier drop shape is not expected here (any drop that does occur
is reported per batch, never padded around). No GO class is a
single-member enumeration. No clock chain contains a list at all,
so every class is context-invariant (§2).

GO classes (type from pyang wide facts, leaf must/when-free in
every case; "plain" = IV + SR/TE eligible):

Clock summer-time (12 GO, all under `/native/clock/summer-time`,
all choice/case in chain — IV-only):

- `/native/clock/summer-time/date-end-day` — uint8 range 1..31 — choice/case (IV-only)
- `/native/clock/summer-time/date-end-month` — enumeration {Jan, Feb, Mar, Apr, May, Jun, Jul, Aug, Sep, Oct, Nov, Dec} — choice/case (IV-only)
- `/native/clock/summer-time/date-end-year` — uint32 range 1993..2035 — choice/case (IV-only)
- `/native/clock/summer-time/offset` — uint16 range 1..1440 — choice/case (IV-only)
- `/native/clock/summer-time/start-day` — uint8 range 1..31 — choice/case (IV-only)
- `/native/clock/summer-time/start-month` — enumeration {Jan, Feb, Mar, Apr, May, Jun, Jul, Aug, Sep, Oct, Nov, Dec} — choice/case (IV-only)
- `/native/clock/summer-time/start-year` — uint32 range 1993..2035 — choice/case (IV-only)
- `/native/clock/summer-time/recurring-end-day` — enumeration {Mon, Tue, Wed, Thu, Fri, Sat, Sun} — choice/case (IV-only)
- `/native/clock/summer-time/recurring-end-month` — enumeration {Jan, Feb, Mar, Apr, May, Jun, Jul, Aug, Sep, Oct, Nov, Dec} — choice/case (IV-only)
- `/native/clock/summer-time/recurring-offset` — uint16 range 1..1440 — choice/case (IV-only)
- `/native/clock/summer-time/recurring-start-day` — enumeration {Mon, Tue, Wed, Thu, Fri, Sat, Sun} — choice/case (IV-only)
- `/native/clock/summer-time/recurring-start-month` — enumeration {Jan, Feb, Mar, Apr, May, Jun, Jul, Aug, Sep, Oct, Nov, Dec} — choice/case (IV-only)

Clock timezone (2 GO, all under `/native/clock/timezone`):

- `/native/clock/timezone/hours` — int8 range -23..23 — plain (IV + SR/TE)
- `/native/clock/timezone/minutes` — int8 range 0..59 — plain (IV + SR/TE)

## 2. Reservations (holdout first)

Train key-dummy contexts: names EXP82A / EXP82B / EXP82C,
process-id dummy 1–3, ip 10.2.2.2 / 10.2.2.3 (the generic
`_dummy_for`/`_key_dummies` logic fills each list key from its
pyang type). Holdout-v82 is generated BEFORE any train part, from
NEW reservation material only: name HOLD82CK, pid 8000, ip
10.98.0.1, plus the disjoint holdout value pools of the
established `_values_for` pattern (range classes: bad a−2,
valids drawn from the reserved interior points; enumeration
classes: bad "not-a-real-value", first member as valid). No clock
chain contains a list ancestor, so the chain-built state of EVERY
GO class is identical under the train and holdout contexts:
all 14 classes are context-invariant, disjointness rests on the
disjoint value pools plus the zero-prompt-overlap gate (any
holdout prompt colliding with a prior file aborts the build;
independently verified), and all 14 are enumerated in
`verify_v82_holdout.py` as CTX_INVARIANT_PATHS (the v72/v78/v80
pattern). One disclosed consequence of the established pattern:
the enumeration holdout valid is the first member, whose train
IV case carries the identical prompt — that train record is
removed by the train-side dedupe gate and reported as a dedupe,
never padded (the v80 precedent). Reserved holdout pools from
earlier tranches (the 20,220 reserved-list interface facts, the
2,300 reserved-hash non-interface facts) stay holdout-only and
are NOT used here — holdout-v82 reservations are fresh v82
material.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v82** — IV + SR/TE from the §2 reservations only,
   split `held_out_v82`, zero prompt overlap against every
   v1–v81 file, gated in-generator.
2. **IV clock** — the §1 classes, each with matched train-context
   cases (range: both boundary bads + valids split across two
   contexts; enumeration: bad + all members).
3. **SR/TE clock** — paired state_reconstruction / typed_edit
   over the 2 eligible classes, op rotation set/add/unset by
   class index, 4 variants each.
4. **Finalize** — additions assembly, manifest_v82_addendum with
   strict coverage before/after, BUILD_V82_LOG completion, git
   freeze check on v1–v81 files.

Split quotas: v80 used quota 26 for ~483 records (dev ≈ 11% by
group granularity; its RS sibling v81 used 24 for 360). v82's
expected yield is much smaller (~140 train/dev records: IV ~124
after the context-invariant dedupes, SR/TE 16), so the quota is
scaled proportionally and applied per batch with the v4
group-ordered rule: **IV quota 8, SR/TE quota 2** (SR/TE groups
are 2-record SR+TE pairs, so quota 2 puts exactly one pair-group
to dev). Expected dev total ≈ 10 (≈7% of the tranche, the
smallest non-trivial dev the group granularity allows); the
choice and the realized splits are stated in BUILD_V82_LOG.md.

Every batch: generate → yangson arbitration (validate4, drops
reported never relabeled) → prompt dedupe → independent
verification (fresh checker per batch) → BUILD_V82_LOG.md entry →
commit, direct to main. No "Co-Authored-By: Muse" trailer.
Publishing: push to origin + coverage Pages refresh is authorized
(Avinash, 2026-12-02); the slm.aag1091.com public-log clone is NOT
touched in this tranche. Hugging Face publishing still waits.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson library
  → PM-only. The same absence holds for EIGRP, NHRP,
  Cisco-IOS-XE-ip and Cisco-IOS-XE-umbrella (v61 §1), for the
  defining modules of most other never-probed subtrees (template,
  voice, line, controller, alarm-profile, diagnostic,
  bridge-domain, ethernet CFM/OAM, logging, route-map — v72 §1),
  for Cisco-IOS-XE-mdns-gateway (v76 §1), for
  Cisco-IOS-XE-track (v78 §1), and for the three direct
  radius-server leaves (deadtime / retransmit / timeout — v80 §1
  member-level case). Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v82

With v82 the clock tree has IV/SR/TE depth over all 14
yangson-arbitrable classes probed in §1 (2 with SR/TE; the 12
choice/case summer-time classes keep IV only). Next: RS profiles
over the v82 range classes (v83, the v80→v81 pattern — 8 range
classes are RS targets; the 6 enumeration classes keep IV/SR/TE
depth only), cross-family compositions, or further new arbitrable
ground (the remaining v78 §1 inventory supply: snmp 17, login 13,
identity 12, user-name 10 and dozens of smaller subtrees, ~187
further GO classes). Training stays held until Avinash says run
it; the future run's base model is NOT Qwen (US model, "Thinking
Systems Inkling 2 Mini", name as he stated it). (The full-corpus
Tinker run launched 2026-12-04 at Avinash's direct word in chat is
separate work, observed running and left untouched by this job;
this tranche does no training, $0 spend.)
