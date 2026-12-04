# Corpus v51 plan — DEPTH tranche 49 (IV, policy application headroom)

Status: written 2026-12-03 BEFORE any v51 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v49 gave IV/SR/TE depth to 97
of its 241 probed-GO policy classes and explicitly disclosed the
remaining **144 probed-GO application classes** as headroom (plan
§1, "After v49" §5); v50 supplied the RS profiles over the v49
classes and named this headroom first among the remaining
frontiers. This tranche supplies IV depth for all 144 headroom
classes. The classes are application vendor-conf leaves — every
leaf is a KEY of its vendor/version list — so they are IV-only:
SR/TE shapes need keyed-entry edits (the v49 §1/§3 precedent for
exactly these shapes) and RS targets numeric predicates only
(enumeration classes were excluded from RS targeting at plan time
in every prior RS tranche, v50 §1 included). No SR/TE or RS is
owed over this ground after v51; that is disclosed here, not
padded. No Codex gate. Corpus v1–v50 files are FROZEN. All v51
work lands as new files: `gen_corpus_v51.py`,
`corpus/parts_v51/`, `corpus/instances_v51/`,
`corpus/train_v51_additions.jsonl`,
`corpus/dev_v51_additions.jsonl`, `corpus/holdout_v51.jsonl`,
`corpus/BUILD_V51_LOG.md`, `corpus/manifest_v51_addendum.json`,
`verify_v51_holdout.py`, `verify_v51_iv.py`,
`verify_v51_common.py`.

Method is v49's, unchanged: facts ONLY from pyang (wide load via
`gen_corpus_v4.wide_facts`); verdicts ONLY from yangson against
the scoped library (`scoped-library.json`, 64 modules, UNMODIFIED
— blocker B1 stands: BGP/RIP PM-only). Intended labels yangson
disagrees with are DROPPED and reported, never relabeled. Every
batch is verified by fresh independent checker code
(`verify_v51_*.py`). PV is skipped (NO_RENDERER for policy).

Baseline (verified 2026-12-03 by line count): corpus total
**87,117 train**, dev (incl. base) 3,925, holdouts total 5,541.
Coverage after v50 (strict, v3_coverage.py): **74,994 raw /
39,658 normalized** of 154,052 / 68,248 eligible (goal 77,026 raw
= 50%; 74,994 = 97.3% of the goal). This is a DEPTH tranche over
leaves already PM-evidenced, so coverage is expected to stay
~flat — the gain is instance-family depth, reported as such.

## 1. Yangson arbitration probes (re-run pre-generation, 2026-12-03)

The 144 headroom classes are the v49 §1 probed-GO application
classes NOT generated in v49: the 12 remaining application
families — citrix, ip-camera, jabber, rtp,
surveillance-distribution, telepresence-control,
telepresence-data, telepresence-media, vmware-view,
webex-meeting, wyze-zero-client, xmpp-client — on both the
`class-map/match/application` and `class-map/match/not/
application` sides, in the 6 vendor-conf shapes the generated
families (sip, h323, cisco-phone, rtsp) used:

- `vendor-conf/vendor/vendor-name-source-list/source` —
  enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac} (24 classes)
- `vendor-conf/vendor/vendor-name-source-list/vendor-str-name` —
  enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVideo}
  (24 classes)
- `vendor-conf/vendor/vendor-name-version-list/vendor-str-name` —
  same vendor enumeration (24 classes)
- `vendor-conf/vendor/vendor-name-version-source-list/source` —
  same source enumeration (24 classes)
- `vendor-conf/vendor/vendor-name-version-source-list/vendor-name`
  — same vendor enumeration (24 classes)
- `version-conf/version/version-name-source-list/source` — same
  source enumeration (24 classes)

Pre-generation re-verification (2026-12-03): all 144 transparent
paths present in the wide pyang supply, type identical to the
v49 §1 shapes on every class, `must=[]` / `when=[]` on every
leaf. The classes were then RE-PROBED fresh with the generic
chain-driven builder (schema chains cloned from the v49 sip
templates with the family segment substituted; states built by
walking the chain, exactly the v49 probe shapes) through
`gen_corpus.run_validator` (yangson, scoped library,
unmodified): 288 instances, one bad ("bogus-value-xyz") + one
good (first enumeration member) per class. **All 144 classes
arbitrated exactly as intended** (bad value rejected at the
leaf node, good value accepted); **0 NO-GO**. The v49 probe
result for these classes is therefore confirmed, not merely
inherited.

## 2. Reservations (fixed BEFORE any train generation)

Holdout-v51 is generated FIRST (batch 1), from reserved material
only; train generation mechanically excludes it:

- **Names**: train class-maps CM-CORE / CM-EDGE, policy-maps
  PM-CORE / PM-EDGE (the v26/v47/v49 TRAIN names — train
  material, reused as state companions only; the IV batch uses
  CM-CORE / PM-CORE). Holdout names are NEW, disjoint from all
  prior reservations AND from train: CM-HOLDOUT51 /
  PM-HOLDOUT51 — the string "HOLDOUT51" never appears in any
  train/dev record (the generator asserts this on the train
  batch).
- **Value domains**: per class, holdout IV uses bad =
  "not-a-real-value" and valid = the THIRD enumeration member
  (source classes: "msp"; vendor classes: "Panasonic") —
  disjoint from the train pools (bad = "bogus-value", valid =
  the FIRST enumeration member: source "cli", vendor "Axis").
  Disjointness is additionally enforced by the zero-prompt-
  overlap gate (prompts embed the full state, including the
  class-map name).
- Holdout-v51 = IV on the reserved names/values only, covering
  ALL 144 §1 classes (1 bad + 1 valid per class = 288 records,
  the v49 holdout pattern — holdout covered every generation
  class — scaled to an all-application tranche), split field
  `held_out_v51`, verified zero prompt overlap against every
  v1–v50 train/dev file, holdout-v3–v50, bench v1 and test, in
  the generator AND by independent checker code, before it is
  committed.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v51** — IV from reserved material (§2), 288
   records expected.
2. **IV policy application headroom** — the 144 §1 classes,
   each 1 bad + 1 valid over the train name/value domains
   (the v49 application sizing: one bad + one valid per class
   per name domain), 288 records expected; splits by the v4
   group-ordered quota (quota 16: 288 records → train 272 /
   dev 16 expected).
3. **Finalize** — additions assembly, manifest_v51_addendum
   with strict coverage before/after, BUILD_V51_LOG completion,
   git freeze check on v1–v50 files.

Every batch: generate → yangson validate (drops reported, never
relabeled) → prompt dedupe against ALL prior splits/parts/
holdouts → independent verification (fresh checker per batch) →
BUILD_V51_LOG.md entry → commit, direct to main. No
"Co-Authored-By: Muse" trailer on any commit. Publishing: push
to origin + coverage Pages refresh is authorized (Avinash,
2026-12-02); the slm.aag1091.com public-log clone is NOT touched
in this tranche. Hugging Face publishing still waits for
milestones.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: Cisco-IOS-XE-bgp / Cisco-IOS-XE-rip absent
  from the scoped yangson library → no BGP/RIP instance
  arbitration; BGP/RIP remain PM-only. Library unmodified. The
  v49 isg-class NO-GO is the same class of blocker
  (Cisco-IOS-XE-isg absent).
- **VRF_DEF_MUST**: VRF static routes need a full /native/vrf
  definition subtree in-state; out of scope, unchanged.
- **NO_RENDERER**: no deterministic CLI renderer for the new
  families → PV skipped for them, unchanged.
- Reserved holdout pools (reserved-list interface facts,
  reserved-hash facts) stay holdout-only — never reused for
  train (hard rule).

## 5. After v51

With v51 every probed-GO class on the v49 probe map has IV
depth, and the policy tree's probed arbitrable ground is fully
covered (the 9 isg-class NO-GO classes and the police/*
must/when subtrees stay excluded under B1 / the candidate
filter). Remaining frontiers: SR/TE over the remaining 27
eligible plain v49 classes, cross-family compositions, or new
arbitrable ground. Training stays held until Avinash says run
it; the future run's base model is NOT Qwen (US model,
"Thinking Systems Inkling 2 Mini", name as he stated it).
