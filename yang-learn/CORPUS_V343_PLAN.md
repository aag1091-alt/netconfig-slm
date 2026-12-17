# Corpus v343 plan — LANE B, tranche 340 (RS, Tunnel interface-native profiles, SECOND pass, FULL-SUPPLY / FINAL pass over the eligible supply)

Status: written 2026-12-16 BEFORE any v343 generation, in
PARALLEL-LANE STAGING MODE. All v343 artifacts land in the staging
dir `hidden_files/continuous-gen/staging/lane-b/v343/` (plus
probe/generator files in `hidden_files/v343probe/`); NOTHING is
written into `yang-learn/corpus/` and no git commit/push is made —
the coordinator copies the staged files in, re-runs the overlap
checker against the full on-disk corpus, and commits in version
order. Method follows the established RS tranches (pattern refs:
CORPUS_V341_PLAN.md, corpus/BUILD_V341_LOG.md, v341probe/):
pyang facts only; yangson verdicts only vs the scoped library
UNMODIFIED (RS records carry `validation: {tool: none}` — no
yangson arbitration applies to profile rules); verifiers under the
repo .venv python; fresh reserved holdout generated FIRST with
zero prompt overlap vs every earlier split/holdout/benchmark and
vs this tranche's own RS records, gated in-generator AND by an
independent fresh checker on the staged files; independent
verification per batch, 0 errors required; drops reported
honestly, never relabeled/padded; $0 spend; NO training, NO
Hugging Face publishing, NO dashboard/coverage refresh.

## Supply decision (machine-checked 2026-12-16)

Assigned supply: the Tunnel interface-native supply (ground
v196, first RS pass v197), SECOND pass, FULL-SUPPLY. Derivation
(derive_v343.py + probe_one.py in hidden_files/v343probe/, one
supply per probe process; the first two classes() attempts were
OOM-killed by cross-lane memory contention, the canonical
classes()-based derive_v343.py then completed — full output in
derive_full_out.txt — and agrees exactly with the independent
lean cross-check from the v196 yangson probe result
`v196probe/probe_v196_result.json` and the classes() runs
recorded in `v196probe/derive_out.txt` /
`v197probe/derive_out.txt`):

- v196 `classes()` table: exactly **40 classes (36 range /
  4 enumeration), 16 SR/TE-eligible, 0 PRE_EXCLUDED** — matching
  the v196 plan §1. Classes() membership itself certifies
  range/enumeration type, `must=[]` / `when=[]`, no union
  (the `_is_cand` filter).
- v197 RS used **25** distinct range leaves (the 26th
  P_-prefixed name in gen_corpus_v197.py is the noun variable
  `P_ = "The tunnel tos"`, not a path).
- Remaining range classes after v197: 11. Under the current
  selection rule (single non-union range, width >= 6, not
  previously RS-covered): **REMAINING ELIGIBLE 10**,
  EXCLUDED 1 (width<6, §1). Every one of the 10 is present in
  the v196 train/dev/holdout records (grep-verified 2026-12-16,
  each in 2 of the 3 files); the excluded `requests` class is
  in 0 v196 record files (yangson dropped it in full in v196,
  BUILD_V196_LOG).

Remaining eligible = **10 classes >= 3**, so per the tranche
instruction this tranche takes the Tunnel interface-native
supply ONLY. ospfv3-under-Tunnel (ground v198, first RS pass
v199, 75 eligible classes remaining by the frontier inventory)
is NOT taken in v343; it remains for a future tranche. (The
frontier inventory's ~5-class estimate for Tunnel native was
an estimate; the machine-checked figure is 10.)

This tranche RS-targets ALL 10 eligible remaining classes,
disjoint from the v197 leaves by construction. After this
tranche the eligible RS supply of the v196 Tunnel
interface-native tree is EXHAUSTED under the selection rule
(35 of 36 range classes RS-covered cumulatively: 25 v197 +
10 here; the width<6 `requests` class keeps no depth — it was
dropped in full by yangson in v196 — and the 4 enumeration
classes keep their v196 IV/SR/TE depth only).

## 1. Source paths (pyang facts, re-verified 2026-12-16)

The 10 eligible range classes remaining after v197, in
`classes()` table order (order per the v197-era classes() run
in v197probe/derive_out.txt; types from the v196 probe's
pyang wide facts). All paths under `/native/interface/Tunnel/`:

- `tunnel/protection/dike/profile/remote1/remote` — uint32 range 1..65535
- `tunnel/protection/ipsec/local-address/Loopback` — uint32 range 0..2147483647
- `tunnel/protection/ipsec/local-address/MFR` — uint32 range 0..2147483647
- `tunnel/raw-packet-interface-config/MFR` — uint32 range 0..2147483647
- `tunnel/udlr-config/receive-only/Loopback` — uint32 range 0..2147483647
- `tunnel/udlr-config/receive-only/MFR` — uint32 range 0..2147483647
- `tunnel/udlr-config/send-only/CEM-ACR` — uint8 range 0..255
- `tunnel/udlr-config/send-only/MFR` — uint32 range 0..2147483647
- `uplink-extension/interface/Loopback` — uint32 range 0..2147483647
- `uplink-extension/interface/MFR` — uint32 range 0..2147483647

NOT RS targets in this tranche: the one remaining range class
— `lisp/mobility/dynamic-eid/nbr-proxy-reply/requests` (uint8
0..5, width<6, excluded under the selection rule; it also
carries no v196 records, yangson-dropped in full) — and the 4
enumeration classes of the v196 GO set (never RS targets,
numeric predicates only).

Predicate vocabulary (v271 style): cap, floor, multiple,
exactly. Every tested value lies inside the leaf's base schema
range — the profile is always the stricter constraint. No pair
rules in this tranche (the v271/v341 precedent).

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (…P1468/P1469 v341
holdout — highest in the committed corpus, verified by the
v341 derivation's corpus-wide scan: P1464 before v341, v341
took P1465–P1469). v343 train = **P1491–P1493**; v343 holdout
= **P1494/P1495** (reserved — never in any train/dev record;
the generator asserts this). COORDINATION FLAG: lane C's staged
v344 also claims profile ids from P1491 (P1491–P1490, seen in
v344probe/adapt.py) — the coordinator must renumber one lane's
profiles at integration; v343's prompts stay unique regardless
(titles/nouns/rules differ), so renumbering touches only the
profile-id tokens.

Leaf letters in §1 order: A = dike remote1 remote, B = ipsec
local loopback, C = ipsec local mfr, D = raw-packet mfr,
E = udlr receive loopback, F = udlr receive mfr, G = udlr send
cem-acr, H = udlr send mfr, I = uplink loopback, J = uplink mfr.

Train profiles (3 profiles, 10 rules × 15 = 150 total; the
v341 final-pass shape — two standard 4-rule profiles plus one
final 2-rule profile; no leaf reused within or across train
profiles):

- **P1491 tunnel protection second pass standard**: (1) A cap
  32768; (2) B floor 1000; (3) C cap 1000000000; (4) D multiple
  of 1000.
- **P1492 tunnel udlr second pass standard**: (1) E floor 1000;
  (2) F multiple of 1000; (3) G cap 200; (4) H floor 1000000.
- **P1493 tunnel uplink second pass standard**: (1) I cap
  1000000000; (2) J multiple of 100000.

Holdout profiles (2 × 4 rules × 15 = 120 total; generated
FIRST; every rule re-predicates a train leaf with a different
predicate/threshold from its train rule — the v23 precedent):

- **P1494 tunnel holdout second pass standard**: (1) A floor
  1000; (2) B cap 2000000000; (3) D floor 500000; (4) E cap
  1000000000.
- **P1495 tunnel holdout second pass relation standard**:
  (1) F cap 2000000000; (2) G multiple of 15; (3) I floor
  1000000; (4) J cap 2000000000.

Leaf accounting: train rules touch 10 leaf-slots over 10
distinct range leaves (every leaf exactly 1 slot). Holdout
rules touch 8 further leaf-slots over 8 of the train leaves,
each with a different predicate and threshold from its train
rule. Within-profile leaf-disjointness holds for all five
profiles.

## 3. Batch order (staging)

0. This plan (staged BEFORE generating).
1. **Holdout-v343** — RS from P1494/P1495 only, split
   `held_out_v343`, zero prompt overlap against every v1–v341
   file, gated in-generator; staged as `holdout_v343.jsonl`.
2. **RS Tunnel interface-native second pass** — profiles
   P1491–P1493 (part `rs_tunnel2`, kept in v343probe/parts_v343/).
3. **Finalize (staging form)** — additions assembly into the
   staging dir (`train_v343_additions.jsonl`,
   `dev_v343_additions.jsonl`), `manifest_v343_addendum.json`
   with coverage carried flat (75,194 raw / 39,780 normalized
   before and after — every RS rule-target leaf was already
   evidenced by v196; the coordinator recomputes strict
   coverage at integration), `BUILD_V343_LOG.md` completion.
   NO coverage/dashboard refresh in this lane.

Split quota: the v341 precedent sets the RS split quota to the
rule count (10 rules → quota 10), so the realized split is
expected to be train 140 / dev 10 regardless of hash order
(scenario groups are 5-question blocks; the first groups in
hash order fill the dev quota).

Every batch: generate → prompt dedupe → independent
verification (fresh checker per batch, on the staged files) →
BUILD_V343_LOG.md entry. No training, $0 spend, no Hugging
Face publishing.

Generator: `gen_corpus_v343.py` in hidden_files/v343probe/
(adapted from gen_corpus_v197.py — the same supply's first-pass
RS generator; disclosed adaptations: version v197 → v343 and
tranche 194 → 340 throughout, profile ids P703–P708/P709/P710
→ P1491–P1493 train / P1494/P1495 holdout, the P_* path table
and nouns replaced with the 10 §1 leaves, profile rule sets
replaced with §2, part name rs_tunnel → rs_tunnel2, split
quota 24 → 10, output paths repointed to staging (parts in
v343probe/parts_v343/, holdout/additions/manifest in the
staging dir; corpus reads unchanged), finalize rewritten in
staging form (no coverage subprocess, coverage carried flat),
RS precedent list extended through v341). The adapted
generator is diffed against gen_corpus_v197.py (normalizing
the renamed tokens) before any generation; the only
differences are the intended version/profile/supply/shape/
staging changes above.
Verifiers: `verify_v343_common.py`, `verify_v343_holdout.py`,
`verify_v343_rs.py` in hidden_files/v343probe/ (adapted from
the v341 verifiers — the generic RS checkers — repointed at
the staged files, profile sets {P1491, P1492, P1493} and
{P1494, P1495}).

Baseline (verified, per the task brief / v341 manifest):
corpus total **219,269 train**, dev 14,095, holdouts total
46,817. Coverage after v341 (strict, v3_coverage.py):
**75,194 raw / 39,780 normalized** of 154,052 / 68,248 eligible
(97.6% of the 77,026 goal). This is a DEPTH tranche over leaves
already evidenced in v196, so coverage is expected to stay
flat — the gain is RS depth, reported as such.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson
  library → PM-only. The same absence holds for the
  modules/classes documented in v61/v65/v72/v76/v78/v80/v84/
  v86/v88/v90/v92/v93 and the 81 NO-GO Tunnel classes of the
  v196 plan §1. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **PCS_PARENT_MUST** (v235): remains in force for
  L2LISP-subinterface and MFR-subinterface, whose companion
  parents are reserved holdout lists, unchanged. L2LISP- and
  MFR-subinterface are never touched.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v343

With v343 the Tunnel interface-native subtrees have full
IV/SR/TE/RS depth over the v196 probe map (RS over 35 of the
36 range classes cumulatively; the width<6 `requests` class
carries no records in any family). What remains in lane B's
family group: ospfv3-under-Tunnel (75 eligible classes), then
the other Tunnel protocol subtrees (isis exhausted, ip 10,
ipv6 0 per the frontier inventory), then Virtual-Template and
Vlan supplies in first-pass order.
