# Corpus v362 plan — LANE A staging (RS, router CTS v69 ground [0 eligible] + router monitor v72 ground residue, FULL pass under the CURRENT selection rule)

Status: written 2026-12-16 BEFORE any v362 generation, lane A
parallel-lane STAGING mode: all outputs land in the staging dir
`hidden_files/continuous-gen/staging/lane-a/v362/`; nothing is
written to `yang-learn/corpus/` and no git commit/push is made —
the coordinator copies the staged files in, re-runs the overlap
checker against the full on-disk corpus, and commits in version
order. Method: pyang facts only; yangson verdicts only vs
the scoped library UNMODIFIED (RS records carry
`validation: {tool: none}` per v23–v361 RS precedent — no yangson
arbitration applies to profile rules; base ranges are pyang
facts); fresh reserved holdout generated FIRST with zero prompt
overlap vs every earlier split/holdout/benchmark and vs the
v362 RS records, gated in-generator AND by an independent fresh
checker on the staged files; independent verification per
batch, 0 errors required; drops reported honestly, never
relabeled/padded. $0 spend. NO training, NO Hugging Face
publishing, NO dashboard/coverage refresh in this tranche.

WHY THESE SUPPLIES (machine-checked 2026-12-16, derive_v362.py
+ derive_cts_out.txt + derive_monitor_out.txt +
selected_v362_cts.json + selected_v362_monitor.json in
hidden_files/v362probe/, one supply probed per process; each
derivation replicates the ground generator's classes() filter
over the pyang wide-facts cache — the wide-facts-cache fallback
of the v345/v349/v353/v357/v361 derivations, since the chain
flags are not needed under the current rule):

Supply 1 — router CTS ground (ground tranche v69, RS pass v70):
the v69 ground generator's classes() table holds exactly 31
classes — 20 range / 11 enumeration — matching the v69 plan §1
derivation (42 candidates probed, 11 NO-GO, 31 GO). The era RS
pass (v70) covered 20 distinct range paths (parsed
machine-checked from the gen_corpus_v70.py P_* path constants;
all 20 present in the v69 table). Under the CURRENT selection
rule the remaining eligible count is **0** and the remaining
excluded count is **0** — every CTS range class is already
RS-covered. The CTS eligible RS supply is therefore EXHAUSTED
under the current rule and this tranche generates NO CTS
records; it proceeds to supply 2 only (as the tranche brief
directed for a confirmed-0 derivation).

Supply 2 — router monitor ground (ground tranche v72, RS pass
v73): the v72 ground generator's classes() table holds exactly
78 classes — 68 range / 10 enumeration — matching the v72 plan
§1 derivation (81 candidates probed, 3 NO-GO, 78 GO). The era
RS pass (v73) covered 34 distinct range paths (parsed
machine-checked from the gen_corpus_v73.py P_* path constants;
all 34 present in the v72 table). Under the CURRENT selection
rule — single (non-union) ranges with width at least 6, not
previously RS-covered, with key-target and choice-case range
classes COUNTING as eligible (the v46/v48 precedent and the
v337–v361 derivations; the v72/v73-era plain-only convention
is NOT applied) — 30 of the 34 remaining range classes are
eligible and 4 are excluded (§1). Each of the 30 was
re-verified present in the cached wide facts with type
identical to the classes() table and must/when-free. (The
coordinator's inventory estimate of ~36 classes is superseded
by this machine-checked count: 68 range − 34 v73-covered − 4
rule-excluded = 30.) 30 rules x 15 questions = 450 RS records,
under the ~2,000-record single-tranche bound, so the pass is
NOT split. After this tranche the eligible RS supply of BOTH
grounds is EXHAUSTED under the current rule (CTS 20 of 20 range
classes RS-covered; monitor 34 v73 + 30 here = 64 of 68 range
classes RS-covered, the other 4 rule-ineligible; enumeration
classes keep their ground-tranche IV depth only).

Baseline (per tranche brief, verified 2026-12-16): corpus v361
complete; train 237,544 / dev 15,440 / holdouts 49,217. This is
a DEPTH tranche over leaves already evidenced in v72, so
coverage is expected to stay flat — the gain is RS depth,
reported as such (the coordinator confirms coverage at
integration; no refresh is run here).

## 1. Source paths (pyang facts, re-verified 2026-12-16)

30 range classes selected from the v72 classes() table, in
table order (the derivation's sorted-facts order is the
classes() order). All paths are under `/native/monitor`.

- `/native/monitor/event-trace/crypto/ikev2/event/size` — uint32 range 1..1000000
- `/native/monitor/event-trace/crypto/ikev2/exception/size` — uint32 range 1..1000000
- `/native/monitor/event-trace/crypto/ikev2/exception/stacktrace/depth` — uint8 range 1..16
- `/native/monitor/event-trace/crypto/ipsec/error/size` — uint32 range 1..1000000
- `/native/monitor/event-trace/crypto/ipsec/error/stacktrace/depth` — uint8 range 1..16
- `/native/monitor/event-trace/crypto/ipsec/event/stacktrace/depth` — uint8 range 1..16
- `/native/monitor/event-trace/crypto/ipsec/exception/size` — uint32 range 1..1000000
- `/native/monitor/event-trace/dmvpn/crypto-options/crypto/stacktrace/depth` — uint8 range 1..16
- `/native/monitor/event-trace/dmvpn/nhrp/error-options/error/stacktrace/depth` — uint8 range 1..16
- `/native/monitor/event-trace/dmvpn/nhrp/event-options/event/size` — uint32 range 1..1000000
- `/native/monitor/event-trace/dmvpn/nhrp/event-options/event/stacktrace/depth` — uint8 range 1..16
- `/native/monitor/event-trace/dmvpn/nhrp/exception-options/exception/size` — uint32 range 1..1000000
- `/native/monitor/event-trace/dmvpn/nhrp/exception-options/exception/stacktrace/depth` — uint8 range 1..16
- `/native/monitor/event-trace/dmvpn/tunnel-options/tunnel/stacktrace/depth` — uint8 range 1..16
- `/native/monitor/event-trace/eigrp/perf-events-options/perf-events/stacktrace/stacktrace_value` — uint8 range 1..16
- `/native/monitor/event-trace/flexvpn/crypto-options/crypto/size` — uint32 range 1..1000000
- `/native/monitor/event-trace/flexvpn/nhrp/error-options/error/size` — uint32 range 1..1000000
- `/native/monitor/event-trace/flexvpn/nhrp/error-options/error/stacktrace/depth` — uint8 range 1..16
- `/native/monitor/event-trace/flexvpn/nhrp/event-options/event/size` — uint32 range 1..1000000
- `/native/monitor/event-trace/flexvpn/nhrp/event-options/event/stacktrace/depth` — uint8 range 1..16
- `/native/monitor/event-trace/flexvpn/nhrp/exception-options/exception/size` — uint32 range 1..1000000
- `/native/monitor/event-trace/flexvpn/nhrp/exception-options/exception/stacktrace/depth` — uint8 range 1..16
- `/native/monitor/event-trace/flexvpn/tunnel-options/tunnel/stacktrace/depth` — uint8 range 1..16
- `/native/monitor/event-trace/gdoi/coop/stacktrace/depth` — uint8 range 1..16
- `/native/monitor/event-trace/gdoi/infra/stacktrace/depth` — uint8 range 1..16
- `/native/monitor/event-trace/gdoi/registration/stacktrace/depth` — uint8 range 1..16
- `/native/monitor/event-trace/gdoi/rekey/stacktrace/depth` — uint8 range 1..16
- `/native/monitor/event-trace/isis/mfi-trace/mfi/size` — uint32 range 1..1000000
- `/native/monitor/session/type/erspan-source/filter/vlan/vlan1` — uint16 range 1..4094
- `/native/monitor/session/type/local/filter/vlan/vlan1` — uint16 range 1..4094

Excluded (4):

- `/native/monitor/session/destination/remote/vlan` — uint16 range 2..1001 | 1006..4094 — multi-range/union
- `/native/monitor/session/source/remote/vlan` — uint16 range 1..1001 | 1006..4094 — multi-range/union
- `/native/monitor/session/type/erspan-destination/destination/vlan` — uint16 range 1..1001 | 1006..4094 — multi-range/union
- `/native/monitor/session/type/erspan-source/header-type` — uint8 range 2..3 — width<6

CTS supply: 0 eligible, 0 excluded-remaining (all 20 range
classes already RS-covered by v70; see WHY above).

Predicate vocabulary (v271 style): cap, floor, multiple,
exactly. Rule design (fixed BEFORE generation, deterministic):
predicate type rotates cap -> floor -> multiple -> exactly by
class index in table order; cap threshold = lo +
max(1, 3*span/5), floor threshold = lo + max(1, 2*span/5),
multiple = first multiplier of [1000, 500, 100, 50, 25, 10, 5,
4, 3, 2] with >=3 multiples and >=3 non-multiples in range
(fallback to cap when none qualifies — count disclosed in the
build log), exactly target = lo + span/2; the 15 question
values per rule follow the fixed in-range patterns emitted
into gen_corpus_v362.py (threshold, threshold-1, threshold+1,
bounds, quartiles and midpoints; multiples/non-multiples
spread for multiple rules, enumerated as explicit in-range
lists per the v361 arithmetic). Every tested value lies inside
the leaf's base schema range — the profile is always the
stricter constraint. No pair rules in this tranche (the v271
precedent). Every profile targets DISTINCT leaves within
itself (the v23 guard).

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (highest on disk =
P1844, per the tranche brief). v362 train = **P1845–P1852**
(8 profiles: 7 profiles of 4 rules + 1 profile of 2 rules =
30 rules, in §1 table order — the last profile is short
because the supply is 30, not padded); v362 holdout =
**P1853/P1854** (reserved — never in any train/dev record; the
generator asserts this). Shape follows the supply (the v341
final-pass precedent): no leaf is reused to pad the tranche
and no ineligible leaf is admitted to fill it.

Holdout profiles (2 x 4 rules x 15 = 120 total; generated
FIRST; every rule re-predicates one of the first 8 train
leaves (§1 items 1–8) with the NEXT predicate type in the
rotation from its train rule, a different threshold and
different question values — the v23 precedent — so holdout
prompts are disjoint from train prompts by construction as
well as by the zero-overlap gate).

## 3. Batch order

0. This plan (written before generating).
1. **Holdout-v362** — RS from P1853/P1854 only, split
   `held_out_v362`, zero prompt overlap against every v1–v361
   file, gated in-generator.
2. **RS monitor v72 residue** — profiles P1845–P1852
   (part `rs_monitor_residue`), prompt-deduped against ALL
   prior files + holdout-v362.
3. **Finalize (staging)** — additions assembly into the staging
   dir, manifest_v362_addendum.json, BUILD_V362_LOG.md
   completion. NO corpus write, NO git commit/push, NO
   coverage refresh.

Split quota: the v318/v341 precedent sets the RS split quota
to the rule count (30 rules -> quota 30), so the realized
split is expected to be about train 420 / dev 30
(scenario groups are 5-question blocks; the first groups in
hash order fill the dev quota).

Generator: `gen_corpus_v362.py` in hidden_files/v362probe/
(adapted from the v345 generator template — same RS method —
with output paths redirected to the staging dir,
version/profile/part tokens updated, the 30 residue paths
and fixed rule specs of §1/§2 baked in as explicit literals,
split quota 30, and finalize rewritten to stage the
additions + manifest without corpus writes or coverage runs).
Verifiers: `verify_v362_common.py`, `verify_v362_rs.py`,
`verify_v362_holdout.py` in hidden_files/v362probe/
(adapted from the v345 verifiers, re-pointed at the staged
files; the RS verifier's profile set is {P1845..P1852} and
the holdout verifier's is {P1853, P1854}).

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson
  library -> PM-only. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **PCS_PARENT_MUST**: remains in force for
  L2LISP-subinterface and MFR-subinterface — never touched.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).
