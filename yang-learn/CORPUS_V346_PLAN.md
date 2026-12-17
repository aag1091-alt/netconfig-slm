# Corpus v346 plan — LANE A staging (RS, Cellular v174 ground + ATM v176 ground residue, TWO small supplies combined, FULL-SUPPLY for both)

Status: written 2026-12-16 BEFORE any v346 generation, lane A
parallel-lane STAGING mode: all outputs land in the staging dir
`hidden_files/continuous-gen/staging/lane-a/v346/`; nothing is
written to `yang-learn/corpus/` and no git commit/push is made —
the coordinator integrates, re-checks overlap vs the full corpus,
and commits. Method: pyang facts only; yangson 1.7.9 verdicts only
vs the scoped library UNMODIFIED (RS records carry
`validation: {tool: none}` per v23–v345 RS precedent — no yangson
arbitration applies to profile rules; base ranges are pyang facts);
fresh reserved holdout generated FIRST with zero prompt overlap vs
every earlier split/holdout/benchmark and vs the v346 RS records,
gated in-generator AND by an independent fresh checker on the staged
files; independent verification per batch, 0 errors required; drops
honest, never relabeled/padded. $0 spend. NO training, NO HF
publishing, NO dashboard refresh.

WHY THESE SUPPLIES (machine-checked 2026-12-16, one supply per
probe process: derive_v346_cell.py + derive_cell_out.txt +
selected_v346_cell.json, and derive_v346_atm.py +
derive_atm_out.txt + selected_v346_atm.json, in
hidden_files/v346probe/). The full classes() chain load was
OOM-killed on this VM (exit 137, the v345-disclosed failure), so
each derivation takes its ground's classes table from that
ground's probe result (probe_v174_result.json /
probe_v176_result.json — probe and generator share the plan §1
filter and the generators assert the same counts) and re-verifies
every class against the pyang wide-facts cache (transp present,
type identical, must/when-free; 0 mismatches in both supplies).
Era RS coverage is parsed machine-checked from the era RS
generators' P_* path constants with their CE/AT prefixes resolved.
Current selection rule: range classes, single non-union range,
width >= 6, not previously RS-covered (key-target and choice-case
classes eligible, the v345 precedent).

- Cellular (v174 ground, all subtrees, single supply): classes
  table 29 (27 range / 2 enumeration); era RS pass v175 covered
  23 distinct range paths; remaining eligible
  **4**, excluded 0. (The frontier inventory's ~2 estimate is
  superseded by this machine-checked derivation.) After this
  tranche the Cellular ground's eligible RS supply is EXHAUSTED
  (23 v175 + 4 here = 27 of 27 range classes; the
  2 enumeration classes keep their v174 IV depth only).
- ATM (v176 ground, all subtrees, single supply): classes table
  33 (29 range / 4 enumeration); era RS pass v177 covered
  23 distinct range paths; remaining eligible
  **6**, excluded 0. (The frontier inventory's ~4 estimate is
  superseded.) After this tranche the ATM ground's eligible RS
  supply is EXHAUSTED (23 v177 + 6 here = 29 of 29 range
  classes; the 4 enumeration classes keep their v176 IV depth only).

Combined: 10 rules x 15 questions = 150 RS records. The two
supplies are combined in one tranche under the small-supply
exception named in the tranche assignment.

Baseline (verified, per tranche assignment): corpus v345
complete; train 223,259 / dev 14,380 / holdouts 47,297; coverage
75,194 raw / 39,780 normalized (97.6%). This is a DEPTH tranche
over leaves already evidenced in v174/v176, so coverage is
expected to stay flat — the gain is RS depth (coordinator
confirms at integration; no refresh run here).

## 1. Source paths (pyang facts, re-verified 2026-12-16)

Cellular residue (v174 classes table order):

- `/native/interface/Cellular/ip/igmp/helper-address/udl/Loopback` — uint32 range 0..2147483647
- `/native/interface/Cellular/ip/igmp/helper-address/udl/MFR` — uint32 range 0..2147483647
- `/native/interface/Cellular/ip/igmp/mroute-proxy/MFR` — uint32 range 0..2147483647
- `/native/interface/Cellular/uplink-extension/interface/MFR` — uint32 range 0..2147483647

ATM residue (v176 classes table order):

- `/native/interface/ATM/pvc/encapsulation-pvc/aal5ciscoppp/Virtual-Template` — uint32 range 0..4095
- `/native/interface/ATM/pvc/encapsulation-pvc/aal5mux/ppp/Virtual-Template` — uint32 range 0..4095
- `/native/interface/ATM/pvc/pvc-encapsulation/aal5autoppp/Virtual-Template` — uint32 range 0..4095
- `/native/interface/ATM/pvc/pvc-encapsulation/aal5ciscoppp/Virtual-Template` — uint32 range 0..4095
- `/native/interface/ATM/pvc/pvc-encapsulation/aal5mux/ppp/Virtual-Template` — uint32 range 0..4095
- `/native/interface/ATM/uplink-extension/interface/MFR` — uint32 range 0..2147483647

Predicate vocabulary (v271 style): cap, floor, multiple,
exactly. Rule design (fixed BEFORE generation, deterministic):
predicate type rotates cap -> floor -> multiple -> exactly by
combined class index (Cellular first, then ATM, each in table
order); cap threshold = lo + max(1, 3*span/5), floor threshold
= lo + max(1, 2*span/5), multiple = first multiplier of [1000,
500, 100, 50, 25, 10, 5, 4, 3, 2] with >=3 multiples and >=3
non-multiples in range (fallback to cap when none qualifies —
count disclosed in the build log), exactly target = lo +
span/2; the 15 question values per rule follow the fixed
in-range patterns emitted into gen_corpus_v346.py. Every tested
value lies inside the leaf's base schema range. No pair rules.
Every profile targets DISTINCT leaves within itself (v23 guard).

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (highest in use on
disk = P1550, grep-verified over the corpus jsonl files). v346
train = **P1551** (Cellular, 4 rules), **P1552–P1553** (ATM,
3 + 3 rules) = 10 rules; v346 holdout = **P1554/P1555**
(reserved — never in any train/dev record; the generator
asserts this). Shape follows the supplies: no leaf is reused
to pad the tranche and no ineligible leaf is admitted.

Holdout profiles (2 x 4 rules x 15 = 120 total, ~120 across
both supplies as assigned; generated FIRST; every rule
re-predicates one of the train leaves — all 4 Cellular leaves
in P1554 and the first 4 ATM leaves in P1555 — with the NEXT
predicate type in the rotation from its train rule, a
different threshold and different question values — the v23
precedent — so holdout prompts are disjoint from train prompts
by construction as well as by the zero-overlap gate).

## 3. Batch order

0. This plan (written before generating).
1. **Holdout-v346** — RS from P1554/P1555 only, split
   `held_out_v346`, zero prompt overlap against every earlier
   file, gated in-generator.
2. **RS Cellular residue** — profile P1551 (part
   `rs_cell_residue`), prompt-deduped against ALL prior files
   + holdout-v346.
3. **RS ATM residue** — profiles P1552/P1553 (part
   `rs_atm_residue`), prompt-deduped against ALL prior files
   + holdout-v346 + the Cellular part.
4. **Finalize (staging)** — additions assembly,
   manifest_v346_addendum.json, BUILD_V346_LOG.md completion.
   NO corpus write, NO git commit/push, NO coverage refresh.

Split quota: the v318/v341 precedent sets each part's RS split
quota to its rule count (Cellular 4 rules -> quota 4; ATM 6
rules -> quota 6), so the realized split is expected to be
about train 140 / dev 10 (scenario groups are 5-question
blocks; the first groups in hash order fill the dev quota).

Generator: `gen_corpus_v346.py` in hidden_files/v346probe/
(adapted from the v345 staging template — same RS method —
with output paths redirected to the lane-a v346 staging dir,
version/profile/part tokens updated, the 10 residue paths and
fixed rule specs of §1/§2 baked in as explicit literals, split
quotas 4/6, and finalize staging the additions + manifest
without corpus writes or coverage runs). Verifiers:
`verify_v346_common.py`, `verify_v346_rs.py`,
`verify_v346_holdout.py` in hidden_files/v346probe/ (adapted
from the v345 verifiers, re-pointed at the staged files; RS
profile sets {P1551} and {P1552, P1553}; holdout {P1554, P1555}).

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson
  library -> PM-only. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **PCS_PARENT_MUST**: remains in force for
  L2LISP-subinterface and MFR-subinterface — never touched.
  (The MFR-named leaves in §1 are leaves under the Cellular/ATM
  interface lists, not the MFR-subinterface list; they were in
  the v174/v176 GO sets and v175/v177 RS-targeted their sibling
  leaves.)
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).
