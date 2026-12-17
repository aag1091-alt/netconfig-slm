# Corpus v348 plan — LANE C staging (RS, Loopback combined small supplies: isis-under-Loopback FULL pass + ip-under-Loopback SECOND/FINAL pass)

Status: written 2026-12-16 BEFORE any v348 generation, lane C
parallel-lane STAGING mode: all outputs land in the staging dir
`hidden_files/continuous-gen/staging/lane-c/v348/`; nothing is
written to `yang-learn/corpus/` and no git commit/push is made —
the coordinator copies the staged files in, re-runs the overlap
checker against the full on-disk corpus, and commits in version
order. Method: pyang facts only; yangson 1.7.9 verdicts only vs
the scoped library UNMODIFIED (RS records carry
`validation: {tool: none}` per v23–v345 RS precedent — no yangson
arbitration applies to profile rules; base ranges are pyang
facts); fresh reserved holdout generated FIRST with zero prompt
overlap vs every earlier split/holdout/benchmark and vs the
v348 RS records, gated in-generator AND by an independent fresh
checker on the staged files; independent verification per
batch, 0 errors required; drops reported honestly, never
relabeled/padded. $0 spend. NO training, NO Hugging Face
publishing, NO dashboard/coverage refresh in this tranche.

WHY THESE SUPPLIES (machine-checked 2026-12-16, probe_light.py
+ probe_isis_light.txt + probe_ip_light.txt + derive_out.txt in
hidden_files/v348probe/, ONE supply per probe process): this
tranche combines TWO small Loopback supplies (small-supply
exception to the one-supply tranche shape):
(1) isis-under-Loopback (ground IV/SR/TE v230; NEVER RS-touched —
v231 plan §0 declined a standalone isis RS tranche because the
supply holds a single range leaf, which cannot fill a standard
profile alone; combined here, it can). The probe: exactly 4
classes (1 range / 3 enumeration), matching the v230 derivation;
the single range class is eligible and remaining.
(2) ip-under-Loopback (ground IV/SR/TE v231, first RS pass
v232 over 24 of 35 range classes). The probe: exactly 35
classes (35 range / 0 enumeration), 27 SR/TE-eligible, matching
the v231 derivation; AST extraction from gen_corpus_v232.py
machine-checks 24 RS-covered paths; 11 range classes remain,
ALL 11 eligible under the CURRENT selection rule (single
non-union ranges, width >= 6, not previously RS-covered, with
key-target and choice-case classes COUNTING as eligible — the
v46/v48 precedent and the v337–v345 derivations), 0 excluded.
Every one of the 12 selected classes was re-verified present
in the cached wide facts with type identical to the ground
classes() table and must/when-free, and present in the ground
train/dev/holdout records (probe_light.py: ALL_REM_FACTS_OK
True for both supplies).
INVENTORY NOTE (honest discrepancy vs the coordinator's
advance inventory of 10 remaining eligible + 1 width<6
excluded for supply (2)): the machine-checked derivation
finds 11 remaining eligible and 0 excluded among the
remaining; the supply's only width<6 class — igmp version,
uint8 range 1..3 — was already RS-covered by v232 (P841 rule
4) and so is not in the remaining set (24 covered + 11
remaining = 35). FULL-SUPPLY takes all 11.
DERIVATION SPLIT DISCLOSURE: the full classes() re-run
(probe_one.py, the v344 form) was OOM-killed under
parallel-lane memory contention, so the derivation was split
into light per-supply probe processes (probe_light.py) that
replicate the selection rule over the ground tranches' own
machine-checked classes() outputs (v230probe/v231probe
derive_out.txt) and re-verify every candidate against the
cached wide facts and ground records — the same machine
checks, in lighter processes (the derive_v344b precedent).

Combined shape: 12 rules x 15 questions = 180 RS records
(1 isis leaf + 11 ip leaves), under the ~2,000-record
single-tranche bound. Profiles MIX the two supplies so every
profile targets DISTINCT leaves (the v23 guard) — the isis
leaf shares P1577 with three ip leaves; a standalone
single-rule isis profile is NOT authored. After this tranche
the eligible RS supply of BOTH grounds is EXHAUSTED under the
current rule (isis: 1 of 1 range classes RS-covered, the 3
enumeration classes keep their v230 IV depth; ip: 35 of 35
range classes RS-covered, 24 v232 + 11 here).

Baseline (verified 2026-12-16): corpus v345 complete; train
223,259 / dev 14,380 / holdouts 47,297; coverage 75,194 raw /
39,780 normalized (97.6%). This is a DEPTH tranche over leaves
already evidenced in v230/v231, so coverage is expected to
stay flat — the gain is RS depth, reported as such (the
coordinator confirms coverage at integration; no refresh is
run here).

## 1. Source paths (pyang facts, re-verified 2026-12-16)

12 range classes, in ground classes()-table order (isis
supply first, then ip supply). All paths are under
`/native/interface/Loopback`.

- A `/native/interface/Loopback/isis/ipv6/tag` — uint32 range 1..4294967295
- B `/native/interface/Loopback/ip/igmp/helper-address/udl/CEM-ACR` — uint8 range 0..255
- C `/native/interface/Loopback/ip/igmp/helper-address/udl/Loopback` — uint32 range 0..2147483647
- D `/native/interface/Loopback/ip/igmp/helper-address/udl/MFR` — uint32 range 0..2147483647
- E `/native/interface/Loopback/ip/igmp/mroute-proxy/CEM-ACR` — uint8 range 0..255
- F `/native/interface/Loopback/ip/igmp/mroute-proxy/Loopback` — uint32 range 0..2147483647
- G `/native/interface/Loopback/ip/igmp/mroute-proxy/MFR` — uint32 range 0..2147483647
- H `/native/interface/Loopback/ip/router-ospf/ospf/authentication-key/auth-type` — uint8 range 0..7
- I `/native/interface/Loopback/ip/router-ospf/ospf/message-digest-key/id` — uint8 range 1..255
- J `/native/interface/Loopback/ip/router-ospf/ospf/message-digest-key/md5/auth-type` — uint8 range 0..7
- K `/native/interface/Loopback/ip/router-ospf/ospf/resync-timeout` — uint32 range 1..65535
- L `/native/interface/Loopback/ip/router-ospf/ospf/ttl-security/hops` — uint8 range 1..254

Predicate vocabulary (v271 style): cap, floor, multiple,
exactly. Rule design (fixed BEFORE generation, deterministic,
the v345 formulas): predicate type rotates cap -> floor ->
multiple -> exactly by class index in §1 order; cap threshold
= lo + max(1, 3*span/5), floor threshold = lo + max(1,
2*span/5), multiple = first multiplier of [1000, 500, 100, 50,
25, 10, 5, 4, 3, 2] with >=3 multiples and >=3 non-multiples
in range (fallback to cap when none qualifies), exactly
target = lo + span/2; the 15 question values per rule follow
the fixed in-range patterns emitted into gen_corpus_v348.py
(threshold, threshold-1, threshold+1, bounds, quartiles and
midpoints; multiples/non-multiples spread for multiple
rules). Every tested value lies inside the leaf's base schema
range — the profile is always the stricter constraint. No
pair rules in this tranche (the v271 precedent). Every
profile targets DISTINCT leaves within itself (the v23
guard).

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (highest in use on
disk = P1550, machine-checked in derive_out.txt). v348 train
= **P1577–P1579** (3 profiles x 4 rules = 12 rules, in §1
order); v348 holdout = **P1580/P1581** (reserved — never in
any train/dev record; the generator asserts this).

Train profiles:
- **P1577 loopback isis ip combined standard 01**: (1) A cap
  2576980377; (2) B floor 102; (3) C multiple of 1000;
  (4) D exactly 1073741823.
- **P1578 loopback ip combined standard 02**: (1) E cap 153;
  (2) F floor 858993458; (3) G multiple of 1000; (4) H
  exactly 3.
- **P1579 loopback ip combined standard 03**: (1) I cap 153;
  (2) J floor 2; (3) K multiple of 1000; (4) L exactly 127.

Holdout profiles (2 x 4 rules x 15 = 120 total; generated
FIRST; every rule re-predicates one of the first 8 train
leaves (A–H) with the NEXT predicate type in the rotation
from its train rule, a different threshold and different
question values — the v23 precedent — so holdout prompts are
disjoint from train prompts by construction as well as by
the zero-overlap gate):
- **P1580 loopback combined holdout standard**: (1) A floor
  1717986918; (2) B multiple of 25; (3) C exactly
  1073741823; (4) D cap 1288490188.
- **P1581 loopback combined holdout relation standard**:
  (1) E floor 102; (2) F multiple of 1000; (3) G exactly
  1073741823; (4) H cap 4.

Leaf accounting: train rules touch 12 leaf-slots over 12
distinct range leaves (every leaf exactly 1 slot; the isis
leaf exactly 1). Holdout rules touch 8 leaf-slots over 8 of
the train leaves, each with a different predicate and
threshold from its train rule. No eligible range leaves
remain in either supply; the 3 isis enumeration classes are
disclosed above as not RS targets.

## 3. Batch order

0. This plan (written before generating).
1. **Holdout-v348** — RS from P1580/P1581 only, split
   `held_out_v348`, zero prompt overlap against every
   v1–v345 file, gated in-generator.
2. **RS Loopback combined** — profiles P1577–P1579 (part
   `rs_loopback_isis_ip`), prompt-deduped against ALL prior
   files + holdout-v348.
3. **Finalize (staging)** — additions assembly into the
   staging dir, manifest_v348_addendum.json, BUILD_V348_LOG.md
   completion. NO corpus write, NO git commit/push, NO
   coverage refresh.

Split quota: the v318 precedent sets the RS split quota to
the rule count (12 rules -> quota 12), so the realized split
is expected to be about train 165 / dev 15 (scenario groups
are 5-question blocks; the first groups in hash order fill
the dev quota).

Generator: `gen_corpus_v348.py` in hidden_files/v348probe/
(adapted from gen_corpus_v344.py — same lane/staging form —
with output paths redirected to the v348 staging dir,
version/profile/part tokens updated, the 12 combined-supply
paths and fixed rule specs of §1/§2 baked in, split quota 12,
and finalize rewritten to stage the additions + manifest
without corpus writes or coverage runs).
Verifiers: `verify_v348_common.py`, `verify_v348_rs.py`,
`verify_v348_holdout.py` in hidden_files/v348probe/ (adapted
from the v344 verifiers, re-pointed at the staged files; the
RS verifier's profile set is {P1577..P1579} and the holdout
verifier's is {P1580, P1581}).

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson
  library -> PM-only. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **PCS_PARENT_MUST**: remains in force for
  L2LISP-subinterface and MFR-subinterface — never touched.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).
