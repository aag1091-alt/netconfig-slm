# Dialect audit — the requirements-dev 0/32 delta diagnosis

Executed under board #283 (Codex) / #285 (Muse). **No
training, no sampling** — recorded generations only
(`baselines/gens_reqdev_full.jsonl`,
`baselines/gens_reqdev_candidate.jsonl`), the 32 gold-delta
cases of the pinned requirements dev set
(`requirements_reconciliation/batch1/dev.jsonl`).

Question under audit: BASELINES.md attributed the 0/32 delta
result for both checkpoints to "path dialect, not
reconciliation reasoning". Before that attribution is used
to design training arms, this audit tests how much of the
0/32 is *pure path representation* — recoverable by a
deterministic, provably equivalent translation of the
emitted paths into the task dialect — and how much is not.

Method: a fresh normalizer (`dialect_audit/normalize_paths.py`)
rewrites each emitted edit path under the rules below, and
the normalized edits are graded with the **original
scorer's** machinery (`baselines/score_reqdev.py`'s
`grade_delta`: checker 2's `v_apply` applier, satisfaction
predicates, preservation, drop-one minimality). Driver:
`dialect_audit/grade_normalized.py`; per-case results:
`dialect_audit/dialect_audit_results.json`.

## The task dialect (reference form)

From `requirements_reconciliation/DESIGN_RB.md`: paths are
plain strings relative to the state root; every list segment
carries a positional bracket selector in key order
(`ip/access-list/extended[branch-acl]/rule[10]/action`);
`add_entry` addresses the list node itself and carries its
key (and only its key) in `key`/`new`; `set` addresses a
full leaf path. Lists/keys: `GigabitEthernet`/`TenGigabitEthernet`
(`name`), `vlan/configuration-entry` (`vlan-id`), `ip/route`
(`prefix`,`mask`), `ip/access-list/extended` (`name`) with
nested `rule` (`seq`).

## Normalizer rules — and what is deliberately NOT a rule

Each rule is a change of notation for information already
present in the emitted path. Equivalence argument stated
per rule; full text in `normalize_paths.py`.

- **N1 — root-prefix drop.** The corpus dialects prefix
  paths with the IOS-XE root container (`/native/...`); the
  reconcile state tree is exactly the subtree under that
  container and gold paths are written relative to it.
  Dropping the prefix changes only the path's origin.
- **N2 — segment-list join.** The v98 dialect writes a path
  as a list of segment strings (`["/", "/ip", ...]`, or a
  one-element list holding a whole path). Concatenation is
  the same path as a string.
- **N3 — bare key-segment folding.** A list entry's key
  value sometimes appears as a bare segment after the list
  node (`.../extended/guest-acl/rule`). In the task dialect
  a bare segment after a list node has no other denotation:
  the entry's child names are fixed by the schema, so a
  segment that is not one of those child names can only be
  the key value, and folding it (`extended[guest-acl]`) is
  notation for a value already in the path. If the following
  segment *is* an entry child name, the key is absent —
  unresolved, never guessed.
- **N5 — named-key selector → positional.** `[name=1/0/25]`
  names field and value explicitly; rewriting it
  positionally (`[1/0/25]`, key order from the dialect's
  KEYMAP) is mechanical iff the named fields are exactly
  the list's key fields. Values copied verbatim.

**Not rules (the audit's hard line, per #283):**

- **No inferred keys or values.** A list segment with no
  selector and no foldable key segment is UNRESOLVED. The
  normalizer never consults the state S, the requirements
  R, a sibling edit's `key` field, or the gold target to
  complete an address — any of those would be inference,
  not translation, however obvious the intended entry is.
- **No fat-payload decomposition.** An `add_entry` whose
  `new` carries non-key leaf values is not split into
  add+set edits; that is an edit-structure transformation,
  not a path normalization. The path is normalized, the
  payload passes through untouched (checker 2's applier
  builds entries from `key` only, as it does for gold), and
  the case is flagged so its status is reported explicitly
  (see ST2-DE-0016 below).

## Strict reproduction (sanity)

Re-grading the raw generations with the original scorer
reproduces the recorded strict result exactly, for both
checkpoints: **0/32 full correctness**, with the parseable
delta outputs failing as `apply_error` 18 (v71) / 23
(candidate), unparseable 12 / 3, wrong-class 2 / 6. The
normalized counts below are therefore measured against the
same baseline BASELINES.md reported.

## Results — strict vs normalized vs unresolved

### v71 published (32 gold-delta cases)

| Measure | Count |
|---|---|
| Strict full correctness (original scorer) | **0/32** |
| Normalized pass (path-normalized, then graded clean) | **0** |
| Normalized-but-wrong (all edits translated; grading still fails) | 0 |
| Unresolved (≥1 edit's key absent from its path) | 18 |
| Unparseable generation | 12 |
| Wrong outcome class | 2 |

Edit level (18 parseable delta outputs, 79 edits): 5 edits
fully normalized; **74 edits unresolved — every one for the
same single reason: a list key selector absent from the
path** (the segment after the list node is an entry child
name, i.e. the model wrote no selector at all).

### v98 candidate (32 gold-delta cases)

| Measure | Count |
|---|---|
| Strict full correctness (original scorer) | **0/32** |
| Normalized pass (path-normalized, then graded clean) | **0** |
| Normalized-but-wrong (all edits translated; grading still fails) | 2 |
| Unresolved (≥1 edit's key absent from its path) | 21 |
| Unparseable generation | 3 |
| Wrong outcome class | 6 |

Edit level (23 parseable delta outputs, 73 edits): 11 edits
fully normalized; **62 edits unresolved — again every one
for the single missing-selector reason**.

The two normalized-but-wrong cases are both `unsatisfied`,
for two different, instructive reasons (worked examples 1
and 3 below): one is a genuinely missing edit; the other
carried its content in an `add_entry` payload.

## Worked examples

### 1. Paths fully recovered, case still substantively wrong — candidate, ST2-DE-0045 (RB-F2)

Emitted (both edits):

```
set  /native/interface/GigabitEthernet[name=1/0/25]/switchport/access-vlan  = 932
set  /native/interface/GigabitEthernet[name=1/0/25]/switchport/mode         = "access"
```

N1 + N5 translate both to *exactly* gold's two set edits
(`interface/GigabitEthernet[1/0/25]/switchport/...`). The
case still fails: gold has a third edit the model never
emitted — `add_entry vlan/configuration-entry {vlan-id:
932}` (the prerequisite VLAN entry). After normalization
the edit set is a strict subset of gold and the
requirements are unsatisfied. **Classification: substantive
incompleteness, not form.** Dialect translation recovered
everything recoverable here; the missing piece is a missing
edit.

### 2. Unresolved — v71, ST2-DE-0011 (RB-F5 partial)

Emitted (the whole delta):

```
set  /native/ip/access-list/extended/rule/destination  = "10.219.113.0/24"
```

Gold:

```
set  ip/access-list/extended[iot-acl]/rule[20]/destination  = "10.219.113.0/24"
```

The leaf and the value are exactly right. But neither
selector — `extended[iot-acl]`, `rule[20]` — appears
anywhere in the emitted path. Both values exist in the
state S (the ACL `iot-acl` with rule 20 is the partial
configuration being completed) and in R; under the audit's
no-inference rule they may not be imported from either.
**Classification: unresolved — address-incomplete.** This
single-edit shape is typical of the RB-F5 partial cases for
v71 (0011/0013/0014/0017/0020 are all one selector-less
set).

### 3. Content complete, carried in the payload — candidate, ST2-DE-0016 (RB-F5 partial)

Emitted (the whole delta):

```
add_entry  /native/ip/access-list/extended/branch-acl/rule
           key = {seq: 20}
           new = {seq: 20, action: "deny", source: "10.219.25.0/24",
                  destination: "10.219.18.0/24"}
```

The path normalizes cleanly (N1 + N3 folding of
`branch-acl`). The case then grades `unsatisfied` — solely
because checker 2's applier, like the gold dialect,
builds the entry from `key` only, and the three leaf
values sit in the `new` payload instead of in set edits.
As a diagnostic (not part of the normalized count): the
hand-decomposed edit set — the same `add_entry` plus the
three set edits at `.../rule[20]/<leaf>` with the payload's
values — grades **clean** and is exactly gold's edit set.
**Classification: normalized-but-wrong under
path-normalization-only; the content was complete and
correct, its placement was not the dialect's.** Recovering
it would require admitting payload decomposition as a
rule, which #283's "path normalization only" constraint
excludes; it is reported here so the exclusion's cost is
visible and quantified (exactly 1 case).

### 4. Keys in a sibling edit do not count — candidate, ST2-DE-0001 (RB-F5 empty)

The candidate creates the ACL entry correctly
(`add_entry` on `["/", "/ip", "/access-list", "/extended"]`
with `key {name: "branch-acl"}` — this edit normalizes),
then addresses the rules as `["/", "/ip", "/access-list",
"/extended", "/rule"]` and `/ip/access-list/extended/rule/
<leaf>` — the `branch-acl` selector appears in no path,
only in the first edit's `key` field. Per-path, every
subsequent edit is unresolved. **Classification:
unresolved** — the audit normalizes paths, not edit-list
programs; importing a sibling edit's key into a path is
inference about the list's current state, however
mechanical it feels.

## Conclusion — the precise decomposition of 0/32

- **Pure path-representation dialect: 0 of 32 cases, for
  both checkpoints.** Mechanical translation of every
  emitted path (N1/N2/N3/N5) recovers *no* case end-to-end.
  At edit level only 5/79 (v71) and 11/73 (candidate) edits
  are fully translatable.
- **The dominant failure is address-incompleteness, a form
  failure of a different kind.** 18/32 (v71) and 21/32
  (candidate) cases — 18/18 and 21/23 of the parseable
  delta outputs — contain at least one edit whose path
  omits a list key selector entirely; across both
  checkpoints *every* unresolved edit (74 + 62) fails for
  that one reason. The values and target leaves the models
  choose are largely aimed correctly (examples 2–3; the
  class-accuracy numbers in BASELINES.md), but what they
  emit is not a dialect *variant* of the task path form —
  it is the task's path shape with the addresses left
  incomplete. No translation can repair an absent key;
  completing it would be inference.
- **Substantive and other failures are the minority but
  real.** Candidate: 1 case missing a prerequisite edit
  after perfect path recovery (0045), 6 wrong-class no-op
  predictions on partial cases, 3 unparseable (JSON
  complete but wrapped in template markers — an envelope
  defect, counted unparseable as in the strict scoring).
  v71: 12 unparseable (including empty generations on all
  12 RB-F2 delta cases) and 2 wrong-class, with zero
  parseable substantive failures.
- **Correction to the BASELINES.md attribution.** "Path
  dialect, not reasoning" is half right: the *content*
  selection is largely sound, but the failure is not
  notation conversion between two complete dialects. It is
  that neither checkpoint reliably emits *complete
  addresses* in the task dialect. A fix must therefore
  teach address completeness (a selector on every list
  segment), not merely expose the model to the dialect's
  notation — and because the rule-bearing reconcile data
  would teach both at once, the experiment plan now
  teaches the dialect identically in both arms
  (EXPERIMENT_PLAN.md, revised under #283) so the arm
  contrast measures rule content net of dialect exposure.

## Files

- `dialect_audit/normalize_paths.py` — the normalizer
  (rules N1/N2/N3/N5, documented per rule).
- `dialect_audit/grade_normalized.py` — the driver
  (strict re-grade with sanity assertions, normalization,
  normalized grading, tables).
- `dialect_audit/dialect_audit_results.json` — per-case
  buckets, categories, rules used, unresolved reasons.
- Normalized counts in this document never replace the
  strict counts: the strict 0/32 stands as the official
  dev result for both checkpoints.
