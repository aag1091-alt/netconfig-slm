# Corpus v360 plan — LANE C staging (RS, router mpls v65 ground residue, FULL pass under the CURRENT selection rule)

Status: written 2026-12-16 BEFORE any v360 generation, lane C
parallel-lane STAGING mode: all outputs land in the staging dir
`hidden_files/continuous-gen/staging/lane-c/v360/`; nothing is
written to `yang-learn/corpus/` and no git commit/push is made —
the coordinator copies the staged files in, re-runs the overlap
checker against the full on-disk corpus, and commits in version
order. Method: pyang facts only; yangson verdicts only vs
the scoped library UNMODIFIED (RS records carry
`validation: {tool: none}` per v23–v357 RS precedent — no yangson
arbitration applies to profile rules; base ranges are pyang
facts); fresh reserved holdout generated FIRST with zero prompt
overlap vs every earlier split/holdout/benchmark and vs the
v360 RS records, gated in-generator AND by an independent fresh
checker on the staged files; independent verification per
batch, 0 errors required; drops reported honestly, never
relabeled/padded. $0 spend. NO training, NO Hugging Face
publishing, NO dashboard/coverage refresh in this tranche.

WHY THIS SUPPLY (machine-checked 2026-12-16, derive_v360.py +
derive_out.txt + selected_v360.json in hidden_files/v360probe/,
one supply probed per process; the derivation replicates the
gen_corpus_v65.classes() filter over the pyang wide-facts cache
— the wide-facts-cache fallback of the v345/v349/v353/v357
derivations, since the chain flags are not needed under the
current rule): the v65 ground generator's classes() table holds
exactly 106 classes — 93 range / 13 enumeration — matching the
v65 plan §1 derivation (106 GO of 114 probed, NO_GO 10 parsed
from gen_corpus_v65.py). The era RS pass (v66) covered 34
distinct range paths (parsed machine-checked from the
gen_corpus_v66.py P_* path constants, train and holdout
profiles; all 34 present in the v65 table). Under the CURRENT
selection rule — single (non-union) ranges with width at least
6, not previously RS-covered, with key-target and choice-case
range classes COUNTING as eligible (the v46/v48 precedent and
the v337–v357 derivations; the v65-era plain-only convention
is NOT applied) — 58 of the 59 remaining range classes are
eligible and 1 is excluded (width < 6, §1). Each of the 58 was
re-verified present in the cached wide facts with type
identical to the classes() table and must/when-free. 58 rules
x 15 questions = 870 RS records, under the ~2,000-record
single-tranche bound, so the pass is NOT split. After this
tranche the eligible RS supply of the v65 mpls ground is
EXHAUSTED under the current rule (34 v66 + 58 here = 92 of 93
range classes RS-covered; the 1 width-excluded range class and
the 13 enumeration classes keep their v65 IV/SR/TE depth only).

Baseline (verified 2026-12-16): corpus v357 complete; train
234,869 / dev 15,235 / holdouts 48,737; coverage 75,194 raw /
39,780 normalized (97.6%). This is a DEPTH tranche over leaves
already evidenced in v65, so coverage is expected to stay
flat — the gain is RS depth, reported as such (the coordinator
confirms coverage at integration; no refresh is run here).

## 1. Source paths (pyang facts, re-verified 2026-12-16)

58 range classes selected from the v65 classes() table, in
table order (the derivation's sorted-facts order is the
classes() order). All paths are under `/native/mpls`.

- `/native/mpls/label/range/static/min` — uint32 range 16..1048575
- `/native/mpls/ldp/enable2/advertise-labels/vrf/vrf/interface/CEM-ACR` — uint8 range 0..255
- `/native/mpls/ldp/enable2/advertise-labels/vrf/vrf/interface/Loopback` — uint32 range 0..2147483647
- `/native/mpls/ldp/enable2/advertise-labels/vrf/vrf/interface/MFR` — uint32 range 0..2147483647
- `/native/mpls/ldp/enable2/backoff/initial` — uint32 range 5..2147483
- `/native/mpls/ldp/enable2/igp/sync/holddown` — uint32 range 1..2147483647
- `/native/mpls/ldp/enable2/logging/password/configuration/rate-limit` — uint8 range 1..60
- `/native/mpls/ldp/enable2/logging/password/rollover/rate-limit` — uint8 range 1..60
- `/native/mpls/ldp/enable2/maxhops` — uint8 range 0..255
- `/native/mpls/ldp/enable2/password/fallback/encryption-type` — uint8 range 0..7
- `/native/mpls/ldp/enable2/password/option/seq-num/for/LINE/encryption-type` — uint8 range 0..7
- `/native/mpls/ldp/enable2/password/option/seq-num/seq-num` — uint16 range 1..32767
- `/native/mpls/ldp/enable2/password/rollover/duration` — uint16 range 1..65535
- `/native/mpls/ldp/enable2/router-id/interface/CEM-ACR` — uint8 range 0..255
- `/native/mpls/ldp/enable2/router-id/interface/Loopback` — uint32 range 0..2147483647
- `/native/mpls/ldp/enable2/router-id/interface/MFR` — uint32 range 0..2147483647
- `/native/mpls/ldp/enable2/router-id/vrf/interface/CEM-ACR` — uint8 range 0..255
- `/native/mpls/ldp/enable2/router-id/vrf/interface/Loopback` — uint32 range 0..2147483647
- `/native/mpls/ldp/enable2/router-id/vrf/interface/MFR` — uint32 range 0..2147483647
- `/native/mpls/ldp/enable2/vrf/vrf/password/fallback/encryption-type` — uint8 range 0..7
- `/native/mpls/ldp/enable2/vrf/vrf/password/option/seq-num/for/LINE/encryption-type` — uint8 range 0..7
- `/native/mpls/ldp/enable2/vrf/vrf/password/option/seq-num/seq-num` — uint16 range 1..32767
- `/native/mpls/ldp/enable2/vrf/vrf/password/rollover/duration` — uint16 range 1..65535
- `/native/mpls/ldp/session/protection/duration/holdup-time` — uint32 range 30..2147483
- `/native/mpls/ldp/session/protection/for/duration/holdup-time` — uint32 range 30..2147483
- `/native/mpls/ldp/session/protection/vrf/vrf/duration/holdup-time` — uint32 range 30..2147483
- `/native/mpls/ldp/session/protection/vrf/vrf/for/duration/holdup-time` — uint32 range 30..2147483
- `/native/mpls/oam/echo/jitter` — uint32 range 1..2147483647
- `/native/mpls/prefix-map/access-list` — uint8 range 1..255
- `/native/mpls/prefix-map/cos-map` — uint8 range 1..255
- `/native/mpls/prefix-map/nr` — uint8 range 1..255
- `/native/mpls/traffic-eng/auto-tunnel/backup/config/unnumbered-interface/CEM-ACR` — uint8 range 0..255
- `/native/mpls/traffic-eng/auto-tunnel/backup/config/unnumbered-interface/Loopback` — uint32 range 0..2147483647
- `/native/mpls/traffic-eng/auto-tunnel/backup/config/unnumbered-interface/MFR` — uint32 range 0..2147483647
- `/native/mpls/traffic-eng/auto-tunnel/p2p/config/unnumbered-interface/CEM-ACR` — uint8 range 0..255
- `/native/mpls/traffic-eng/auto-tunnel/p2p/config/unnumbered-interface/Loopback` — uint32 range 0..2147483647
- `/native/mpls/traffic-eng/auto-tunnel/p2p/config/unnumbered-interface/MFR` — uint32 range 0..2147483647
- `/native/mpls/traffic-eng/auto-tunnel/p2p/tunnel-num/min-max/min` — uint16 range 0..65535
- `/native/mpls/traffic-eng/auto-tunnel/primary/config/unnumbered-interface/CEM-ACR` — uint8 range 0..255
- `/native/mpls/traffic-eng/auto-tunnel/primary/config/unnumbered-interface/Loopback` — uint32 range 0..2147483647
- `/native/mpls/traffic-eng/auto-tunnel/primary/config/unnumbered-interface/MFR` — uint32 range 0..2147483647
- `/native/mpls/traffic-eng/auto-tunnel/primary/timers/removal/rerouted` — uint32 range 30..604800
- `/native/mpls/traffic-eng/auto-tunnel/primary/tunnel-num/min-max/min` — uint16 range 0..65535
- `/native/mpls/traffic-eng/ds-te/te-classes/te-class/te-idx` — uint8 range 0..7
- `/native/mpls/traffic-eng/lsp/attributes/mpls-te-mode-config-lsp-attr/auto-bw/max-bw` — uint32 range 0..4294967295
- `/native/mpls/traffic-eng/lsp/attributes/mpls-te-mode-config-lsp-attr/auto-bw/min-bw` — uint32 range 0..4294967294
- `/native/mpls/traffic-eng/lsp/attributes/mpls-te-mode-config-lsp-attr/bandwidth/bw` — uint32 range 0..4294967295
- `/native/mpls/traffic-eng/lsp/attributes/mpls-te-mode-config-lsp-attr/bandwidth/sub-pool` — uint32 range 1..4294967295
- `/native/mpls/traffic-eng/lsp/attributes/mpls-te-mode-config-lsp-attr/bfd-reverse-path/binding-label` — uint32 range 16..1048575
- `/native/mpls/traffic-eng/lsp/attributes/mpls-te-mode-config-lsp-attr/pce/disjoint-path/group-id` — uint32 range 1..4294967295
- `/native/mpls/traffic-eng/lsp/attributes/mpls-te-mode-config-lsp-attr/priority/setup-priority` — uint8 range 0..7
- `/native/mpls/traffic-eng/path-option/list/identifier/path-option/explicit/identifier/pnum` — uint16 range 1..65535
- `/native/mpls/traffic-eng/path-option/list/identifier/path-option/po-num` — uint16 range 1..65535
- `/native/mpls/traffic-eng/path-option/list/identifier/pol-num` — uint16 range 1..65535
- `/native/mpls/traffic-eng/path-option/list/name/path-option/explicit/identifier/pnum` — uint16 range 1..65535
- `/native/mpls/traffic-eng/path-option/list/name/path-option/po-num` — uint16 range 1..65535
- `/native/mpls/traffic-eng/reoptimize/timers/delay/installation` — uint16 range 0..3600
- `/native/mpls/traffic-eng/trace/buffer-size/event` — uint16 range 1..2500

Excluded (1): `/native/mpls/traffic-eng/ds-te/te-classes/te-class/class-type/type`
— uint8 range 0..1, width 1 < 6 (rule-excluded under the
current selection rule; keeps its v65 IV/SR/TE depth only).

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
into gen_corpus_v360.py (threshold, threshold-1, threshold+1,
bounds, quartiles and midpoints; multiples/non-multiples
spread for multiple rules). Every tested value lies inside
the leaf's base schema range — the profile is always the
stricter constraint. No pair rules in this tranche (the v271
precedent). Every profile targets DISTINCT leaves within
itself (the v23 guard).

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (highest committed
on disk = P1786). v360 train = **P1818–P1832** (15 profiles:
14 profiles of 4 rules + 1 profile of 2 rules = 58 rules, in
§1 table order); v360 holdout = **P1833/P1834** (reserved —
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
1. **Holdout-v360** — RS from P1833/P1834 only, split
   `held_out_v360`, zero prompt overlap against every v1–v357
   file, gated in-generator.
2. **RS mpls v65 residue** — profiles P1818–P1832 (part
   `rs_mpls_residue`), prompt-deduped against ALL prior files
   + holdout-v360.
3. **Finalize (staging)** — additions assembly into the staging
   dir, manifest_v360_addendum.json, BUILD_V360_LOG.md
   completion. NO corpus write, NO git commit/push, NO
   coverage refresh.

Split quota: the v318/v341 precedent sets the RS split quota
to the rule count (58 rules -> quota 58), so the realized
split is expected to be about train 810 / dev 60
(scenario groups are 5-question blocks; the first groups in
hash order fill the dev quota).

Generator: `gen_corpus_v360.py` in hidden_files/v360probe/
(adapted from the v357 generator template — same RS method —
with output paths redirected to the staging dir,
version/profile/part tokens updated, the 58 residue paths
and fixed rule specs of §1/§2 baked in as explicit literals,
split quota 58, and finalize rewritten to stage the
additions + manifest without corpus writes or coverage runs).
Verifiers: `verify_v360_common.py`, `verify_v360_rs.py`,
`verify_v360_holdout.py` in hidden_files/v360probe/
(adapted from the v357 verifiers, re-pointed at the staged
files; the RS verifier's profile set is {P1818..P1832} and
the holdout verifier's is {P1833, P1834}).

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson
  library -> PM-only. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **PCS_PARENT_MUST**: remains in force for
  L2LISP-subinterface and MFR-subinterface — never touched.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).
