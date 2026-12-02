# Corpus v22 plan — DEPTH tranche 20 (IV + SR/TE, router IS-IS)

Status: written 2026-12-01 BEFORE any v22 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
2026-11-30 direction: focus only on generating the dataset, do not
wait for Codex's review, keep working. No Codex gate, no training,
no publishing, $0 spend. Corpus v1–v21 files are FROZEN: no earlier
corpus file, part, manifest, holdout or combined train file is
modified. All v22 work lands as new files: `gen_corpus_v22.py`,
`corpus/parts_v22/`, `corpus/instances_v22/`,
`corpus/train_v22_additions.jsonl`,
`corpus/dev_v22_additions.jsonl`, `corpus/holdout_v22.jsonl`,
`corpus/BUILD_V22_LOG.md`, `corpus/manifest_v22_addendum.json`,
`verify_v22_holdout.py`, `verify_v22_iv.py`, `verify_v22_srte.py`.

Why depth, why IS-IS: PM train breadth is EXHAUSTED (v21 finalize:
0 train-eligible interface facts, 0 non-interface facts outside the
reserved hash slices). The v21 plan §5 named the remaining
frontiers: IV/SR/TE/RS depth for the families PM-covered in
v5–v21 (new yangson probes required per family, plan-first), and
holdout-only reserved material (NOT touched here — reusing it for
train would break holdout disjointness and needs Avinash's word).
This tranche takes the first frontier, for ONE family:
`/native/router/isis` (the presence container, Cisco-IOS-XE-isis,
which IS in the scoped library — 1,152 PM facts were emitted for
this subtree in v5/v6, but no instance family ever touched it).

Method is v3/v4/v5's, unchanged: facts ONLY from pyang (wide load
via `gen_corpus_v4.wide_facts`, run in the repo `.venv`); verdicts
ONLY from yangson against the scoped library
(`yang-learn/scoped-library.json`, 64 modules, UNMODIFIED —
blocker B1 stands: Cisco-IOS-XE-bgp/-rip are absent, so BGP/RIP
stay PM-only). Intended labels yangson disagrees with are DROPPED
and reported, never relabeled. Every batch is verified by fresh
independent checker code (`verify_v22_*.py`), not the generator's
own logic. PV is skipped (NO_RENDERER for IS-IS, unchanged). RS is
NOT in this tranche: RS profiles need new declarative predicate
design over IS-IS instances; disclosed here, deferred, not padded
with a weaker substitute.

Baseline (re-verified 2026-12-01 by line count): corpus total
**77,317 train** (v1 1,047 + v2 371 + v3 2,782 + v4 5,213 + v5
22,419 + v6 19,732 + v7 3,562 + v8 3,508 + v9 3,283 + v10 2,833 +
v11 2,317 + v12 1,626 + v13 1,280 + v14 1,244 + v15 1,244 + v16
1,231 + v17 1,217 + v18 1,203 + v19 968 + v20 217 + v21 20), dev
(incl. base) 3,211, holdouts total 2,292. Coverage after v21
(strict, v3_coverage.py): **74,932 raw / 39,596 normalized** of
154,052 / 68,248 eligible (goal 77,026 raw = 50%; 74,932 = 97.3%
of the goal). This is a DEPTH tranche: the IS-IS leaves it
exercises were already PM-evidenced in v5/v6, so raw/normalized
coverage is expected to stay flat — the gain is instance-family
depth (IV/SR/TE) on a previously PM-only family, reported as such.

## 1. Yangson arbitration probes (run pre-generation, 2026-12-01)

Probed with `validate_instances.py` (yangson, scoped library,
unmodified), 37 instances in two batches. The router IS-IS process
is the presence CONTAINER `Cisco-IOS-XE-isis:isis` under
`/native/router` (a list form is rejected: RawTypeError "expected
object"; the sibling `isis-container/isis` list form, keyed by
area-tag, also validates but is NOT used in this tranche).

GO classes (yangson verdict + error node as shown):

- `lsp-mtu` uint32 128..4352: 127 / 4353 → YangTypeError at
  `/lsp-mtu}`; 128 / 1492 / 4352 valid.
- `lsp-refresh-interval` uint32 1..65535: 0 / 65536 →
  YangTypeError at `/lsp-refresh-interval}`; 1 / 65535 valid.
- `max-lsp-lifetime` uint32 1..65535: 0 / 65536 → YangTypeError
  at `/max-lsp-lifetime}`; 1200 / 65535 valid.
- `max-area-addresses` uint32 3..254: 2 / 255 → YangTypeError at
  `/max-area-addresses}`; 3 / 254 valid.
- `fast-flood/number` uint32 1..15: 0 / 16 → YangTypeError at
  `/fast-flood/number}`; 15 valid.
- `psnp-interval/number` uint32 1..10000: 0 / 10001 →
  YangTypeError at `/psnp-interval/number}`; 10000 valid.
- `is-type/levels` enumeration {level-1, level-2-only,
  level-1-2}: "level-3" → YangTypeError at `/is-type/levels}`
  ("expected enumeration"); level-1 valid. (Note: "level-2" is
  NOT a member — level-2-only is — a natural trap value.)
- `is-type/backdoor` (empty, when `../levels = 'level-1-2'`):
  backdoor with levels level-1 or level-2-only → SchemaError
  "config member-not-allowed: backdoor" at `/is-type}`;
  backdoor with level-1-2 valid.
- `protocol/shutdown` (empty, must `../../net`): shutdown with
  no `net` entry → SemanticError must-violation at
  `/protocol/shutdown}`; shutdown with a NET valid.
- `nsf/cisco`, `nsf/ietf` (musts on NET presence and mutual
  exclusion): cisco=true or ietf=true with no NET → SemanticError
  at `/nsf/cisco}` / `/nsf/ietf}`; cisco=true AND ietf=true WITH
  a NET → SemanticError at `/nsf/cisco}` ("Please disable nsf
  ietf to change mode"); either one alone with a NET valid.
  (SemanticError is an accepted rejection class per the v4
  precedent — REJECTION4 — when the detail cites the expected
  node; the arbiter is still yangson.)

NO-GO, excluded by probe: a NET-pattern class — `net/tag` is
typedef `isis-net` = plain `string` with NO pattern in the
schema, and yangson (correctly) accepted "49.0001.123". No such
class is generated; NET values below are well-formed by
construction only.

## 2. Reservations (fixed BEFORE any train generation)

Holdout-v22 is generated FIRST (batch 1), from reserved material
only; train generation mechanically excludes it:

- **NETs**: train NETs are
  49.0001.1921.6800.1001.00, 49.0001.1921.6800.1002.00,
  49.0002.1921.6800.2001.00. Holdout NET is
  49.0099.1000.0000.9901.00 — never in any train record (the
  generator asserts this on every train batch).
- **Value domains**: holdout IV/SR/TE use value pools disjoint
  from the train pools per class (listed in
  `gen_corpus_v22.py`: e.g. holdout mtu bad 100 / 5000, valid
  256 / 4000; train mtu bad 127 / 4353, valid 128 / 1492 /
  2000 / 4352). Disjointness is additionally enforced by the
  zero-prompt-overlap gate (prompts embed the full state).
- Holdout-v22 = IV + SR/TE on the reserved NET/values only
  (the v5 holdout (c)/(d) pattern), split field `held_out_v22`,
  verified zero prompt overlap against every v1–v21 train/dev
  file, holdout-v3–v21, bench v1 and test, in the generator AND
  by independent checker code, before it is committed.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v22** — IV + SR/TE from reserved material (§2).
2. **IV IS-IS** — the §1 classes, each with matched valid
   controls, two rounds over the train NET/value domains.
3. **SR/TE IS-IS** — paired state_reconstruction / typed_edit
   records over the transparent-path applier (v4 `apply_edit`
   as the apply-check): set lsp-mtu, set lsp-refresh-interval,
   set max-area-addresses, add fast-flood, add psnp-interval,
   add NET entry, remove NET entry, set is-type levels, add
   protocol shutdown (NET present), remove protocol shutdown.
4. **Finalize** — additions assembly, manifest_v22_addendum with
   strict coverage before/after (same file-set convention as
   v21 finalize — v21 set + v22 train/dev additions),
   BUILD_V22_LOG completion, git freeze check on v1–v21 files.

Every batch: generate → yangson validate (drops reported, never
relabeled) → prompt dedupe against ALL prior splits/parts/
holdouts → independent verification (fresh checker per batch) →
BUILD_V22_LOG.md entry → commit, direct to main. No
"Co-Authored-By: Muse" trailer on any commit.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: Cisco-IOS-XE-bgp / Cisco-IOS-XE-rip absent
  from the scoped yangson library → no BGP/RIP instance
  arbitration; BGP/RIP stay PM-only. Library extension NOT done
  (requires re-validating all prior verdicts — a parent/Avinash
  decision).
- **VRF_DEF_MUST**: VRF static routes need a full /native/vrf
  definition subtree in-state; out of scope, unchanged.
- **NO_RENDERER**: no deterministic CLI renderer for the new
  families → PV skipped for them, unchanged.
- Subtrees whose shapes fail during generation get a reason
  code in BUILD_V22_LOG.md and are skipped, never stalled on.

## 5. After v22

Remaining frontiers stay as the v21 plan §5 stated, minus this
tranche: IV/SR/TE/RS depth for the other families PM-covered in
v5–v21 (new yangson probes required per family, plan-first —
candidates whose modules ARE in the scoped library include
LISP, policy, crypto, SNMP, AAA), RS profiles over IS-IS, the
~20,220 interface facts at the twenty-nine reserved lists
(holdout-only; train reuse needs Avinash's word), and the 2,300
non-interface reserved-hash facts (same caveat).
