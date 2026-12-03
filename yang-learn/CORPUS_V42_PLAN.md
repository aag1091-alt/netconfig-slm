# Corpus v42 plan — DEPTH tranche 40 (RS, SNMP rest-of-tree profiles)

Status: written 2026-12-03 BEFORE any v42 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v41 supplied IV/SR/TE depth over
the SNMP rest-of-tree (the ground the v30 plan §1 left un-probed)
and explicitly deferred RS to a later tranche (the v30→v31,
v37→v38, v39→v40 pattern). This tranche supplies that RS:
hand-authored deployment profiles embedded in the prompt, each rule
a simple declarative predicate over one (or two) SNMP rest-of-tree
leaves, 15 questions per rule, verdicts computed by the predicate
in the generator and re-evaluated independently by fresh checker
code that parses the rule text and the tested value(s) back out of
the prompt. RS records carry `validation: {tool: none}` — no
yangson arbitration applies to profile rules (v23/v25/v27/v29/
v31/v33/v36/v38/v40 precedent); the base schema facts (ranges)
come from pyang only, via `gen_corpus_v4.wide_facts`, and every
rule's source path is a real constrained fact in that supply
(re-verified 2026-12-03, §1 — all 18 v41 §1 range paths present
via the transparent→full path index, ranges identical to the v41
§1 yangson-probed values, every class must/when-free). Design
guard from v23: no profile reuses the same leaf in two of its
rules; every profile targets at least four DISTINCT leaves (a pair
rule targets two distinct leaves and counts both). No Codex gate.
Corpus v1–v41 files are FROZEN. All v42 work lands as new files:
`gen_corpus_v42.py`, `corpus/parts_v42/`,
`corpus/train_v42_additions.jsonl`, `corpus/dev_v42_additions.jsonl`,
`corpus/holdout_v42.jsonl`, `corpus/BUILD_V42_LOG.md`,
`corpus/manifest_v42_addendum.json`, `verify_v42_rs.py`,
`verify_v42_holdout.py`, `verify_v42_common.py`.

Baseline (verified 2026-12-03 by line count): corpus total
**83,900 train**, dev (incl. base) 3,695, holdouts total 4,480.
Coverage after v41 (strict, v3_coverage.py): **74,973 raw /
39,637 normalized** of 154,052 / 68,248 eligible (goal 77,026 raw
= 50%; 74,973 = 97.3% of the goal). This is a DEPTH tranche over
leaves already evidenced in v41, so coverage is expected to stay
flat — the gain is RS depth, reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-03)

All 18 v41 §1 range classes were re-checked in the wide pyang
supply (`gen_corpus_v4.wide_facts`, repo `.venv`): every path
present exactly once via the transparent→full path index (the
transparent paths below elide choice/case segments — group
`security-model`, `access-option`, `interface-choice` — exactly
as in v41), type/range identical to the v41 §1 yangson-probed
values, `must=[]` / `when=[]` on every leaf:

- group standard-acl (uint32 1..99 each):
  `/native/snmp-server/group/v3/security-level-list-config/access-config/standard-acl`;
  `/native/snmp-server/group/v3/security-level-list-context/access-config/standard-acl`;
  `/native/snmp-server/group/v3/security-level-list/access-config/standard-acl`
- user standard-acl (uint32 1..99 each):
  `/native/snmp-server/user/names/v3/auth-config/access-config/standard-acl`;
  `/native/snmp-server/user/names/v3/auth-config/priv-config/aes/access-config/standard-acl`;
  `/native/snmp-server/user/names/v3/encrypted/auth-config/access-config/standard-acl`;
  `/native/snmp-server/user/names/v3/encrypted/access-config/standard-acl`;
  `/native/snmp-server/user/names/v3/encrypted/auth-config/priv-config/aes/access-config/standard-acl`
- source-interface informs (Loopback / MFR uint32
  0..2147483647, CEM-ACR uint8 0..255):
  `/native/snmp-server/source-interface/informs/Loopback`;
  `/native/snmp-server/source-interface/informs/MFR`;
  `/native/snmp-server/source-interface/informs/CEM-ACR`
- source-interface traps (same ranges):
  `/native/snmp-server/source-interface/traps/Loopback`;
  `/native/snmp-server/source-interface/traps/MFR`;
  `/native/snmp-server/source-interface/traps/CEM-ACR`
- trap-source (same ranges; Vlan uint16 1..4094):
  `/native/snmp-server/trap-source/Loopback`;
  `/native/snmp-server/trap-source/MFR`;
  `/native/snmp-server/trap-source/CEM-ACR`;
  `/native/snmp-server/trap-source/Vlan`

All 18 classes are used as rule targets across the 8 profiles
below (24 train rules + 8 holdout rules = 32 rule slots; the
eight standard-acl classes differ by full path, so they are
distinct leaves). The 22 v41 enum/pattern/length specials and
the 8 duplicate-key specials are NOT RS targets (numeric
predicates only, the v38/v40 convention).

Predicate vocabulary (v38/v40 style): cap, floor, multiple,
exactly, and one pair comparison per profile at most ("X must be
below Y", both values in the question; pair nouns carry no
digits). Every tested value lies inside the leaf's base schema
range — the profile is always the stricter constraint.

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (…P95–P100 v40 train,
P101/P102 v40 holdout). v42 train = **P103–P108**; v42 holdout =
**P109/P110** (reserved — never in any train/dev record; the
generator asserts this). Train profiles (4 rules × 15 = 60 each,
360 total):

- **P103 snmp rest group standard**: (1) group config
  standard-acl cap 50; (2) group context standard-acl floor 10;
  (3) group list standard-acl cap 75; (4) trap-source Vlan cap
  1000.
- **P104 snmp rest user standard**: (1) user auth-config
  standard-acl cap 50; (2) user aes standard-acl floor 20;
  (3) user encrypted auth-config standard-acl cap 60; (4) user
  encrypted standard-acl floor 5.
- **P105 snmp rest encrypted source standard**: (1) user
  encrypted aes standard-acl cap 40; (2) source-interface
  informs Loopback cap 100; (3) source-interface informs MFR
  floor 10; (4) source-interface informs CEM-ACR cap 100.
- **P106 snmp rest traps standard**: (1) source-interface traps
  Loopback floor 100; (2) source-interface traps MFR cap 500;
  (3) source-interface traps CEM-ACR floor 10; (4) trap-source
  Loopback cap 1000.
- **P107 snmp rest trap-source standard**: (1) trap-source MFR
  floor 50; (2) trap-source CEM-ACR cap 200; (3) group config
  standard-acl floor 25; (4) user auth-config standard-acl
  multiple of 5.
- **P108 snmp rest relation standard**: (1) pair — trap-source
  Loopback below trap-source Vlan; (2) group list standard-acl
  multiple of 3; (3) user encrypted aes standard-acl floor 15;
  (4) source-interface traps Loopback exactly 42.

Holdout profiles (60 each, 120 total; generated FIRST):

- **P109 snmp rest reserved standard**: (1) group context
  standard-acl cap 30; (2) user aes standard-acl cap 45;
  (3) source-interface informs MFR cap 250; (4) trap-source MFR
  floor 200.
- **P110 snmp rest holdout relation standard**: (1) pair —
  source-interface informs Loopback below source-interface traps
  Loopback; (2) user encrypted standard-acl cap 35; (3) group
  list standard-acl floor 40; (4) trap-source CEM-ACR multiple
  of 10.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v42** — RS P109/P110 only, split `held_out_v42`,
   zero prompt overlap against every v1–v41 file, gated
   in-generator.
2. **RS SNMP rest-of-tree** — P103–P108, prompt-deduped against
   ALL prior files + holdout-v42, splits by the v4 group-ordered
   quota (quota 24: 360 records → train 335 / dev 25 expected).
3. **Finalize** — additions assembly, manifest_v42_addendum with
   strict coverage before/after, BUILD_V42_LOG completion, git
   freeze check on v1–v41 files.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V42_LOG.md entry → commit,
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

## 5. After v42

With v42 the SNMP rest-of-tree has full IV/SR/TE/RS depth on the
v41 probe map (the VRF-must and union-typed subtrees excluded at
v41 plan time stay excluded). Remaining frontiers: cross-family
compositions, second-pass depth in other families, or new
arbitrable ground. Training stays held until Avinash says run
it; the future run's base model is NOT Qwen (US model, "Thinking
Systems Inkling 2 Mini", name as he stated it).
