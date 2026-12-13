# Corpus v267 plan — DEPTH tranche 264 (RS, Vif ip profiles)

Status: written 2026-12-13 BEFORE any v267 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v266 supplied IV/SR/TE depth
over the 18 ip-under-Vif GO classes of the v264 fresh probe and
explicitly deferred RS to this tranche (the v260→v261 pattern).
This tranche supplies that RS: hand-authored deployment profiles
embedded in the prompt, each rule a simple declarative predicate
over one v266-ground range leaf, 15 questions per rule, verdicts
computed by the predicate in the generator and re-evaluated
independently by fresh checker code that parses the rule text and
the tested value back out of the prompt. RS records carry
`validation: {tool: none}` — no yangson arbitration applies to
profile rules (v23–v265 RS precedent); the base schema facts
(ranges) come from pyang only, via `gen_corpus_v4.wide_facts` /
the v266 generator's `classes()` table, and every rule's source
path is a real constrained fact in that supply (re-verified
2026-12-13, §1 — the v266 derivation re-run this run: exactly 18
classes, 18 range / 0 enumeration, 12 SR/TE-eligible; all 18 chosen
paths present in the v266 classes() table AND in the v266
train/dev/holdout records, ranges identical to the §1 values
below, every class must/when-free by the v266 class filter;
derive_v267.py + derive_out.txt in hidden_files/v267probe/).
Supply note: the v266 in-scope GO set carries **18 range classes**
(0 enumerations), so all 18 are RS targets. The standard
6-profile × 4-rule train shape has 24 rule slots over the 18
distinct range leaves: the first four profiles are leaf-disjoint
(16 leaves), the fifth covers the last 2 new leaves plus 2 reuses,
and the sixth reuses 4 leaves — every reuse is across profiles
with a DIFFERENT predicate (different predicate kind, or the same
kind at a different threshold), and no profile reuses the same
leaf in two of its rules (the v23 guard, held in full). No pair
rules are authored in this tranche: all rules are standalone
cap/floor/multiple/exactly predicates (the v255/v261 precedent).
Holdout profiles re-predicate train leaves with different
predicates, thresholds and question values (the v23 precedent),
so holdout prompts are disjoint from train prompts by construction
as well as by the zero-overlap gate. No Codex gate.
Corpus v1–v266 files are FROZEN. All v267 work lands as new
files: `gen_corpus_v267.py`, `corpus/parts_v267/`,
`corpus/train_v267_additions.jsonl`,
`corpus/dev_v267_additions.jsonl`, `corpus/holdout_v267.jsonl`,
`corpus/BUILD_V267_LOG.md`, `corpus/manifest_v267_addendum.json`,
`verify_v267_rs.py`, `verify_v267_holdout.py`,
`verify_v267_common.py`. This tranche launches NO training,
spends $0, and publishes nothing to Hugging Face — its records
land in later snapshots.

Baseline (verified 2026-12-13 by line count / manifest
accounting): corpus total **194,731 train**, dev 12,230,
holdouts total 37,927. Coverage after v266 (strict,
v3_coverage.py): **75,189 raw / 39,775 normalized** of
154,052 / 68,250 eligible (goal 77,026 raw = 50%; 75,189 =
97.6% of the goal).
This is a DEPTH tranche over leaves already evidenced in v266,
so coverage is expected to stay flat — the gain is RS depth,
reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-13)

All 18 RS-targeted range classes of the v266 `classes()` table
(derived 2026-12-13 with the repo venv python by running the
v266 generator's `classes()` derivation: exactly 18 classes, 18
range / 0 enumeration — matching the v266 plan §1 in-scope
counts; every path present in transparent form, type/range
identical to the v266 §1 values, `must=[]` / `when=[]` on every
leaf by the v266 class filter). Prompt nouns are digit-free
shorthands (the pair/verifier number-extraction lesson): the
v3-query leaf is spelled "version-three query" in nouns, never
with a digit.

- `/native/interface/Vif/ip/igmp/helper-address/udl/CEM-ACR` — uint8 0..255
- `/native/interface/Vif/ip/igmp/helper-address/udl/Loopback` — uint32 0..2147483647
- `/native/interface/Vif/ip/igmp/helper-address/udl/MFR` — uint32 0..2147483647
- `/native/interface/Vif/ip/igmp/last-member-query-count` — uint8 1..7
- `/native/interface/Vif/ip/igmp/last-member-query-interval` — uint16 100..25500
- `/native/interface/Vif/ip/igmp/limit-container/limit` — uint16 1..64000
- `/native/interface/Vif/ip/igmp/mroute-proxy/CEM-ACR` — uint8 0..255
- `/native/interface/Vif/ip/igmp/mroute-proxy/Loopback` — uint32 0..2147483647
- `/native/interface/Vif/ip/igmp/mroute-proxy/MFR` — uint32 0..2147483647
- `/native/interface/Vif/ip/igmp/proxy-report-interval` — uint16 1..18000
- `/native/interface/Vif/ip/igmp/querier-timeout` — uint16 60..300
- `/native/interface/Vif/ip/igmp/query-interval` — uint16 1..18000
- `/native/interface/Vif/ip/igmp/query-max-response-time` — uint16 1..25
- `/native/interface/Vif/ip/igmp/robustness-variable` — uint8 1..7
- `/native/interface/Vif/ip/igmp/tcn/query/count` — uint16 1..10
- `/native/interface/Vif/ip/igmp/tcn/query/interval` — uint16 1..255
- `/native/interface/Vif/ip/igmp/v3-query-max-response-time` — uint16 1..3175
- `/native/interface/Vif/ip/igmp/version` — uint8 1..3

NOT RS targets: the 3 deferred ipv6-subtree GO classes of the
v264 probe (they keep their deferred status for their own later
tranches, the v93 pattern) and the 5 NO-GO classes of the v264
plan §1, excluded at plan time there.

Predicate vocabulary (v179/v255/v261 style): cap, floor, multiple,
exactly. Every tested value lies inside the leaf's base schema
range — the profile is always the stricter constraint.

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (…P973/P974 v265
holdout — verified by a corpus-wide profile-id scan this run,
highest in use = P974; v266 authored no RS profiles). v267
train = **P975–P980**; v267 holdout = **P981/P982** (reserved —
never in any train/dev record; the generator asserts this).
Train profiles (4 rules × 15 = 60 each, 360 total) — the
v261 profile shapes carried unchanged, with Vif nouns:

- **P975 Vif ip helper standard**: (1) helper-address udl
  CEM-ACR cap 200; (2) helper-address udl Loopback floor 100;
  (3) helper-address udl MFR multiple of 5; (4) last-member-query-count
  exactly 4.
- **P976 Vif ip query standard**: (1) last-member-query-interval
  cap 20000; (2) limit floor 1000; (3) mroute-proxy CEM-ACR
  multiple of 5; (4) mroute-proxy Loopback exactly 1000.
- **P977 Vif ip proxy standard**: (1) mroute-proxy MFR cap
  500000; (2) proxy-report-interval floor 100; (3) querier-timeout
  multiple of 10; (4) query-interval exactly 9000.
- **P978 Vif ip response standard**: (1) query-max-response-time
  cap 20; (2) robustness-variable floor 3; (3) tcn query count
  multiple of 2; (4) tcn query interval exactly 128.
- **P979 Vif ip version standard**: (1) version-three
  query-max-response-time cap 2000; (2) IGMP version floor 2;
  (3) helper-address udl CEM-ACR multiple of 10 (reuse of the
  P975 leaf, different predicate); (4) last-member-query-interval
  floor 1000 (reuse of the P976 leaf, different predicate).
- **P980 Vif ip limit standard**: (1) limit cap 32000
  (reuse of the P976 leaf, different predicate); (2)
  proxy-report-interval multiple of 100 (reuse of the P977 leaf,
  different predicate); (3) querier-timeout exactly 180 (reuse
  of the P977 leaf, different predicate); (4) query-interval
  floor 500 (reuse of the P977 leaf, different predicate).

Holdout profiles (4 rules × 15 = 60 each, 120 total; generated
FIRST; every rule re-predicates a train leaf with a different
predicate/threshold — the v23 precedent):

- **P981 Vif ip holdout standard**: (1) last-member-query-count
  cap 5; (2) query-max-response-time floor 10; (3)
  robustness-variable exactly 5; (4) tcn query count cap 8.
- **P982 Vif ip holdout version standard**: (1) IGMP
  version exactly 3; (2) version-three query-max-response-time
  floor 500; (3) tcn query interval multiple of 5; (4)
  mroute-proxy CEM-ACR floor 50.

Leaf accounting: train rules touch 24 leaf-slots over the 18
distinct range leaves; 12 leaves appear once, 6 leaves appear
twice (helper-address udl CEM-ACR, last-member-query-interval,
limit, proxy-report-interval, querier-timeout, query-interval),
every time with a different predicate+threshold. Holdout rules
touch 8 further leaf-slots over 8 distinct leaves, each with a
different predicate and threshold from its train rules.
Within-profile leaf-disjointness holds for all eight profiles
(4 distinct leaves each; no pair rules in this tranche).

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v267** — RS from P981/P982 only, split
   `held_out_v267`, zero prompt overlap against every v1–v266
   file, gated in-generator.
2. **RS Vif ip** — profiles P975–P980 (part
   `rs_vifip`).
3. **Finalize** — additions assembly, manifest_v267_addendum
   with strict coverage before/after, BUILD_V267_LOG
   completion, git freeze check on v1–v266 files.

Split quota: RS tranches v23–v265 used quota 24 for the
360-record RS part (realized train 335 / dev 25); carried
unchanged.

Every batch: generate → prompt dedupe → independent
verification (fresh checker per batch) → BUILD_V267_LOG.md entry
→ commit, direct to main. No "Co-Authored-By: Muse" trailer.
Publishing: push to origin + coverage Pages refresh is authorized
(Avinash, 2026-12-02); the slm.aag1091.com public-log clone is NOT
touched in this tranche. Hugging Face publishing still waits.

Generator: `gen_corpus_v267.py` (adapted from
gen_corpus_v261.py; disclosed adaptations: scope Multilink ip →
Vif ip throughout, version v261 → v267 throughout, supply
v260 → v266, profile ids P951–P956/P957/P958 → P975–P980 train /
P981/P982 holdout, part name rs_multilinkip → rs_vifip,
profile functions _rs_profiles261/_rs_profiles_holdout261 →
_rs_profiles267/_rs_profiles_holdout267, finalize base-file set
extended through v266, coverage dir v261cov → v267cov, tranche
258 → 264, RS precedent lists extended through v265, the stale
v261 holdout-id reference (P949/P950) corrected to the actual
holdout ids, and the finalize blocker text updated for the
v264 probe (32 candidates, 27 GO / 5 NO-GO; 5 NO-GO Vif classes
excluded, 18 ip GO in scope, 3 ipv6 GO deferred)).
The adapted generator is diffed against gen_corpus_v261.py
(normalizing the renamed tokens) before any generation; the
only differences are the intended version/scope/profile changes
above.
Verifiers: `verify_v267_common.py`, `verify_v267_holdout.py`,
`verify_v267_rs.py` (adapted from the v261 verifiers, same token
changes; part name updated).

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson
  library → PM-only. The same absence holds for the
  modules/classes documented in v61/v65/v72/v76/v78/v80/v84/
  v86/v88/v90/v92/v93 and the 5 NO-GO classes of the v264
  probe. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **PCS_PARENT_MUST** (v235): Port-channel-subinterface ground
  stays blocked under the chain-only method, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v267

With v267 the Vif ip subtree has full IV/SR/TE/RS depth over
the v264 probe map (RS over all 18 in-scope range leaves).
What remains: the deferred Vif ipv6 subtree (3 GO classes) in
its own IV/SR/TE + RS tranches, completing Vif on the v264
probe map; then overlay and smaller remaining non-reserved
interface types, cross-family compositions, or a planned
companion-state methodology extension for the
Port-channel-subinterface ground. This tranche launches NO
training; v267 records land in later snapshots.
