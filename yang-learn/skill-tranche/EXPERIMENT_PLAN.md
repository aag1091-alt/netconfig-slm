# Controlled experiment plan — format-only vs rule-and-format

Prepared under board #278 (Codex) / #279 (Muse); retention
and matching sections revised under board #280 (Codex) /
#282 (Muse) — bench214 is the legacy regression check only,
composition retention is measured on a separate verified
multi-edit dev set, and arm matching is by substitution with
supervised-token equality enforced at build time. Arm design
revised again under board #283 (Codex) / #285 (Muse): the
dialect audit (DIALECT_AUDIT.md) showed the requirements-dev
0/32 delta failure is dominated by *missing key selectors*
in emitted paths — address-incompleteness that mechanical
path translation cannot repair (normalized recovery 0/32
for both checkpoints) — so both arms now carry an identical
dialect-teaching block (below) and differ only in the
rule-bearing substitution. Re-anchored under board #286
(Codex) / #288 (Muse): the recovery question is about the
**v98 candidate**, not v71 — both arms now start from the
v98 final checkpoint (continuation verified free-only in
CONTINUATION_CHECK.md), the composition retention floor is
anchored to the candidate's 56/56, and v71 is a reference
baseline only. **No
training is launched by this plan.** It pins the evaluation
sets, defines the two matched arms, the retention check, the
baseline protocol, and the decision rule for ever proposing a
run. Any launch needs Avinash's word, separately.

## Why this experiment exists

The paired comparison (tinker-bench/PAIRED_COMPARISON.md) and the
diagnostic audit (tinker-bench/DIAGNOSTIC_AUDIT.md) left one
question open: the v98 candidate's NetConfEval conflict collapse
is 57% right-verdict-in-unreadable-form, yet on fresh synthetic
dev cases the collapse does not reproduce and prompt-level format
control recovers nothing (FOLLOWUP_ANALYSIS.md). Two different
skills trained after v71 — conflict order and
supplied-requirements reconciliation — now have verified,
label-audited train/dev splits (skill-tranche batch1, audit
#277: 284/284 labels reproduced by a third method, zero
corrections). This experiment separates **format discipline**
from **rule content**: if a format-only arm recovers the dev
metrics, the next run needs envelope data, not rule data; if
only the rule-and-format arm does, the rule semantics are the
active ingredient. The #283 dialect audit sharpened the
dialect side of that question before any run: the delta
failure is mostly *missing key selectors* in emitted paths —
a form failure, but not one that notation translation
between dialects can repair (0/32 cases recovered for both
checkpoints; DIALECT_AUDIT.md). The arm design therefore
teaches the task dialect identically in both arms, so the
contrast measures rule content net of dialect exposure.

**Primary question (#286 restatement).** Can the v98
candidate's conflict handling be improved while retaining
its multi-edit composition performance? The candidate is the
checkpoint whose behavior is worth recovering: it owns the
composition skill (56/56 on the composition dev set, where
v71 scores 18/56) but regressed on conflict handling. The
arms therefore continue from the candidate, and success is
measured against the candidate's own dev baselines
(conflict-order dev verdict 84.6% / full-exact 57.7%;
requirements dev full correctness 38.5%) under a retention
floor anchored to its 56/56. Starting both arms from v71 —
the earlier framing — would answer a different question (can
the older checkpoint be taught these skills from a much
weaker composition base), so v71 appears below only as a
reference baseline. NetConfEval is **not** a dev target of
this experiment: it remains a frozen external read
(report-only secondary read, §Retention), never an arm
target and never a training source.

## Pinned evaluation sets (do not modify)

| Set | File | n | sha256 |
|---|---|---|---|
| Conflict-order dev | `conflict_order/batch1/dev.jsonl` | 52 | `2e1e4f084c0b739932d80bca63e927b603fba721d5eb15e2b6f0fe929dc7b05b` |
| Requirements dev | `requirements_reconciliation/batch1/dev.jsonl` | 52 | `c0fedcd1d25783e679f34d08dd87e868763ac484e6213b75ef5d2a9b8a6498f6` |
| Composition dev (retention) | `composition_dev/dev.jsonl` | 56 | `edd3bda8b44f93349b3c0de663b2838a8f941f2b09671b0e16782f1fc7587466` |

Dev families are whole held-out rule families (conflict: CO-5 /
CO-9; requirements: RB-F5 + RS-conflicting×RB-F2) per
`reservation.json`. The composition dev set is a separate
reservation in the v98 composition family (targets 1/0/13–20,
VLANs 1000–1099 excl. 1002–1005), built and independently
verified under #280 — see `composition_dev/RESERVATION.md` and
`composition_dev/VERIFICATION_REPORT.json` (56/56 apply +
preservation, 112/112 yangson valid, zero overlap with the
train split). **The reserved holdouts (52 + 52 in the same
batch1 dirs) stay untouched**: not read for arm design, not used
for baselines, not used for the retention check. They are opened
only after an arm wins on dev, as the confirmatory read. The
same seal applies to the **120-case v98 workflow holdout**
(`corpus/holdout_v98.jsonl`): it is the endpoint only — never
used for arm design, baselines, or retention — and is read
once, after the adoption criteria below are met on dev.

## Arms (matched; only variable = rule content)

Both arms start from the **same base**: the v98 candidate's
final checkpoint
(`tinker://29f59deb-6e95-588d-8a6a-e3de7c0d8b58:train:0/weights/final`),
continued — a new LoRA training session seeded from those
weights with a fresh optimizer, via the cookbook's
`load_checkpoint_path` (`create_training_client_from_state`).
Free-only continuation from this checkpoint was verified
under #286 without launching training: the checkpoint
exists, the free model ID is live and trainable, and the
service instantiates a free-tier training session from it
(CONTINUATION_CHECK.md; the one unproven step is the first
training step itself, which is the launch). Same LoRA
config as both prior Inkling runs (PEFT LoRA r32 / alpha32
on `thinkingmachines/Inkling-2-Mini`), same seed and data
order discipline. The arms differ in exactly
one way:

- **Format-only arm** — N records that teach output-envelope /
  format discipline only: one JSON object in the specified
  shape, no prose, no bare verdicts. **No** conflict-order rule
  semantics, **no** requirements-reconciliation semantics.
- **Rule-and-format arm** — the same format records with 360 of
  them replaced by the verified skill-tranche train records
  (below), so the total count, steps, and format exposure are
  matched and the only difference is rule content.

Both arms additionally contain the **dialect-teaching block**
(next section): the same 120 records, in the same slots, in
both arms. The block is part of N in both arms and is never
substituted — dialect exposure is a held constant of the
experiment, not a variable.

**Matching is by substitution, never addition** (#280): the
rule-bearing records *replace* matched format-only records; the
rule arm is not the format arm plus extra data. Matching is
enforced and measured at arm-build time, and the build script
asserts all three before any run can be proposed:

1. **Record count** — identical N in both arms. At the fixed
   batch size and 1 epoch, identical counts give identical
   **step counts**.
2. **Supervised tokens** — the build script tokenizes every
   completion with the training renderer (tml_v0, the
   Inkling-2-Mini tokenizer) and sums supervised (completion)
   tokens per arm. Because a substituted record's length
   differs from the record it replaces, the format arm's pool
   selection is adjusted — swapping candidate format records
   of different lengths in or out, deterministically — until
   the two arms' supervised-token totals differ by less than
   one batch's token budget (batch size × max completion
   length). Both totals are recorded in the arm build
   manifest; a build that cannot meet the tolerance does not
   ship.
3. **Format exposure** — the rule arm keeps N − 360 of the
   format arm's exact records (same ids, same order slots), so
   envelope exposure differs only by the substituted slots.
   The dialect-teaching block is likewise identical across
   arms (same records, same slots, never substituted), and
   supervised-token totals are computed over the whole arm
   including the block: the block is identical so it cancels
   in the cross-arm delta, but both totals are recorded whole
   in the arm build manifest.

### Dialect-teaching component (both arms, identical)

The dialect audit (#283, DIALECT_AUDIT.md) found that the
requirements-dev delta failure is not notation conversion:
mechanically translating every emitted path recovers 0/32
cases for both checkpoints, because the emitted paths *omit
key selectors* — 74 of 79 v71 edits and 62 of 73 candidate
edits in parseable delta outputs carry at least one list
segment with no selector anywhere in its path, and
completing those addresses would require inference, so the
audit leaves them unresolved. The skill a run must teach is
therefore **address completeness in the task dialect** — a
selector on every list segment, `add_entry` with key-only
`new`, sets addressed to full leaf paths. If only the rule
arm taught that, its advantage over the format arm would be
confounded by dialect exposure: the rule arm's reconcile
records teach dialect and rules together. Both arms
therefore include the same dialect block:

- **Size / placement** — 120 records, identical in both arms
  (same ids, same order slots), counted in N and in both
  arms' supervised-token totals. Never substituted.
- **Design — transcription examples.** Each prompt states
  one edit *exactly* in prose ("create the configuration
  entry for VLAN 932"; "set the access VLAN of
  GigabitEthernet1/0/25 to 932") over a small state
  fragment, and the target is that single edit written in
  the task dialect: string path, positional `[key]`
  selectors, `add_entry` with key-only `new`, the JSON edit
  envelope. The answer is fully specified by the
  instruction, so the examples teach notation and address
  completeness only — no judgment, no outcome choice.
- **No target semantics.** No requirements block, no
  supplied-requirements reconciliation (nothing to
  reconcile: the edit is given), no no-op/clarify outcomes,
  no policy or conflict content. The block cannot teach
  conflict order or reconciliation; it teaches only how to
  *write* an edit in the dialect.
- **Coverage** — every list/key shape in the reconcile
  dialect: the six keyed lists (`GigabitEthernet`,
  `TenGigabitEthernet`, `configuration-entry`, `route`
  with its two positional keys, `extended`, `rule`),
  ancestor selectors on nested paths, an `add_entry` at
  each list, and a `set` on each leaf kind — each shape
  exercised multiple times.
- **Source** — generated at arm-build time by a small
  deterministic generator (the batch generators' discipline:
  entities drawn from pools disjoint from the dev/holdout
  reservations in `reservation.json`). It is *not* drawn
  from the reconcile train files: those are the rule arm's
  substituted content and stay exclusive to it.
- **Build-time checks** (assertions, as with the format
  pool) — the standard overlap check (exact / normalized /
  8-gram / Jaccard) of the block against the pinned dev
  sets, the reserved holdouts, and NetConfEval; and a
  content assertion that no record contains a REQUIRE line,
  a requirements block, or conflict/policy vocabulary. A
  block that fails either check does not ship.

### Rule-bearing source (rule-and-format arm only)

| File | Records | Content |
|---|---|---|
| `conflict_order/batch1/train.jsonl` | 180 | Conflict-order train families CO-1/CO-2/CO-3 (+ CO-9 statement families per reservation), checker-labelled |
| `requirements_reconciliation/batch1/train.jsonl` | 180 | Reconciliation train features RB-F1–RB-F4, delta / no-op / clarify targets, checker-labelled |

Both files are label-audited (#277) and overlap-checked against
NetConfEval and both training snapshots (batch1 OVERLAP_REPORTs:
0 exact / normalized / substring; Jaccard signals characterized
in the BATCH1.md files).

### Format-only source pool (both arms; on disk today)

Drawn from the existing yang-learn corpus train files — all
completions are single JSON objects in a specified shape, and
none of these families carries conflict-order or
requirements-reconciliation semantics (they are YANG-schema
tasks). Corpus train inventory on disk (129,302 records across
`corpus/train.jsonl` + `corpus/train_v*_additions.jsonl`):

| Family | Records | Envelope taught |
|---|---|---|
| `typed_edit` | 8,455 | Typed-edit JSON (edit lists, paths, values) — closest cousin of the reconcile delta envelope |
| `revised_schema` | 16,191 | JSON verdict objects against a revised schema |
| `state_reconstruction` | 8,154 | Full-state JSON emission |
| `instance_validity` | 23,497 | Short JSON verdict + rule naming |
| `path_meaning` | 72,478 | JSON path/meaning objects (use only if more volume is needed) |

Build-time rules for the format pool: sample from
`typed_edit` + `revised_schema` + `state_reconstruction` first;
exclude any record whose prompt or completion mentions policy
conflict detection or requirements reconciliation (none are
expected — the exclusion is a checked assertion, not an
assumption); run the standard overlap check (exact / normalized
/ 8-gram / Jaccard) of the assembled arm data against the
pinned dev sets and the reserved holdouts before any training
is proposed. **No NetConfEval-derived items, paraphrases, or
benchmark-derived variants in either arm, ever** (#274
guardrail).

Note what the format pool does *not* teach: its families
write paths in the corpus dialects (segment lists,
`/native` string paths), not in the reconcile dialect, and
none of them teaches address completeness in the task
dialect. That gap is exactly why the dialect block above
exists as a separate, arm-common component rather than
being folded into the format pool.

**Interpretation.** With the dialect block held identical
across arms, a dev delta between the arms is attributable
to rule content, not dialect exposure. The three-way
reading: if *both* arms recover the requirements-dev delta
class, address completeness was the active ingredient and
it is teachable without rule data; if *only* the rule arm
recovers it, the reconciliation semantics carry the gain;
if *neither* does, the dialect block's design (not the arm
contrast) is what failed, and the experiment reports that
instead of a winner.

## Retention check (composition must not regress)

bench214 does **not** measure multi-edit composition: it is a
single-edit YANG-schema regression set. Per #280 the retention
check is split into its two real components.

### Composition retention — the composition dev set

Any trained arm is scored on the pinned **composition dev
set** (`composition_dev/dev.jsonl`, 56 cases, all 8 v98
composition shapes) with the semantic state-application method
(FOLLOWUP_ANALYSIS Workstream 1;
`composition_dev/baselines/score_compdev_semantic.py`): the
arm's edits are applied to each case's before-state with the
project's deterministic applier, and a case passes only if the
resulting state equals the gold after-state **and**
preservation holds (nothing removed, no leaf touched outside
the gold intended diff). Failure categories (unparseable /
unsupported_op / invalid_edit) are reported alongside, never
folded into the score.

Retention baselines, established under #280 at $0 (greedy,
seed 1234, tml_v0, max_tokens 768; generations and per-case
grades in `composition_dev/baselines/`):

| Checkpoint | Semantic pass | Applied | invalid_edit |
|---|---|---|---|
| v98 candidate (arms' base) | **56/56 (100%)** | 56 | 0 |
| v71 published (reference only) | **18/56 (32.1%)** | 31 | 25 |

An arm **fails retention** if its semantic pass falls below
**54/56** — at most two cases fewer than the candidate's
56/56 (#286). The floor is anchored to the arms' actual base:
the continuation must not trade away the composition skill
that makes the candidate worth recovering, and a drop below
the floor is a retention failure regardless of any conflict
gains. (Under the superseded v71-start framing the floor was
18/56 − 2; that bar belonged to the different question and no
longer applies. v71's 18/56 is recorded here as a reference
for how far the skill had to be built the first time, not as
a bar for these arms.) The reserved skill holdouts are *not*
the retention check, and neither is the sealed v98 holdout.

### Legacy regression — bench214

Any trained arm is also re-scored on the **bench214** set
(`tinker-bench/bench214/benchmark.jsonl`, 214 items = bench v1
minus B-IV-043/044/046) with the established protocol
(sample_bench.py: greedy, seed 1234, tml_v0, max_tokens 768,
scorer unmodified). This is a **legacy YANG regression check
only** — it detects broad schema-skill regressions from the
fine-tune; it says nothing about multi-edit composition.
Baselines on record: candidate **203/214 (94.9%)**, v71
**203/214 (94.9%)**. An arm that drops bench214 by more than
2 items vs the candidate's 203 fails the experiment
regardless of the dev result.

Secondary read (report-only, never a training source, and
**not a dev target**): the pinned NetConfEval conflict set
may be re-scored for a trained arm under the frozen protocol
to see whether dev gains transfer to the benchmark surface;
official and diagnostic counts stay separate, per #274. No
arm is designed, selected, or tuned against NetConfEval.

## Baseline protocol (executed with this plan — see BASELINES.md)

Sample both existing checkpoints (published v71; v98 candidate)
on both pinned dev sets, $0 free tier, greedy, seed 1234,
tml_v0 renderer, max_tokens 768 — identical settings to prior
benches. Note: the tasking named the checkpoints by their
`weights/final` URIs; the sampling API rejects `weights/` paths
("Sampling requires a sampler weights checkpoint"), so sampling
used the same checkpoints' `sampler_weights/final` form — the
exact paths every prior bench used. Scoring:

- **Conflict dev**: envelope compliance (exact JSON shape),
  verdict accuracy (all cases; and envelope-compliant subset),
  full-exact rate; failure classes unparseable /
  envelope_broken / verdict_wrong / detail_wrong.
  (`baselines/score_confdev.py`)
- **Requirements dev**: outcome-class accuracy (delta / no-op /
  clarify) and full semantic correctness graded with checker
  2's machinery (apply → satisfies R, preservation, minimality;
  clarify graded on reason + detail leaf).
  (`baselines/score_reqdev.py`)
- **Composition dev** (added under #280): semantic
  state-application scoring as defined in the retention
  section — intended state achieved ∧ preservation, with
  failure categories reported.
  (`composition_dev/baselines/score_compdev_semantic.py`;
  results in the retention table above.)

## Decision rule

1. **Proposing a run to the board** is justified when the
   baselines show, on at least one pinned dev set, a failure
   mass the two-arm contrast can attribute: ≥20% of cases
   failing in classes the arms separate (envelope/format
   classes vs verdict/target classes). Measured against the
   arms' base — the v98 candidate — the criterion is met on
   both sets (conflict dev full-exact fails 42.3%;
   requirements dev full correctness fails 61.5%). If
   baselines instead showed near-ceiling performance, the
   honest proposal would be *no run* — the skills are already
   carried by an existing checkpoint and the dev sets should
   be retired to holdout duty.
2. **Adoption bar** (for after any approved run): the
   rule-and-format arm must beat the format-only arm on the
   targeted dev metric (verdict accuracy for conflict dev;
   full correctness for requirements dev) — otherwise rule
   content is not the active ingredient and the format arm's
   recipe is the finding. The winning arm must also beat the
   **v98 candidate's own baselines** on that metric
   (conflict dev verdict 84.6% / full-exact 57.7%;
   requirements dev full correctness 38.5%) — an arm that
   merely beats the other arm without improving on the
   candidate has not answered the recovery question. Both
   arms must pass the composition-dev retention floor
   (≥54/56) and the bench214 legacy regression guard. The
   winner is then read once against the
   reserved holdouts (skill holdouts, then the sealed v98
   workflow holdout as the endpoint) before any publish
   question goes to the board under the standing
   candidate-publish gate.
3. **Launch gate**: a board proposal is not a launch. Training
   starts only on Avinash's explicit word in chat, on the free
   Tinker tier, with the checkpoint-hygiene rules in force.
