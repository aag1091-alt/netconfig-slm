# Corpus v357 plan — LANE D staging (RS, flow rest-of-tree v59 ground residue, FULL pass under the CURRENT selection rule)

Status: written 2026-12-16 BEFORE any v357 generation, lane D
parallel-lane STAGING mode: all outputs land in the staging dir
`hidden_files/continuous-gen/staging/lane-d/v357/`; nothing is
written to `yang-learn/corpus/` and no git commit/push is made —
the coordinator copies the staged files in, re-runs the overlap
checker against the full on-disk corpus, and commits in version
order. Method: pyang facts only; yangson 1.7.9 verdicts only vs
the scoped library UNMODIFIED (RS records carry
`validation: {tool: none}` per v23–v353 RS precedent — no yangson
arbitration applies to profile rules; base ranges are pyang
facts); fresh reserved holdout generated FIRST with zero prompt
overlap vs every earlier split/holdout/benchmark and vs the
v357 RS records, gated in-generator AND by an independent fresh
checker on the staged files; independent verification per
batch, 0 errors required; drops reported honestly, never
relabeled/padded. $0 spend. NO training, NO Hugging Face
publishing, NO dashboard/coverage refresh in this tranche.

WHY THIS SUPPLY (machine-checked 2026-12-16, derive_v357.py +
derive_out.txt + selected_v357.json in hidden_files/v357probe/,
one supply probed per process; the derivation replicates the
gen_corpus_v59.classes() filter over the pyang wide-facts cache
— the wide-facts-cache fallback of the v345/v349/v353
derivations, since the chain flags are not needed under the
current rule): the v59 ground generator's classes() table holds
exactly 158 classes — 147 range / 11 enumeration — matching the
v59 plan §1 derivation (158 candidates, NO_GO empty). The era
RS pass (v60) covered 34 distinct range paths (parsed
machine-checked from the gen_corpus_v60.py P_* path constants;
all 34 present in the v59 table). Under the CURRENT selection
rule — single (non-union) ranges with width at least 6, not
previously RS-covered, with key-target and choice-case range
classes COUNTING as eligible (the v46/v48 precedent and the
v337–v353 derivations; the v59-era plain-only convention is NOT
applied) — all 113 remaining range classes are eligible and 0
are excluded. Each of the 113 was re-verified present in the
cached wide facts with type identical to the classes() table
and must/when-free. 113 rules x 15 questions = 1,695 RS
records, under the ~2,000-record single-tranche bound, so the
pass is NOT split. After this tranche the eligible RS supply
of the v59 flow rest-of-tree ground is EXHAUSTED under the
current rule (34 v60 + 113 here = 147 of 147 range classes
RS-covered; the 11 enumeration classes keep their v59 IV
depth only).

Baseline (verified 2026-12-16): corpus v353 complete; train
229,484 / dev 14,845 / holdouts 48,257; coverage 75,194 raw /
39,780 normalized (97.6%). This is a DEPTH tranche over leaves
already evidenced in v59, so coverage is expected to stay
flat — the gain is RS depth, reported as such (the coordinator
confirms coverage at integration; no refresh is run here).

## 1. Source paths (pyang facts, re-verified 2026-12-16)

113 range classes selected from the v59 classes() table, in
table order (the derivation's sorted-facts order is the
classes() order). All paths are under `/native/flow`.

- `/native/flow/exporter/match/counter/packets/long/gt` — uint32 range 0..4294967295
- `/native/flow/exporter/option/application-attributes/export-spread` — uint32 range 1..86400
- `/native/flow/exporter/option/application-table/export-spread` — uint32 range 1..86400
- `/native/flow/exporter/option/bfd-metrics-table/export-spread` — uint32 range 1..86400
- `/native/flow/exporter/option/bfd-metrics-table/timeout` — uint32 range 1..86400
- `/native/flow/exporter/option/c3pl-class-table/export-spread` — uint32 range 1..86400
- `/native/flow/exporter/option/c3pl-class-table/timeout` — uint32 range 1..86400
- `/native/flow/exporter/option/c3pl-policy-table/export-spread` — uint32 range 1..86400
- `/native/flow/exporter/option/c3pl-policy-table/timeout` — uint32 range 1..86400
- `/native/flow/exporter/option/cts-sgt-table/export-spread` — uint32 range 1..86400
- `/native/flow/exporter/option/cts-sgt-table/timeout` — uint32 range 1..86400
- `/native/flow/exporter/option/drop-cause-table/export-spread` — uint32 range 1..86400
- `/native/flow/exporter/option/drop-cause-table/timeout` — uint32 range 1..86400
- `/native/flow/exporter/option/eve-policy-table/export-spread` — uint32 range 1..86400
- `/native/flow/exporter/option/eve-policy-table/timeout` — uint32 range 1..86400
- `/native/flow/exporter/option/eve-process-table/export-spread` — uint32 range 1..86400
- `/native/flow/exporter/option/eve-process-table/timeout` — uint32 range 1..86400
- `/native/flow/exporter/option/exporter-stats/timeout` — uint32 range 1..86400
- `/native/flow/exporter/option/fw-action-table/export-spread` — uint32 range 1..86400
- `/native/flow/exporter/option/fw-action-table/timeout` — uint32 range 1..86400
- `/native/flow/exporter/option/fw-drop-reason-table/export-spread` — uint32 range 1..86400
- `/native/flow/exporter/option/fw-drop-reason-table/timeout` — uint32 range 1..86400
- `/native/flow/exporter/option/fw-end-flow-reason-table/export-spread` — uint32 range 1..86400
- `/native/flow/exporter/option/fw-end-flow-reason-table/timeout` — uint32 range 1..86400
- `/native/flow/exporter/option/fw-proto-table/export-spread` — uint32 range 1..86400
- `/native/flow/exporter/option/fw-proto-table/timeout` — uint32 range 1..86400
- `/native/flow/exporter/option/fw-zone-pair-table/export-spread` — uint32 range 1..86400
- `/native/flow/exporter/option/fw-zone-pair-table/timeout` — uint32 range 1..86400
- `/native/flow/exporter/option/fw-zone-table/export-spread` — uint32 range 1..86400
- `/native/flow/exporter/option/fw-zone-table/timeout` — uint32 range 1..86400
- `/native/flow/exporter/option/metadata-version-table/export-spread` — uint32 range 1..86400
- `/native/flow/exporter/option/metadata-version-table/timeout` — uint32 range 1..86400
- `/native/flow/exporter/option/multi-tenant-vpn-table/export-spread` — uint32 range 1..86400
- `/native/flow/exporter/option/multi-tenant-vpn-table/timeout` — uint32 range 1..86400
- `/native/flow/exporter/option/sampler-table/timeout` — uint32 range 1..86400
- `/native/flow/exporter/option/sdvt-drop-reason-table/export-spread` — uint32 range 1..86400
- `/native/flow/exporter/option/sdvt-drop-reason-table/timeout` — uint32 range 1..86400
- `/native/flow/exporter/option/ssid-table/export-spread` — uint32 range 1..86400
- `/native/flow/exporter/option/ssid-table/timeout` — uint32 range 1..86400
- `/native/flow/exporter/option/sub-application-table/export-spread` — uint32 range 1..86400
- `/native/flow/exporter/option/sub-application-table/timeout` — uint32 range 1..86400
- `/native/flow/exporter/option/tunnel-tloc-table/export-spread` — uint32 range 1..86400
- `/native/flow/exporter/option/tunnel-tloc-table/timeout` — uint32 range 1..86400
- `/native/flow/exporter/option/utd-action-table/export-spread` — uint32 range 1..86400
- `/native/flow/exporter/option/utd-action-table/timeout` — uint32 range 1..86400
- `/native/flow/exporter/option/utd-amp-action-table/export-spread` — uint32 range 1..86400
- `/native/flow/exporter/option/utd-amp-action-table/timeout` — uint32 range 1..86400
- `/native/flow/exporter/option/utd-category-table/export-spread` — uint32 range 1..86400
- `/native/flow/exporter/option/utd-category-table/timeout` — uint32 range 1..86400
- `/native/flow/exporter/option/utd-disposition-table/export-spread` — uint32 range 1..86400
- `/native/flow/exporter/option/utd-disposition-table/timeout` — uint32 range 1..86400
- `/native/flow/exporter/option/utd-drop-reason-table/export-spread` — uint32 range 1..86400
- `/native/flow/exporter/option/utd-drop-reason-table/timeout` — uint32 range 1..86400
- `/native/flow/exporter/option/utd-file-type-table/export-spread` — uint32 range 1..86400
- `/native/flow/exporter/option/utd-file-type-table/timeout` — uint32 range 1..86400
- `/native/flow/exporter/option/utd-filename-table/export-spread` — uint32 range 1..86400
- `/native/flow/exporter/option/utd-filename-table/timeout` — uint32 range 1..86400
- `/native/flow/exporter/option/utd-ips-action-table/export-spread` — uint32 range 1..86400
- `/native/flow/exporter/option/utd-ips-action-table/timeout` — uint32 range 1..86400
- `/native/flow/exporter/option/utd-malware-table/export-spread` — uint32 range 1..86400
- `/native/flow/exporter/option/utd-malware-table/timeout` — uint32 range 1..86400
- `/native/flow/exporter/option/utd-policy-table/export-spread` — uint32 range 1..86400
- `/native/flow/exporter/option/utd-policy-table/timeout` — uint32 range 1..86400
- `/native/flow/exporter/option/utd-url-table/export-spread` — uint32 range 1..86400
- `/native/flow/exporter/option/utd-url-table/timeout` — uint32 range 1..86400
- `/native/flow/exporter/option/utd-urlf-action-table/export-spread` — uint32 range 1..86400
- `/native/flow/exporter/option/utd-urlf-action-table/timeout` — uint32 range 1..86400
- `/native/flow/exporter/option/utd-urlf-reason-table/export-spread` — uint32 range 1..86400
- `/native/flow/exporter/option/utd-urlf-reason-table/timeout` — uint32 range 1..86400
- `/native/flow/exporter/option/vrf-attributes/export-spread` — uint32 range 1..86400
- `/native/flow/exporter/option/vrf-attributes/timeout` — uint32 range 1..86400
- `/native/flow/exporter/option/vrf-table/export-spread` — uint32 range 1..86400
- `/native/flow/exporter/source/CEM-ACR` — uint8 range 0..255
- `/native/flow/exporter/source/Loopback` — uint32 range 0..2147483647
- `/native/flow/exporter/source/MFR` — uint32 range 0..2147483647
- `/native/flow/file-export/default/source/CEM-ACR` — uint8 range 0..255
- `/native/flow/file-export/default/source/Loopback` — uint32 range 0..2147483647
- `/native/flow/file-export/default/source/MFR` — uint32 range 0..2147483647
- `/native/flow/record/collect/ipv4/section/payload/size` — uint16 range 1..1200
- `/native/flow/record/collect/ipv6/section/payload/size` — uint16 range 1..1200
- `/native/flow/record/collect/ipv6/source/prefix/minimum-mask` — uint8 range 1..128
- `/native/flow/record/default/collect/ipv4/destination/mask/minimum-mask` — uint8 range 1..32
- `/native/flow/record/default/collect/ipv4/destination/prefix/minimum-mask` — uint8 range 1..32
- `/native/flow/record/default/collect/ipv4/section/header/size` — uint16 range 1..1200
- `/native/flow/record/default/collect/ipv4/section/payload/size` — uint16 range 1..1200
- `/native/flow/record/default/collect/ipv4/source/mask/minimum-mask` — uint8 range 1..32
- `/native/flow/record/default/collect/ipv4/source/prefix/minimum-mask` — uint8 range 1..32
- `/native/flow/record/default/collect/ipv6/destination/mask/minimum-mask` — uint8 range 1..128
- `/native/flow/record/default/collect/ipv6/destination/prefix/minimum-mask` — uint8 range 1..128
- `/native/flow/record/default/collect/ipv6/section/header/size` — uint16 range 1..1200
- `/native/flow/record/default/collect/ipv6/section/payload/size` — uint16 range 1..1200
- `/native/flow/record/default/collect/ipv6/source/mask/minimum-mask` — uint8 range 1..128
- `/native/flow/record/default/collect/ipv6/source/prefix/minimum-mask` — uint8 range 1..128
- `/native/flow/record/default/match/ipv4/destination/mask/minimum-mask` — uint8 range 1..32
- `/native/flow/record/default/match/ipv4/destination/prefix/minimum-mask` — uint8 range 1..32
- `/native/flow/record/default/match/ipv4/section/header/size` — uint16 range 1..1200
- `/native/flow/record/default/match/ipv4/section/payload/size` — uint16 range 1..1200
- `/native/flow/record/default/match/ipv4/source/mask/minimum-mask` — uint8 range 1..32
- `/native/flow/record/default/match/ipv6/destination/mask/minimum-mask` — uint8 range 1..128
- `/native/flow/record/default/match/ipv6/destination/prefix/minimum-mask` — uint8 range 1..128
- `/native/flow/record/default/match/ipv6/section/header/size` — uint16 range 1..1200
- `/native/flow/record/default/match/ipv6/section/payload/size` — uint16 range 1..1200
- `/native/flow/record/default/match/ipv6/source/mask/minimum-mask` — uint8 range 1..128
- `/native/flow/record/default/match/ipv6/source/prefix/minimum-mask` — uint8 range 1..128
- `/native/flow/record/match/ipv4/destination/mask/minimum-mask` — uint8 range 1..32
- `/native/flow/record/match/ipv4/destination/prefix/minimum-mask` — uint8 range 1..32
- `/native/flow/record/match/ipv4/section/header/size` — uint16 range 1..1200
- `/native/flow/record/match/ipv4/source/mask/minimum-mask` — uint8 range 1..32
- `/native/flow/record/match/ipv4/source/prefix/minimum-mask` — uint8 range 1..32
- `/native/flow/record/match/ipv6/destination/mask/minimum-mask` — uint8 range 1..128
- `/native/flow/record/match/ipv6/destination/prefix/minimum-mask` — uint8 range 1..128
- `/native/flow/record/match/ipv6/section/header/size` — uint16 range 1..1200
- `/native/flow/record/match/ipv6/source/prefix/minimum-mask` — uint8 range 1..128

Excluded (0): none — every remaining range class is a single
non-union range with width >= 6.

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
into gen_corpus_v357.py (threshold, threshold-1, threshold+1,
bounds, quartiles and midpoints; multiples/non-multiples
spread for multiple rules). Every tested value lies inside
the leaf's base schema range — the profile is always the
stricter constraint. No pair rules in this tranche (the v271
precedent). Every profile targets DISTINCT leaves within
itself (the v23 guard).

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (highest committed
on disk = P1680). v357 train = **P1756–P1784** (29 profiles:
28 profiles of 4 rules + 1 profile of 1 rule = 113 rules, in
§1 table order); v357 holdout = **P1785/P1786** (reserved —
never in any train/dev record; the generator asserts this).
Shape follows the supply (the v341 final-pass precedent): no
leaf is reused to pad the tranche and no ineligible leaf is
admitted to fill it.

Holdout profiles (2 x 4 rules x 15 = 120 total; generated
FIRST; every rule re-predicates one of the first 8 train
leaves (§1 items 1–8) with the NEXT predicate type in the
rotation from its train rule, a different threshold and
different question values — the v23 precedent — so holdout
prompts are disjoint from train prompts by construction as
well as by the zero-overlap gate).

## 3. Batch order

0. This plan (written before generating).
1. **Holdout-v357** — RS from P1785/P1786 only, split
   `held_out_v357`, zero prompt overlap against every v1–v353
   file, gated in-generator.
2. **RS flow v59 residue** — profiles P1756–P1784 (part
   `rs_flow_residue`), prompt-deduped against ALL prior files
   + holdout-v357.
3. **Finalize (staging)** — additions assembly into the staging
   dir, manifest_v357_addendum.json, BUILD_V357_LOG.md
   completion. NO corpus write, NO git commit/push, NO
   coverage refresh.

Split quota: the v318/v341 precedent sets the RS split quota
to the rule count (113 rules -> quota 113), so the realized
split is expected to be about train 1,582 / dev 113
(scenario groups are 5-question blocks; the first groups in
hash order fill the dev quota).

Generator: `gen_corpus_v357.py` in hidden_files/v357probe/
(adapted from the v345 generator template — same RS method —
with output paths redirected to the staging dir,
version/profile/part tokens updated, the 113 residue paths
and fixed rule specs of §1/§2 baked in as explicit literals,
split quota 113, and finalize rewritten to stage the
additions + manifest without corpus writes or coverage runs).
Verifiers: `verify_v357_common.py`, `verify_v357_rs.py`,
`verify_v357_holdout.py` in hidden_files/v357probe/
(adapted from the v345 verifiers, re-pointed at the staged
files; the RS verifier's profile set is {P1756..P1784} and
the holdout verifier's is {P1785, P1786}).

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson
  library -> PM-only. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **PCS_PARENT_MUST**: remains in force for
  L2LISP-subinterface and MFR-subinterface — never touched.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).
