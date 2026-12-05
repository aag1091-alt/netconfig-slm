# Corpus v71 plan — DEPTH tranche 69 (IV, object-group tree)

Status: written 2026-12-04 BEFORE any v71 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. This tranche takes the
`/native/object-group/` tree (Cisco-IOS-XE-object-group), the last
subtree probed in the v61 plan §1 session (there counted 43 GO /
0 NO-GO) and named as the next frontier in the v70 plan §5. The
fresh probe run for THIS tranche (§1) materially refines that
count — **42 GO / 1 NO-GO** — and the fresh probe governs. The
tranche is **IV-only**: every GO class is an enumeration whose
target leaf is a list key (IV-only under the established SR/TE
eligibility filter), the single range class is NO-GO, so there is
no SR/TE ground and no RS ground (RS predicates are numeric-only
by the established convention; there is no range GO class to
predicate over). No Codex gate. Corpus v1–v70 files are FROZEN.
All v71 work lands as new files: `gen_corpus_v71.py`,
`corpus/parts_v71/`, `corpus/instances_v71/`,
`corpus/train_v71_additions.jsonl`,
`corpus/dev_v71_additions.jsonl`, `corpus/holdout_v71.jsonl`,
`corpus/BUILD_V71_LOG.md`, `corpus/manifest_v71_addendum.json`,
`verify_v71_holdout.py`, `verify_v71_iv.py`
(+ `verify_v71_common.py`).

Method is v69's, unchanged: facts ONLY from pyang (wide load via
`gen_corpus_v4.wide_facts`); verdicts ONLY from yangson against
the scoped library (`scoped-library.json`, 64 modules,
UNMODIFIED — blocker B1 stands: BGP/RIP PM-only). States are
built by the generic chain-driven builder (the v49/v53/v57/v59/
v61/v63/v65/v67/v69 pattern: each class carries its pyang schema
chain — containers/lists/keys, choice and case nodes elided in
instance JSON exactly as yangson expects — and states are built
by walking the chain, qualifying each node's JSON key iff its
defining module differs from its parent's). Intended labels
yangson disagrees with are DROPPED and reported, never relabeled.
Every batch is verified by fresh independent checker code
(`verify_v71_*.py`). PV is skipped (NO_RENDERER).

Baseline (verified 2026-12-04 by line count): corpus total
**104,977 train**, dev (incl. base) 4,697, holdouts total 10,903.
Coverage after v70 (strict, v3_coverage.py): **75,075 raw /
39,739 normalized** of 154,052 / 68,248 eligible (goal 77,026 raw
= 50%; 75,075 = 97.4% of the goal). This is a DEPTH tranche over
leaves already PM-evidenced (the object-group tree was PM-covered
in v5/v6), so coverage is expected to stay ~flat — the gain is
instance-family depth, reported as such.

## 1. Yangson arbitration probes (run pre-generation, 2026-12-04)

Candidate supply: the wide pyang facts under
`/native/object-group/` (transparent form) with a range or
enumeration type, no must/when, no union — the v61 §1 filter:
**43 candidates** measured, none pre-excluded (42 enumerations,
1 range leaf-list). All 43 were probed with
`gen_corpus.run_validator` (yangson, scoped library, unmodified):
131 instances in total (per class: both range-boundary bads or
the enumeration bad, plus valid values — range: low / high /
mid; enumeration: first two members — across the train context),
states built by the chain-driven builder with train-context key
dummies (list name EXP71A). **42 classes arbitrated exactly as
intended** (every bad rejected with an error citing the target
leaf node, every good accepted); **1 NO-GO**, excluded at plan
time (the NO_GO set in `gen_corpus_v71.py`):

- `/native/object-group/security/security-group/security-group/tags`
  — uint16 leaf-list, range 1..65535. Yangson DOES reject both
  boundary bads (0, 65536) with a YangTypeError range error and
  accepts all valids — but the rejection cites the node in
  leaf-list predicate form (`.../tags[.="0"]`), not the
  established `/tags}` node form the arbitration criterion (and
  every batch verifier since v53) requires, so the class does
  not arbitrate exactly as intended under the established check.
  Excluded at plan time per the v69 leaf-list precedent
  (`role-based/enforcement/vlan-lists`); no expected-node form
  was special-cased and no label was changed to rescue it.

SR/TE eligibility (the v49 §3 filter): the target leaf is a list
key in **all 42 GO classes** — those classes are IV-only here,
disclosed, not padded. No GO class has a choice/case node in its
chain. The single non-key class (tags) is the NO-GO above. The
SR/TE-eligible set is therefore **empty**: this tranche generates
no SR/TE batch. RS is likewise not generated: RS rules predicate
over numeric ranges only (the v38/v40/v42/v44 convention) and the
sole range class is NO-GO. Note the v61 plan §1 summary counted
object-group as 43 GO / 0 NO-GO with "only 1 plain"; the fresh
probe here counts 42 GO / 1 NO-GO and 0 SR/TE-eligible — the
differing class is the tags leaf-list, and "plain" in v61 meant
only "not an enumeration". The fresh probe governs.

GO classes (all under `/native/object-group`; type from pyang
wide facts, leaf must/when-free in every case; every class is
KEY-TARGET, IV-only). Enumeration classes share the probe shape
bads ['bogus-value'], valids = all members:

- `/native/object-group/geo/continents/continent` — enumeration
  {AF, AN, AS, EU, NA, OC, SA} (7 members)
- `/native/object-group/geo/countries/country` — enumeration of
  250 ISO country codes {ABW, AFG, AGO, AIA, ALA, ALB, AND, ANT,
  ARE, ARG, …} (250 members; the full member list is the pyang
  fact in the generator supply)
- `/native/object-group/knob/knob_option` — enumeration
  {check-nested-entry-dup, check-normal-entry-dup,
  expand-v6-ace-for-pd} (3 members)
- The remaining 39 GO classes are all port-operator leaves,
  enumeration {eq, gt, lt} (3 members each):
  `/native/object-group/service/tcp-conf/tcp/tcp-port-list-op/operator`;
  `/native/object-group/service/tcp-conf/tcp/tcp-src-dst-port-list-dst-op/source/dst-operator`;
  `/native/object-group/service/tcp-conf/tcp/tcp-src-dst-port-list-op/source/dst-operator`;
  `/native/object-group/service/tcp-conf/tcp/tcp-src-dst-port-list-op/source/src-operator`;
  `/native/object-group/service/tcp-conf/tcp/tcp-src-dst-port-list-src-op/source/src-operator`;
  `/native/object-group/service/tcp-conf/tcp/tcp-src-dst-range-port-list-op/source/operator`;
  `/native/object-group/service/tcp-conf/tcp/tcp-src-port-list-op/source/operator`;
  `/native/object-group/service/tcp-conf/tcp/tcp-src-range-dst-port-list-op/source/operator`;
  `/native/object-group/service/tcp-udp/tcp-udp-port-list-op/operator`;
  `/native/object-group/service/tcp-udp/tcp-udp-src-dst-port-list-dst-op/source/dst-operator`;
  `/native/object-group/service/tcp-udp/tcp-udp-src-dst-port-list-op/source/dst-operator`;
  `/native/object-group/service/tcp-udp/tcp-udp-src-dst-port-list-op/source/src-operator`;
  `/native/object-group/service/tcp-udp/tcp-udp-src-dst-port-list-src-op/source/src-operator`;
  `/native/object-group/service/tcp-udp/tcp-udp-src-dst-range-port-list-op/source/operator`;
  `/native/object-group/service/tcp-udp/tcp-udp-src-port-list-op/source/operator`;
  `/native/object-group/service/tcp-udp/tcp-udp-src-range-dst-port-list-op/source/operator`;
  `/native/object-group/service/udp-conf/udp/udp-port-list-op/operator`;
  `/native/object-group/service/udp-conf/udp/udp-src-dst-port-list-dst-op/source/dst-operator`;
  `/native/object-group/service/udp-conf/udp/udp-src-dst-port-list-op/source/dst-operator`;
  `/native/object-group/service/udp-conf/udp/udp-src-dst-port-list-op/source/src-operator`;
  `/native/object-group/service/udp-conf/udp/udp-src-dst-port-list-src-op/source/src-operator`;
  `/native/object-group/service/udp-conf/udp/udp-src-dst-range-port-list-op/source/operator`;
  `/native/object-group/service/udp-conf/udp/udp-src-port-list-op/source/operator`;
  `/native/object-group/service/udp-conf/udp/udp-src-range-dst-port-list-op/source/operator`;
  `/native/object-group/v6-service/tcp-conf/tcp/tcp-src-dst-port-list-op/source/dst-operator`;
  `/native/object-group/v6-service/tcp-conf/tcp/tcp-src-dst-port-list-op/source/src-operator`;
  `/native/object-group/v6-service/tcp-conf/tcp/tcp-src-dst-range-port-list-op/source/operator`;
  `/native/object-group/v6-service/tcp-conf/tcp/tcp-src-port-list-op/source/operator`;
  `/native/object-group/v6-service/tcp-conf/tcp/tcp-src-range-dst-port-list-op/source/operator`;
  `/native/object-group/v6-service/tcp-udp/tcp-udp-src-dst-port-list-op/source/dst-operator`;
  `/native/object-group/v6-service/tcp-udp/tcp-udp-src-dst-port-list-op/source/src-operator`;
  `/native/object-group/v6-service/tcp-udp/tcp-udp-src-dst-range-port-list-op/source/operator`;
  `/native/object-group/v6-service/tcp-udp/tcp-udp-src-port-list-op/source/operator`;
  `/native/object-group/v6-service/tcp-udp/tcp-udp-src-range-dst-port-list-op/source/operator`;
  `/native/object-group/v6-service/udp-conf/udp/udp-src-dst-port-list-op/source/dst-operator`;
  `/native/object-group/v6-service/udp-conf/udp/udp-src-dst-port-list-op/source/src-operator`;
  `/native/object-group/v6-service/udp-conf/udp/udp-src-dst-range-port-list-op/source/operator`;
  `/native/object-group/v6-service/udp-conf/udp/udp-src-port-list-op/source/operator`;
  `/native/object-group/v6-service/udp-conf/udp/udp-src-range-dst-port-list-op/source/operator`.

Split-balance note: the country enumeration has 250 members, so
its IV cases are subgrouped for the group-ordered split
(scenario groups of 5 consecutive cases, the v4 `g{n//3}`
precedent at a larger grain) instead of one 252-record group;
all other classes keep one scenario group per class (v69 form).

## 2. Reservations (holdout first)

Train key-dummy contexts: names EXP71A / EXP71B / EXP71C,
process-id dummy 1–3, ip 10.2.2.2 / 10.2.2.3 (the generic
`_dummy_for`/`_key_dummies` logic fills each list key from its
pyang type). Holdout-v71 is generated BEFORE any train part, from
NEW reservation material only: name HOLD71OG, pid 7100, ip
10.97.0.1, plus the disjoint holdout value pools of the v61
`_values_for` pattern (enumeration classes: bad
"not-a-real-value", first member as valid). Every GO class has a
name-keyed list ancestor (geo / service / v6-service lists), so
every holdout state carries the HOLD71OG name — except the knob
class, whose only list is keyed by the target leaf itself: its
states are context-invariant, so its holdout disjointness rests
on the disjoint bad value plus the zero-prompt-overlap gate, and
any colliding train case is deduped against the holdout (the
v69 context-invariant pattern, gated in-generator: any holdout
prompt colliding with a prior file aborts the build;
independently verified). Reserved holdout pools from earlier
tranches (the 20,220 reserved-list interface facts, the 2,300
reserved-hash non-interface facts) stay holdout-only and are NOT
used here — holdout-v71 reservations are fresh v71 material.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v71** — IV from the §2 reservations only, split
   `held_out_v71`, zero prompt overlap against every v1–v70
   file, gated in-generator.
2. **IV object-group** — the §1 GO classes, each with matched
   train-context cases (enumeration: bad + all members, split
   across two contexts per the v69 pattern; there are no range
   GO classes).
3. **Finalize** — additions assembly, manifest_v71_addendum with
   strict coverage before/after, BUILD_V71_LOG completion, git
   freeze check on v1–v70 files.

Every batch: generate → yangson arbitration (validate4, drops
reported never relabeled) → prompt dedupe → independent
verification (fresh checker per batch) → BUILD_V71_LOG.md entry →
commit, direct to main. No "Co-Authored-By: Muse" trailer.
Publishing: push to origin + coverage Pages refresh is authorized
(Avinash, 2026-12-02); the slm.aag1091.com public-log clone is NOT
touched in this tranche. Hugging Face publishing still waits.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson library
  → PM-only. The same absence holds for EIGRP, NHRP,
  Cisco-IOS-XE-ip and Cisco-IOS-XE-umbrella (v61 §1). Library
  unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v71

With v71 the object-group tree has IV depth over all 42
yangson-arbitrable classes probed in §1 — the last subtree named
in the v61 plan §1 probe session. Next frontiers: cross-family
compositions or new arbitrable ground. Training stays held until
Avinash says run it; the future run's base model is NOT Qwen (US
model, "Thinking Systems Inkling 2 Mini", name as he stated it).
