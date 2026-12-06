# Corpus v92 plan — DEPTH tranche 90 (IV + SR/TE, /native/ip + /native/ipv6 trees) — STOPPED AT PROBE: 0 GO classes

Status: written 2026-12-05 BEFORE any v92 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v90/v91 closed the final
smaller-subtree sweep and named the next frontier as the large
interface / ip / ipv6 trees. This tranche was scoped to
`/native/ip` and `/native/ipv6` (IV + SR/TE only; RS deferred to
v93 per the v90→v91 pattern).

**Outcome: the fresh probe (§1) arbitrated ZERO GO classes.** The
standing stop rule for this tranche — if ip/ipv6 arbitration yields
fewer than 15 GO classes, stop after the plan+probe and report
instead of padding — is therefore invoked. **No v92 records were
generated.** No `gen_corpus_v92.py`, no parts/instances/additions
files, no manifest addendum, no coverage change. The corpus stays
exactly at the v91 totals: **train 114,011 / dev 5,494 / holdouts
13,753; coverage 75,111 raw / 39,775 normalized (97.5% of the
77,026 goal)**. Corpus v1–v91 files and the scoped library are
untouched.

## 1. Yangson arbitration probes (run pre-generation, 2026-12-05)

Inventory: candidates are the wide pyang facts (via
`gen_corpus_v4.wide_facts`) under `/native/ip/` or `/native/ipv6/`
with a range or enumeration type, no must/when, no union, whose
leaf's defining module is present in the scoped library
(`scoped-library.json`, 64 modules, UNMODIFIED — blocker B1
stands). Measured inventory:

- **197 candidates** reached the probe: ip 152, ipv6 45
  transp-distinct classes (177 range / 20 enumeration).
- **1,624 further transp paths** under ip/ipv6 were excluded by
  the scoped-module filter (their leaf's defining module is absent
  from the scoped library — ip 1,253, ipv6 371).
- **2 PRE_EXCLUDED**: `/native/ipv6/nd/dad/time` and
  `/native/ipv6/nd/ns-interval` — their pyang types carry range
  forms whose value pools the established `_values_for` derivation
  cannot build (the v84/v86/v88/v90 precedent).
- No `/native/ip/route/vrf` static-route class reached the
  candidate set at all: those leaves carry must constraints and
  are removed by the no-must/when inventory filter, consistent
  with the standing VRF_DEF_MUST exclusion — the must question
  never arises because arbitration fails earlier (below).

Probe method (the v90 pattern, unchanged): every buildable
candidate was probed FRESH in this session with yangson against
the scoped library (via `validate_instances.py`; states built by
the v90 chain-driven builder with a probe context): per class one
valid value (first train valid) and one bad value (first train
bad), 390 instances in total.

**Result: 0 GO / 195 NO-GO.** Every one of the 195 classes failed
identically: yangson rejects BOTH the valid and the bad instance
with `RawMemberError` at the `/native/ip` (resp. `/native/ipv6`)
member itself — the chain-built state is rejected before the
target leaf's own constraint is ever reached (kept 1/2 for every
class: the bad instance counts as "invalid" only because the whole
state is unresolvable). A control check confirmed this is not a
builder-encoding artefact: a hand-written minimal state for
`/native/ip/reflexive-list/timeout` was rejected with
RawMemberError under BOTH the module-qualified key
(`Cisco-IOS-XE-ip:ip`) and the unqualified key (`ip`). The scoped
yangson data model simply cannot resolve any member of the
`/native/ip` or `/native/ipv6` subtrees — the same B1 family of
failure documented for Cisco-IOS-XE-ip in v61 §1 (the module's
presence as a name in the library file does not make its
augmented members resolvable in the scoped model). No class was
relabelled and no state was enriched to rescue a class — the
v53/v55/v61/v76/v78/v84/v86/v88/v90 discipline.

## 2. Consequence

With 0 GO classes there is nothing to generate: no holdout, IV or
SR/TE batch was started, and no quota/split question arises. The
ip/ipv6 trees join the documented NO-GO tail (v90 plan §1) as
exhausted on the current probe map. Arbitrable depth over these
trees would require a scoped-library extension (B1) — which means
re-validating all prior verdicts and stays HELD, exactly as
before. The remaining frontiers after v92 are therefore:
cross-family compositions, or the B1 library extension (held).
Training stays held until Avinash says run it; the future run's
base model is NOT Qwen (US model, "Thinking Systems Inkling 2
Mini", name as he stated it).

## 3. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson library
  → PM-only; this plan §1 adds the whole /native/ip + /native/ipv6
  subtrees (195 probed classes, all RawMemberError NO-GO, plus
  1,624 module-filtered paths and 2 PRE_EXCLUDED) to the same
  documented absence. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged (no vrf-route class
  reached arbitration; see §1).
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule). No v92 reservations were created.
