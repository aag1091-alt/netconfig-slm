# Corpus v83 plan — DEPTH tranche 81 (RS, clock profiles)

Status: written 2026-12-05 BEFORE any v83 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v82 supplied IV/SR/TE depth over
the 14 yangson-arbitrable clock classes and explicitly deferred RS
to this tranche (the v80→v81 pattern). This tranche supplies that RS:
hand-authored deployment profiles embedded in the prompt, each rule
a simple declarative predicate over one (or two) v82-ground clock
leaves, 15 questions per rule, verdicts computed by the predicate in
the generator and re-evaluated independently by fresh checker code
that parses the rule text and the tested value(s) back out of the
prompt. RS records carry `validation: {tool: none}` — no yangson
arbitration applies to profile rules (v23/v25/v27/v29/v31/v33/v36/
v38/v40/v42/v44/v46/v48/v50/v54/v56/v58/v60/v62/v64/v66/v68/v70/
v73/v75/v77/v79/v81 precedent); the base schema facts (ranges) come
from pyang only, via `gen_corpus_v4.wide_facts`, and every rule's
source path is a real constrained fact in that supply (re-verified
2026-12-05, §1 — all 8 chosen paths present, ranges identical to
the v82 §1 yangson-probed values, every class must/when-free).
Supply note: the v82 GO set carries only **8 range classes** (the
other 6 GO classes are enumerations, which are NOT RS targets —
numeric predicates only, the v38/v40/v75/v81 convention). 8 distinct
leaves cannot fill the 24 train rule slots of the standard
6-profile × 4-rule train shape with leaf-disjoint profiles, so this
tranche uses the strongest available selection and discloses the
shortfall here rather than padding (the v70/v75 cross-profile-reuse
pattern, extended): every profile targets at least four DISTINCT
leaves and no profile reuses the same leaf in two of its rules (the
v23 guard, held in full); all 8 range leaves are covered at least
three times in train, each reuse with a DIFFERENT predicate (and
different thresholds / question values) from every other rule
touching the same leaf. Holdout profiles likewise touch train
leaves only with different predicates, thresholds and question
values, so holdout prompts are disjoint from train prompts by
construction as well as by the zero-overlap gate. One disclosed
scope choice: the timezone hours leaf's base range is −23..23;
all RS question values for it are drawn from 0..23 (inside the
base range), because the established RS question/verifier numeric
format is unsigned — the profile predicates remain the stricter
constraint on every tested value. No Codex gate. Corpus v1–v82
files are FROZEN. All v83 work lands as new files:
`gen_corpus_v83.py`, `corpus/parts_v83/`,
`corpus/train_v83_additions.jsonl`, `corpus/dev_v83_additions.jsonl`,
`corpus/holdout_v83.jsonl`, `corpus/BUILD_V83_LOG.md`,
`corpus/manifest_v83_addendum.json`, `verify_v83_rs.py`,
`verify_v83_holdout.py`, `verify_v83_common.py`.

Baseline (verified 2026-12-05 by line count): corpus total
**110,101 train**, dev (incl. base) 5,147, holdouts total 12,491.
Coverage after v82 (strict, v3_coverage.py): **75,096 raw /
39,760 normalized** of 154,052 / 68,248 eligible (goal 77,026 raw
= 50%; 75,096 = 97.5% of the goal). This is a DEPTH tranche over
leaves already evidenced in v82, so coverage is expected to stay
flat — the gain is RS depth, reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-05)

All 8 v82 §1 range classes were re-checked in the wide pyang
supply (`gen_corpus_v4.wide_facts`, repo `.venv`): every path
present (transparent form), type/range identical to the v82 §1
yangson-probed values, `must=[]` / `when=[]` on every leaf:

Clock summer-time (6 range classes, all under
`/native/clock/summer-time`):

- `/native/clock/summer-time/date-end-day` uint8 1..31
- `/native/clock/summer-time/date-end-year` uint32 1993..2035
- `/native/clock/summer-time/offset` uint16 1..1440
- `/native/clock/summer-time/start-day` uint8 1..31
- `/native/clock/summer-time/start-year` uint32 1993..2035
- `/native/clock/summer-time/recurring-offset` uint16 1..1440

Clock timezone (2 range classes, all under `/native/clock/timezone`):

- `/native/clock/timezone/hours` int8 −23..23 (RS values 0..23 only, §0 scope note)
- `/native/clock/timezone/minutes` int8 0..59

NOT RS targets (enumerations, IV depth only in v82, per the
numeric-predicates-only convention): summer-time date-end-month,
summer-time start-month, summer-time recurring-end-day,
summer-time recurring-end-month, summer-time recurring-start-day,
summer-time recurring-start-month.

Predicate vocabulary (v38/v40/v42/v44/v68/v70/v73/v75/v77/v79/v81
style): cap, floor, multiple, exactly, and one pair comparison per
profile at most ("X must be below Y", both values in the question;
pair nouns carry no standalone digits). Every tested value lies
inside the leaf's base schema range — the profile is always the
stricter constraint.

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (…P253/P254 v81 holdout;
v82 authored no RS profiles). v83 train = **P255–P260**; v83
holdout = **P261/P262** (reserved — never in any train/dev record;
the generator asserts this). Train profiles (4 rules × 15 = 60
each, 360 total):

- **P255 clock summer-time date standard**: (1) clock summer-time
  date-end-day cap 28; (2) clock summer-time date-end-year floor
  2000; (3) clock summer-time date offset multiple of 60;
  (4) clock summer-time start-day exactly 15.
- **P256 clock summer-time start standard**: (1) clock summer-time
  start-day cap 20; (2) clock summer-time start-year floor 2010;
  (3) clock summer-time recurring-offset multiple of 30;
  (4) clock timezone hours exactly 5.
- **P257 clock timezone standard**: (1) clock timezone hours
  cap 12; (2) clock timezone minutes floor 30; (3) clock
  summer-time date-end-day multiple of 7; (4) clock summer-time
  date offset exactly 60.
- **P258 clock summer-time year standard**: (1) clock summer-time
  date-end-year cap 2030; (2) clock summer-time start-year
  multiple of 5; (3) clock timezone minutes cap 45; (4) clock
  summer-time recurring-offset floor 120.
- **P259 clock offset standard**: (1) clock summer-time date
  offset floor 30; (2) clock summer-time recurring-offset exactly
  120; (3) clock timezone hours multiple of 3; (4) clock
  summer-time start-day floor 10.
- **P260 clock relation standard**: (1) pair — clock summer-time
  start-day must be below clock summer-time date-end-day;
  (2) clock summer-time date-end-year multiple of 10; (3) clock
  timezone minutes multiple of 15; (4) clock summer-time
  start-year cap 2025.

Holdout profiles (4 rules × 15 = 60 each, 120 total; generated
FIRST; every rule re-predicates a train leaf with a different
predicate/threshold — the v23 precedent):

- **P261 clock holdout standard**: (1) clock summer-time
  date-end-day floor 5; (2) clock summer-time date offset cap
  720; (3) clock timezone hours floor 8; (4) clock summer-time
  recurring-offset multiple of 60.
- **P262 clock holdout relation standard**: (1) pair — clock
  timezone hours must be below clock timezone minutes; (2) clock
  summer-time start-day multiple of 5; (3) clock summer-time
  date-end-year exactly 2020; (4) clock summer-time start-year
  floor 2020.

Leaf accounting: train rules touch 25 leaf-slots over the 8
distinct range leaves (the P260 pair counts two slots); every
range leaf appears in train at least three times, each time with
a different predicate; holdout rules touch 9 further leaf-slots
over all 8 leaves, each with a different predicate and threshold
from its train rules. Within-profile leaf-disjointness holds for
all eight profiles (P255 4 distinct, P256 4, P257 4, P258 4,
P259 4, P260 5 counting the pair's two leaves, P261 4, P262 5
counting the pair's two leaves).

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v83** — RS P261/P262 only, split `held_out_v83`,
   zero prompt overlap against every v1–v82 file, gated
   in-generator.
2. **RS clock** — P255–P260, prompt-deduped against ALL prior
   files + holdout-v83, splits by the v4 group-ordered quota
   (quota 24: 360 records → train 335 / dev 25 expected).
3. **Finalize** — additions assembly, manifest_v83_addendum with
   strict coverage before/after, BUILD_V83_LOG completion, git
   freeze check on v1–v82 files.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V83_LOG.md entry → commit,
direct to main. No "Co-Authored-By: Muse" trailer. Publishing:
push to origin + coverage Pages refresh is authorized (Avinash,
2026-12-02); the slm.aag1091.com public-log clone is NOT touched
in this tranche. Hugging Face publishing still waits.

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

## 5. After v83

With v83 the clock tree has full IV/SR/TE/RS depth on the v82
probe map (RS over all 8 range classes; the 6 enumeration classes
and the 12 choice/case summer-time classes keep their v82 depth
only — RS over the range leaves among them is what this tranche
adds). Next frontiers: cross-family compositions, or further new
arbitrable ground (the remaining v78 §1 inventory supply, ~187
further GO classes). Training stays held until Avinash says run
it; the future run's base model is NOT Qwen (US model, "Thinking
Systems Inkling 2 Mini", name as he stated it). (The full-corpus
Tinker run launched 2026-12-04 at Avinash's direct word in chat is
separate work, observed and left untouched by this job; this
tranche does no training, $0 spend.)
