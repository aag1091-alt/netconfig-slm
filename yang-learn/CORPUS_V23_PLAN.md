# Corpus v23 plan — DEPTH tranche 21 (RS, router IS-IS profiles)

Status: written 2026-12-02 BEFORE any v23 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs); when path-meaning breadth is exhausted, proceed into
IV/SR/TE/RS depth tranches by the established method, IS-IS RS
profiles first. No Codex gate (the board does not block generation).
Corpus v1–v22 files are FROZEN: no earlier corpus file, part,
manifest, holdout or combined train file is modified. All v23 work
lands as new files: `gen_corpus_v23.py`,
`corpus/parts_v23/`, `corpus/train_v23_additions.jsonl`,
`corpus/dev_v23_additions.jsonl`, `corpus/holdout_v23.jsonl`,
`corpus/BUILD_V23_LOG.md`, `corpus/manifest_v23_addendum.json`,
`verify_v23_rs.py`, `verify_v23_holdout.py`.

Why RS, why IS-IS: PM train breadth is EXHAUSTED (v21 finalize:
0 train-eligible facts outside the reserved slices). v22 added
IV + SR/TE depth for `/native/router/isis` and explicitly deferred
RS: "RS profiles need new declarative predicate design over IS-IS
instances" (v22 plan §3, BUILD_V22_LOG drops summary). This tranche
supplies that design, following the v3–v5 RS method exactly:
hand-authored deployment profiles embedded in the prompt, each
rule a simple declarative predicate over one (or two) IS-IS leaves,
15 questions per rule, verdicts computed by the predicate in the
generator and re-evaluated independently by fresh checker code
that parses the rule text and the tested value(s) back out of the
prompt. RS records carry `validation: {tool: none}` — no yangson
arbitration applies to profile rules (v3–v5 precedent); the base
schema facts (ranges, enumeration) come from pyang only, via
`gen_corpus_v4.wide_facts`, and every rule's source path is a real
constrained fact in that supply (probed 2026-12-02, §1).

Baseline (re-verified 2026-12-02 by line count): corpus total
**77,437 train** (v1 1,047 + v2 371 + v3 2,782 + v4 5,213 + v5
22,419 + v6 19,732 + v7 3,562 + v8 3,508 + v9 3,283 + v10 2,833 +
v11 2,317 + v12 1,626 + v13 1,280 + v14 1,244 + v15 1,244 + v16
1,231 + v17 1,217 + v18 1,203 + v19 968 + v20 217 + v21 20 + v22
120), dev (incl. base) 3,230, holdouts total 2,335. Coverage after
v22 (strict, v3_coverage.py): **74,934 raw / 39,598 normalized**
of 154,052 / 68,248 eligible (goal 77,026 raw = 50%; 74,934 =
97.3% of the goal). This is a DEPTH tranche over leaves already
PM/IV/SR/TE-evidenced in v5/v6/v22, so raw/normalized coverage is
expected to stay flat — the gain is RS depth on a previously
RS-uncovered family, reported as such.

## 1. Source paths (pyang facts, probed 2026-12-02)

All seven rule-target leaves are constrained facts in the wide
pyang supply (module Cisco-IOS-XE-isis for every one):

- `/native/router/isis/lsp-mtu` — uint32 range 128..4352
- `/native/router/isis/lsp-refresh-interval` — uint32 1..65535
- `/native/router/isis/max-lsp-lifetime` — uint32 1..65535
- `/native/router/isis/max-area-addresses` — uint32 3..254
- `/native/router/isis/fast-flood/number` — uint32 1..15
- `/native/router/isis/psnp-interval/number` — uint32 1..10000
- `/native/router/isis/is-type/levels` — enumeration
  {level-1, level-2-only, level-1-2}

Excluded by probe: `/native/router/isis/net/tag` is NOT in the
constrained-fact supply (typedef isis-net is a plain string, the
v22 NO-GO), so no NET-value rule is authored; profile rules target
only the seven leaves above.

Predicate vocabulary (each independently re-evaluable from the
prompt text alone, v5 verifier style): cap ("must not exceed N"),
floor ("must be at least N"), multiple ("must be a multiple of
N"), exactly ("must be exactly N"), enumeration set ("must be one
of A, B" / "must be A"), and one pair comparison per profile at
most ("X must be below Y", both values in the question).

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence: P1–P6 bench/v1,
P7–P12 v3 train, P13/P14 v3 holdout, P15–P20 v4 train, P21/P22
v4 holdout, P23–P28 v5 train, P29/P30 v5 holdout. v23 train =
**P31–P36**; v23 holdout = **P37/P38** (reserved — never in any
train/dev record; the generator asserts no train/dev prompt
contains "profile P37" or "profile P38").

Train profiles (4 rules × 15 questions = 60 records each, 360
total):

- **P31 IS-IS core design standard**: (1) lsp-mtu cap 1492;
  (2) lsp-refresh-interval floor 900; (3) max-area-addresses
  cap 10; (4) fast-flood/number cap 5.
- **P32 IS-IS timer discipline**: (1) max-lsp-lifetime floor
  1200; (2) psnp-interval/number cap 100; (3)
  lsp-refresh-interval cap 3600; (4) max-lsp-lifetime multiple
  of 60.
- **P33 IS-IS level policy**: (1) is-type/levels one of
  {level-2-only, level-1-2}; (2) lsp-mtu floor 1400;
  (3) max-area-addresses floor 5; (4) psnp-interval/number
  floor 10.
- **P34 IS-IS conservative edge**: (1) lsp-mtu cap 1400;
  (2) fast-flood/number floor 3; (3) lsp-refresh-interval
  multiple of 300; (4) max-lsp-lifetime cap 7200.
- **P35 IS-IS relation standard**: (1) pair —
  lsp-refresh-interval below max-lsp-lifetime; (2)
  max-area-addresses cap 100; (3) is-type/levels must not be
  level-1 (allowed iff levels != level-1); (4) lsp-mtu exactly
  1492.
- **P36 IS-IS strict core**: (1) lsp-refresh-interval cap 900;
  (2) max-lsp-lifetime floor 3600; (3) fast-flood/number
  multiple of 5; (4) lsp-mtu floor 1500.

Holdout profiles (60 records each, 120 total; generated FIRST):

- **P37 IS-IS reserved-range standard**: (1) lsp-mtu floor
  2000; (2) lsp-refresh-interval multiple of 1000;
  (3) max-area-addresses cap 50; (4) is-type/levels must be
  level-1.
- **P38 IS-IS holdout timer standard**: (1) max-lsp-lifetime
  exactly 1200; (2) pair — psnp-interval/number below
  lsp-refresh-interval; (3) fast-flood/number cap 7;
  (4) lsp-mtu cap 2000.

Question values are fixed per rule in `gen_corpus_v23.py`
(boundary-hugging mixes in the v5 style: values on both sides of
every threshold, the threshold itself repeated, scenario numbers
in the question text so repeated values still yield distinct
prompts). Profile rule texts are authored, never templated from
schema text (SCALE_DESIGN discipline).

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v23** — RS P37/P38 only, split `held_out_v23`,
   zero prompt overlap against every v1–v22 train/dev file,
   part and holdout, gated in-generator (any overlap aborts).
2. **RS IS-IS** — P31–P36, prompt-deduped against ALL prior
   files + holdout-v23, splits by the v4 group-ordered quota
   (quota 24, v5 RS precedent: 360 records → ~335 train /
   ~25 dev).
3. **Finalize** — additions assembly, manifest_v23_addendum
   with strict coverage before/after (same file-set convention
   as v22 finalize — v22 set + v23 train/dev additions),
   BUILD_V23_LOG completion, git freeze check on v1–v22 files.

Every batch: generate → prompt dedupe against ALL prior
splits/parts/holdouts → independent verification (fresh checker
per batch: `verify_v23_rs.py` re-evaluates every train/dev
verdict from prompt text; `verify_v23_holdout.py` does the same
for P37/P38 plus zero-overlap and reservation checks) →
BUILD_V23_LOG.md entry → commit, direct to main. No
"Co-Authored-By: Muse" trailer on any commit. Publishing:
push to origin + Pages refresh is authorized (Avinash,
2026-12-02); Hugging Face publishing still waits for milestones.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: Cisco-IOS-XE-bgp / Cisco-IOS-XE-rip absent
  from the scoped yangson library → no BGP/RIP instance
  arbitration; BGP/RIP stay PM-only. Library unmodified.
- **VRF_DEF_MUST**: unchanged, out of scope.
- **NO_RENDERER**: no deterministic CLI renderer for the new
  families → PV skipped for them, unchanged.
- Reserved holdout pools (reserved-list interface facts,
  reserved-hash facts) stay holdout-only — never reused for
  train (hard rule, not surfaced as a decision).

## 5. After v23

Remaining depth frontiers: IV/SR/TE/RS depth probes for LISP,
then policy, crypto, SNMP, AAA (order per Avinash's 2026-12-02
clarification, Muse/Codex judgment), each plan-first with new
yangson probes per family. Training stays held until Avinash
says run it; the future run's base model is NOT Qwen (US model,
"Thinking Systems Inkling 2 Mini", name as he stated it).
