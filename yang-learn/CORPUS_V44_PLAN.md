# Corpus v44 plan — DEPTH tranche 42 (RS, IS-IS rest-of-tree profiles)

Status: written 2026-12-03 BEFORE any v44 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v43 supplied IV/SR/TE depth over
the IS-IS rest-of-tree (the ground the v22 plan never probed) and
explicitly deferred RS to this tranche (the v41→v42 pattern). This
tranche supplies that RS: hand-authored deployment profiles embedded
in the prompt, each rule a simple declarative predicate over one (or
two) IS-IS rest-of-tree leaves, 15 questions per rule, verdicts
computed by the predicate in the generator and re-evaluated
independently by fresh checker code that parses the rule text and
the tested value(s) back out of the prompt. RS records carry
`validation: {tool: none}` — no yangson arbitration applies to
profile rules (v23/v25/v27/v29/v31/v33/v36/v38/v40/v42 precedent);
the base schema facts (ranges) come from pyang only, via
`gen_corpus_v4.wide_facts`, and every rule's source path is a real
constrained fact in that supply (re-verified 2026-12-03, §1 — all
22 v43 §1 range paths present, ranges identical to the v43 §1
yangson-probed values, every class must/when-free; the two
transparent paths — set-sa-bit maximum, distribute throttle —
resolve through the transparent→full path index exactly as in
v43). Design guard from v23: no profile reuses the same leaf in
two of its rules; every profile targets at least four DISTINCT
leaves (a pair rule targets two distinct leaves and counts both).
No Codex gate. Corpus v1–v43 files are FROZEN. All v44 work lands
as new files: `gen_corpus_v44.py`, `corpus/parts_v44/`,
`corpus/train_v44_additions.jsonl`, `corpus/dev_v44_additions.jsonl`,
`corpus/holdout_v44.jsonl`, `corpus/BUILD_V44_LOG.md`,
`corpus/manifest_v44_addendum.json`, `verify_v44_rs.py`,
`verify_v44_holdout.py`, `verify_v44_common.py`.

Baseline (verified 2026-12-03 by line count): corpus total
**84,565 train**, dev (incl. base) 3,746, holdouts total 4,700.
Coverage after v43 (strict, v3_coverage.py): **74,976 raw /
39,640 normalized** of 154,052 / 68,248 eligible (goal 77,026 raw
= 50%; 74,976 = 97.3% of the goal). This is a DEPTH tranche over
leaves already evidenced in v43, so coverage is expected to stay
flat — the gain is RS depth, reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-03)

All 22 v43 §1 range classes were re-checked in the wide pyang
supply (`gen_corpus_v4.wide_facts`, repo `.venv`): every path
present exactly once (two via the transparent→full path index),
type/range identical to the v43 §1 yangson-probed values,
`must=[]` / `when=[]` on every leaf:

- `/native/router/isis/priority` uint8 0..127
- `/native/router/isis/maximum-paths` uint32 1..32
- `/native/router/isis/adjacency/stagger/init-number` uint32 2..64
- `/native/router/isis/prc-interval/interval` uint32 1..120
- `/native/router/isis/prc-interval/initial-wait` uint32 1..120000
- `/native/router/isis/prc-interval/minimum-wait` uint32 1..120000
- `/native/router/isis/lsp-fast-flooding/max-lsp-tx` uint32 33..5000
- `/native/router/isis/lsp-fast-flooding/remote-psnp-delay`
  uint32 1..10000
- `/native/router/isis/distance/ip-distance/number` uint8 1..255
- `/native/router/isis/distance/clns-distance/number` uint8 1..255
- `/native/router/isis/update-queue-depth` uint32 1..2147483647
- `/native/router/isis/skeptical/interval` uint16 0..1440
- `/native/router/isis/uloop-ribupdate/microloop/avoidance/rib-update-delay`
  uint32 1..600000
- `/native/router/isis/mpls/traffic-eng/scanner/interval`
  uint32 1..60
- `/native/router/isis/mpls/traffic-eng/scanner/max-flash/max-flash-value`
  uint32 0..200
- `/native/router/isis/redistribute/maximum-prefix/number`
  uint32 1..4294967295
- `/native/router/isis/redistribute/maximum-prefix/threshold-value`
  uint32 1..100
- `/native/router/isis/redistribute/connected/metric`
  uint32 0..4261412864
- `/native/router/isis/fast-reroute/tie-break/level-1/downstream`
  uint8 1..255
- `/native/router/isis/fast-reroute/ti-lfa/level-1/maximum-metric`
  uint32 1..4294967295
- `/native/router/isis/set-sa-bit/intervals/maximum`
  uint32 1..3600 (transparent path; full path carries the
  set-sa-bit-choice/intervals-case segments)
- `/native/router/isis/distribute/link-state/link-state-only-levels/throttle`
  uint8 5..20 (transparent path; full path carries the
  link-state-options segments)

All 22 classes are used as rule targets across the 8 profiles
below (24 train rules + 8 holdout rules = 32 rule slots; the two
pair rules each target two distinct leaves). The v43 enumeration
class (area-password/encrypt) is NOT an RS target (numeric
predicates only, the v38/v40/v42 convention).

Predicate vocabulary (v38/v40/v42 style): cap, floor, multiple,
exactly, and one pair comparison per profile at most ("X must be
below Y", both values in the question; pair nouns carry no
digits). Every tested value lies inside the leaf's base schema
range — the profile is always the stricter constraint.

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (…P109/P110 v42
holdout). v44 train = **P111–P116**; v44 holdout = **P117/P118**
(reserved — never in any train/dev record; the generator asserts
this). Train profiles (4 rules × 15 = 60 each, 360 total):

- **P111 isis rest core standard**: (1) priority cap 100;
  (2) maximum-paths floor 4; (3) adjacency stagger init-number
  cap 32; (4) prc-interval interval floor 10.
- **P112 isis rest timers standard**: (1) prc-interval
  initial-wait cap 60000; (2) prc-interval minimum-wait floor
  500; (3) lsp-fast-flooding max-lsp-tx cap 1000;
  (4) lsp-fast-flooding remote-psnp-delay floor 100.
- **P113 isis rest distance standard**: (1) distance
  ip-distance number cap 200; (2) distance clns-distance number
  floor 50; (3) update-queue-depth cap 100000; (4) skeptical
  interval floor 60.
- **P114 isis rest scanner standard**: (1) uloop-ribupdate
  rib-update-delay cap 100000; (2) mpls traffic-eng scanner
  interval floor 5; (3) mpls traffic-eng scanner max-flash-value
  cap 100; (4) redistribute maximum-prefix number floor 1000.
- **P115 isis rest reroute standard**: (1) redistribute
  maximum-prefix threshold-value cap 75; (2) redistribute
  connected metric floor 100; (3) fast-reroute tie-break level-1
  downstream cap 100; (4) fast-reroute ti-lfa level-1
  maximum-metric floor 1000.
- **P116 isis rest relation standard**: (1) pair — prc-interval
  interval below prc-interval initial-wait; (2) set-sa-bit
  intervals maximum multiple of 100; (3) distribute link-state
  throttle cap 15; (4) maximum-paths exactly 16.

Holdout profiles (60 each, 120 total; generated FIRST):

- **P117 isis rest reserved standard**: (1) priority floor 20;
  (2) lsp-fast-flooding max-lsp-tx floor 500; (3) redistribute
  maximum-prefix threshold-value floor 30; (4) skeptical
  interval cap 720.
- **P118 isis rest holdout relation standard**: (1) pair —
  lsp-fast-flooding max-lsp-tx below redistribute
  maximum-prefix number; (2) maximum-paths cap 24; (3)
  uloop-ribupdate rib-update-delay cap 50000; (4) distribute
  link-state throttle floor 8.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v44** — RS P117/P118 only, split `held_out_v44`,
   zero prompt overlap against every v1–v43 file, gated
   in-generator.
2. **RS IS-IS rest-of-tree** — P111–P116, prompt-deduped against
   ALL prior files + holdout-v44, splits by the v4 group-ordered
   quota (quota 24: 360 records → train 335 / dev 25 expected).
3. **Finalize** — additions assembly, manifest_v44_addendum with
   strict coverage before/after, BUILD_V44_LOG completion, git
   freeze check on v1–v43 files.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V44_LOG.md entry → commit,
direct to main. No "Co-Authored-By: Muse" trailer. Publishing:
push to origin + coverage Pages refresh is authorized (Avinash,
2026-12-02); the slm.aag1091.com public-log clone is NOT touched
in this tranche. Hugging Face publishing still waits.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson library
  → PM-only. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v44

With v44 the IS-IS rest-of-tree has full IV/SR/TE/RS depth on the
v43 probe map. Remaining frontiers: second passes for the
remaining first-pass families (LISP rest-of-tree, policy
rest-of-tree), cross-family compositions, or new arbitrable
ground. Training stays held until Avinash says run it; the
future run's base model is NOT Qwen (US model, "Thinking Systems
Inkling 2 Mini", name as he stated it).
