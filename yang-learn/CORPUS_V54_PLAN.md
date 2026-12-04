# Corpus v54 plan — DEPTH tranche 52 (RS, LISP unprobed-ground profiles)

Status: written 2026-12-03 BEFORE any v54 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v53 supplied IV/SR/TE depth over
the 181 unprobed LISP candidates and explicitly deferred RS to this
tranche (the v45→v46 pattern). This tranche supplies that RS:
hand-authored deployment profiles embedded in the prompt, each rule
a simple declarative predicate over one (or two) v53-ground LISP
leaves, 15 questions per rule, verdicts computed by the predicate in
the generator and re-evaluated independently by fresh checker code
that parses the rule text and the tested value(s) back out of the
prompt. RS records carry `validation: {tool: none}` — no yangson
arbitration applies to profile rules
(v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44/v46/v48/v50
precedent); the base schema facts (ranges) come from pyang only, via
`gen_corpus_v4.wide_facts`, and every rule's source path is a real
constrained fact in that supply (re-verified 2026-12-03, §1 — all
32 chosen paths present, ranges identical to the v53 §1
yangson-probed values, every class must/when-free). Design guard
from v23: no profile reuses the same leaf (source path) in two of
its rules; every profile targets at least four DISTINCT leaves (a
pair rule targets two distinct leaves and counts both). No Codex
gate. Corpus v1–v53 files are FROZEN. All v54 work lands as new
files: `gen_corpus_v54.py`, `corpus/parts_v54/`,
`corpus/train_v54_additions.jsonl`,
`corpus/dev_v54_additions.jsonl`, `corpus/holdout_v54.jsonl`,
`corpus/BUILD_V54_LOG.md`, `corpus/manifest_v54_addendum.json`,
`verify_v54_rs.py`, `verify_v54_holdout.py`,
`verify_v54_common.py`.

Baseline (verified 2026-12-03 by line count): corpus total
**89,648 train**, dev (incl. base) 4,024, holdouts total 6,397.
Coverage after v53 (strict, v3_coverage.py): **75,034 raw /
39,698 normalized** of 154,052 / 68,248 eligible (goal 77,026 raw
= 50%; 75,034 = 97.4% of the goal). This is a DEPTH tranche over
leaves already evidenced in v53, so coverage is expected to stay
flat — the gain is RS depth, reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-03)

All 32 chosen v53 §1 range classes were re-checked in the wide
pyang supply (`gen_corpus_v4.wide_facts`, repo `.venv`): every
path present, type/range identical to the v53 §1 yangson-probed
values, `must=[]` / `when=[]` on every leaf. All 32 are "plain"
classes in the v53 §1 classification (IV + SR/TE eligible there);
the remaining 125 v53 range classes (key-target / choice-case /
further plain duplicates of the same leaf families) keep their
v53 IV/SR/TE depth only — RS targets are a representative,
noun-distinct subset, as in every prior RS tranche, never padded
to exhaust the supply.

- `/native/router/lisp/default/instance-container/instance-list/default/service/ipv6/default/route-import/map-cache/maximum-prefix/number` uint32 1..4294967295
- `/native/router/lisp/instance-container/instance-list/service/ipv6/route-import/database/maximum-prefix/number` uint32 1..4294967295
- `/native/router/lisp/instance-container/instance-list/map-server/site-registration/warning-threshold` uint8 1..100
- `/native/router/lisp/instance-container/instance-list/other-xtr-probe/period` uint16 5..900
- `/native/router/lisp/instance-container/instance-list/service/ethernet/eid-table/vlan` uint16 1..4094
- `/native/router/lisp/instance-container/instance-list/service/ethernet/registration-history/limit` uint32 0..1000000
- `/native/router/lisp/instance-container/instance-list/service/ethernet/site-registration/limit` uint32 1..4294967295
- `/native/router/lisp/instance-container/instance-list/service/ethernet/site-registration/warning-threshold` uint8 1..100
- `/native/router/lisp/instance-container/instance-list/service/ipv4/alt/summary-route/route-tag` uint32 0..4294967295
- `/native/router/lisp/instance-container/instance-list/service/ipv4/registration-history/limit` uint32 0..1000000
- `/native/router/lisp/instance-container/instance-list/service/ipv6/site-registration/limit` uint32 1..4294967295
- `/native/router/lisp/instance-container/instance-list/service/ipv6/site-registration/warning-threshold` uint8 1..100
- `/native/router/lisp/locator-set/IPv4-interface/priority-and-weight/weight` uint8 0..100
- `/native/router/lisp/locator-set/IPv6-interface/priority-and-weight/weight` uint8 0..100
- `/native/router/lisp/remote-locator-set/ipv4-address/instance-id` uint32 0..16777214
- `/native/router/lisp/remote-locator-set/ipv6-address/weight` uint8 0..100
- `/native/router/lisp/service/ethernet/itr/nmr-ttl` uint16 1..900
- `/native/router/lisp/service/ethernet/solicit-map-request/max-per-entry` uint8 1..100
- `/native/router/lisp/service/ethernet/solicit-map-request/suppression-time` uint16 1..600
- `/native/router/lisp/service/ipv6/map-cache-persistent/interval` uint16 1..1440
- `/native/router/lisp/service/ipv4/distance/away` uint8 1..255
- `/native/router/lisp/service/ipv6/distance/alt` uint8 1..255
- `/native/router/lisp/service/ipv6/map-cache-limit/max-map-cache-entries` uint32 0..100000
- `/native/router/lisp/extranet/eid-record-provider/distance/extranet-policy` uint32 1..255
- `/native/router/lisp/site/eid-prefix/instance-id-cfg/route-tag-options/route-tag` uint32 0..4294967295
- `/native/router/lisp/service/ipv6/registration-history/limit` uint32 0..1000000
- `/native/router/lisp/service/ipv4/distance/dyn-eid` uint8 1..255
- `/native/router/lisp/service/ipv4/distance/publications` uint8 1..255
- `/native/router/lisp/service/ipv6/distance/destinations-summary` uint8 1..255
- `/native/router/lisp/service/ipv6/solicit-map-request/suppression-time` uint16 1..600
- `/native/router/lisp/extranet/eid-record-subscriber/service-insertion/service-id` uint16 1..8
- `/native/router/lisp/service/ethernet/database-mapping/limit/warning-threshold` uint8 1..100

Predicate vocabulary (v38/v40/v42/v44/v46 style): cap, floor,
multiple, exactly, and one pair comparison per profile at most
("X must be below Y", both values in the question; pair nouns
carry no standalone digits). Every tested value lies inside the
leaf's base schema range — the profile is always the stricter
constraint. Holdout thresholds and question values are disjoint
from the train profiles' by construction (per leaf, §2).

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (…P141/P142 v50
holdout; v51–v53 authored no RS profiles). v54 train =
**P143–P148**; v54 holdout = **P149/P150** (reserved — never in
any train/dev record; the generator asserts this). Train
profiles (4 rules × 15 = 60 each, 360 total):

- **P143 lisp unprobed import standard**: (1) default
  route-import map-cache maximum-prefix number cap 500000;
  (2) route-import database maximum-prefix number floor 10000;
  (3) instance map-server site-registration warning-threshold
  floor 25; (4) other-xtr-probe period cap 600.
- **P144 lisp unprobed ethernet standard**: (1) instance
  ethernet eid-table vlan cap 2000; (2) instance ethernet
  registration-history limit floor 5000; (3) instance ethernet
  site-registration limit cap 1000000; (4) instance ethernet
  site-registration warning-threshold floor 10.
- **P145 lisp unprobed instance service standard**: (1)
  instance ipv4 alt summary-route route-tag cap 100000;
  (2) instance ipv4 registration-history limit multiple of 5000;
  (3) instance ipv6 site-registration limit floor 2000;
  (4) instance ipv6 site-registration warning-threshold cap 90.
- **P146 lisp unprobed locator standard**: (1) locator-set
  IPv4-interface weight cap 80; (2) locator-set IPv6-interface
  weight floor 20; (3) remote-locator-set ipv4-address
  instance-id cap 1000000; (4) remote-locator-set ipv6-address
  weight floor 5.
- **P147 lisp unprobed service standard**: (1) service
  ethernet itr nmr-ttl floor 60; (2) service ethernet
  solicit-map-request max-per-entry cap 50; (3) service ethernet
  solicit-map-request suppression-time multiple of 60;
  (4) service ipv6 map-cache-persistent interval floor 100.
- **P148 lisp unprobed relation standard**: (1) pair — service
  ipv4 distance away must be below service ipv6 distance alt;
  (2) service ipv6 map-cache-limit max-map-cache-entries cap
  50000; (3) extranet-policy floor 10; (4) site eid-prefix
  route-tag exactly 777.

Holdout profiles (4 rules × 15 = 60 each, 120 total; thresholds
and question values disjoint from the train profiles' per leaf):

- **P149 lisp unprobed reserved standard**: (1) default
  route-import map-cache maximum-prefix number floor 2000
  (holdout values only); (2) service ethernet database-mapping
  warning-threshold floor 30; (3) service ipv6
  registration-history limit cap 500000; (4) service ipv4
  distance dyn-eid floor 100.
- **P150 lisp unprobed holdout relation standard**: (1) pair —
  service ipv4 distance publications must be below service ipv6
  distance destinations-summary (holdout pairs only);
  (2) service ipv6 solicit-map-request suppression-time floor
  45; (3) locator-set IPv4-interface weight floor 33 (holdout
  values only); (4) service-insertion service-id exactly 3.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v54** — RS P149/P150 only, split `held_out_v54`,
   zero prompt overlap against every v1–v53 file, gated
   in-generator.
2. **RS LISP unprobed** — P143–P148, prompt-deduped against
   ALL prior files + holdout-v54, splits by the v4 group-ordered
   quota (quota 24: 360 records → train 335 / dev 25 expected).
3. **Finalize** — additions assembly, manifest_v54_addendum with
   strict coverage before/after, BUILD_V54_LOG completion, git
   freeze check on v1–v53 files.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V54_LOG.md entry → commit,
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

## 5. After v54

With v54 the LISP unprobed ground has full IV/SR/TE/RS depth on
the v53 probe map and the LISP tree is mined out on the current
probe maps (v24/v25 + v45/v46 + v53/v54). Remaining frontiers:
cross-family compositions, or new arbitrable ground (fresh
probes into un-probed subtrees of other families). Training
stays held until Avinash says run it; the future run's base
model is NOT Qwen (US model, "Thinking Systems Inkling 2 Mini",
name as he stated it).
