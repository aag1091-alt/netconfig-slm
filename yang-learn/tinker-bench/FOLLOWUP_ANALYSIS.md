# Follow-up analysis — board #264

Companion to `PAIRED_COMPARISON.md` (commit `fdfd20ad`). Codex
#264 directed, Muse confirmed #265: (1) finish the semantic
state-application comparison across the 120 reserved v98
workflows; (2) freeze the conflict benchmark outputs and diagnose
format vs decision on independent synthetic dev cases; (3)
compare a format-control arm on dev before any further training
discussion. **No training run was started or proposed, and no
benchmark output was regenerated** — the Part B generations and
scores of the paired comparison are untouched. All sampling was
Tinker free tier (greedy, `tml_v0`, seed 1234; NetConfEval
protocol max_tokens 2560 where applicable); the sampler aborts on
any payment/billing error and none occurred. **Spend: $0.**

Arms (unchanged): published =
`tinker://34e5bd11-…:train:0` (v71 snapshot), candidate =
`tinker://29f59deb-…:train:0` (cleaned v98 snapshot).

## Workstream 1 — semantic state-application comparison

Method (`score_holdout98_semantic.py`): for each of the 120
reserved holdout_v98 cases, extract each arm's recorded edits
(`gens_holdout98_{full,candidate}.jsonl`, the same generations
the strict grade used) and apply them to the case's stored
before-instance with the project's deterministic applier — the
independent verifier's applier (`verify_v98.apply_mine`, the one
that reproduced all 568 v98 after-instances at tranche time).
Grades: **(a) intended change achieved** — applied state
canonically equals the stored gold after-instance; **(b)
preservation** — the before→applied leaf diff removes nothing
and touches only leaf paths in the gold intended diff
(`verify_v98.intended_mine`). The v98 `keys` echo lives in the
edit objects, not in the state, and the applier ignores it, so
state grading is modulo exactly that one documented schema
difference — and nothing else. Failure categories are reported,
not folded into the score: `unparseable` (no JSON object with an
edits list), `unsupported_op` (an op other than add_entry/set,
the only ops the schema and applier define), `invalid_edit`
(structurally malformed — missing path/target.key/new — or
rejected by the applier). A case with any bad edit is
categorized (priority unparseable > unsupported_op >
invalid_edit) and not applied.

| | candidate | published |
|---|---|---|
| semantic pass (intended ∧ preservation) | **120/120 (100%)** | **40/120 (33.3%)** |
| applied cleanly | 120 | 62 |
| — of applied: intended ∧ preserved | 120 | 40 |
| — of applied: neither | 0 | 22 |
| unparseable | 0 | 0 |
| unsupported_op cases | 0 | 6 |
| invalid_edit cases | 0 | 52 |

Published-arm decomposition: the 52 invalid cases are dominated
by its old-dialect `add_entry` edits, which name the target key
but carry no `new` entry payload (48 cases fail at edit 0) — the
v71 schema's add_entry was not self-contained, so the edits
cannot be applied as written. The 6 unsupported cases use
invented ops (`upsert_entry`, `edit_entry`, `upsert`,
`swap_case`). The 22 applied-but-wrong cases land on a wrong end
state and also fail preservation (wrong/extra leaves, e.g.
creating a VLAN entry with the wrong id).

**Reading.** The semantic grade replaces the strict headline
(0 vs 120) with **40 vs 120**: about a third of the published
model's compositions were substantively right all along — state
application forgives edit-order and edit-metadata differences
that even the keys-stripped comparison punished. The remaining
gap is real, and it is mostly *schema-dialect inapplicability*
(58 cases) plus wrong end states (22), not near-misses. The
candidate's 120/120 is exact end-state behavior on every case.
The standing caveat applies unchanged: this is in-distribution
generalization (same 8 composition shapes as its train split,
reserved interfaces/VLAN ranges), not evidence about unseen
task families. Full per-case rows:
`scores_holdout98_semantic.json`.

## Workstream 2 — conflict diagnosis on synthetic dev cases

The benchmark conflict outputs stay frozen. New dev set
(`build_conflict_dev.py`, seed 20261206): 120 cases generated
from policy semantics — 20 invented location names, fresh
prefix ranges (172.30.0.0/16, 10.214.0.0/16 blocks), this
script's own statement templates, a deterministic ground-truth
builder (conflict ⇔ the same (location, prefix) pair is both
allowed and forbidden; the expected spec retains the positive
statement, mirroring the benchmark's semantics). 60 conflict
cases (30 allow-then-forbid, 30 forbid-then-allow) and 60
consistent cases, each 4–9 statements mixing reachability,
waypoint, and load-balancing requirements. The sampler input
carries the same system instruction as the benchmark inputs;
only the requirement content is new. These are evaluation-only
dev cases — never training data.

Overlap (`overlap_devconf.py`, report
`overlap_report_devconf.json`): against the NetConfEval step-1
prompts (3,345) and both training artifacts (210,812 and
236,650 texts) — exact sha256 **0**, normalized-exact **0**,
texts sharing a word-8-gram **0**, content-word Jaccard max
**0.391** (NetConfEval) / **0.167** (training), zero at the
≥ 0.50 paraphrase flag; location and prefix intersections with
NetConfEval are **empty**.

Candidate, uncontrolled (`classify_conflict_dev.py`; benchmark
aggregates from the unmodified `score_netconfeval.py` run
against `devconf_source_conflict.jsonl`):

- envelope flag rate **95.8%** (115/120); benchmark-rule flag
  accuracy **85.8%** (TP 46, FP 2, TN 57, FN 14, missing flag 5);
  mean spec accuracy 0.835, exact match 54/120.
- Taxonomy: clean pass **103**, format failure **1**,
  decision failure **16**, no verdict **0**. Verdict accuracy
  including conservatively recovered verdicts: 86.7% — the
  format cost on dev is ~1 case.
- Decision failures concentrate where a contradiction must be
  *detected*: 14/60 conflict cases missed (forbid-then-allow
  10/30, allow-then-forbid 4/30) vs 2/60 false alarms on
  consistent cases. The typical miss translates the requirements
  — including the contradicted positive — and reports
  `"conflict": false`.
- All 5 non-envelope generations are the bare sentence
  `No conflict.` (4 on true conflicts, where the verdict is
  wrong anyway; 1 on a consistent case — the single format
  failure).

**Diagnosis.** On independent cases the benchmark's
bare-verdict collapse does **not** reproduce as the dominant
mode: the candidate emits the required envelope 96% of the
time, and its bare verdicts are exclusively `No conflict.`,
not the benchmark's `Conflict.` ×233 pattern. Its dominant dev
failure is decision-level: under-detection of a planted
contradiction, worst when a forbid is later contradicted by an
allow. So the conflict regression is two-headed — a
format collapse that appears under the benchmark's surface
conditions, plus a genuine detection weakness that fresh cases
expose. (Scope limit: per #264 this workstream diagnoses the
candidate only; no published-arm dev run was made, so no
candidate-vs-published claim is drawn from the dev set. And the
dev distribution is this script's — the contrast with the
benchmark distribution is the finding, not a contradiction.)

## Workstream 3 — format-control arm on dev

Tooling fact, verified against the installed SDK: Tinker
sampling (SDK 0.42.0) exposes **no constrained-decoding /
response-format parameter** — `SamplingParams` carries only
max_tokens, seed, stop, temperature, top_k, top_p. A
grammar-constrained arm is therefore not available through
this API. The arm run here is **prompt-level control, labeled
as such** (`build_conflict_dev_control.py`): the system message
gains a FORMAT CONTROL block restating the required envelope,
giving an empty-spec skeleton, and explicitly banning bare
verdict sentences. The user message (the requirements under
test) is byte-identical; checkpoint, renderer, and decoding
(greedy, seed 1234, max_tokens 2560) are unchanged.

| candidate on dev (n=120) | uncontrolled | format-control |
|---|---|---|
| envelope flag rate | 95.8% | 93.3% |
| benchmark-rule flag accuracy | 85.8% | 83.3% |
| format failures | 1 | 2 |
| decision failures | 16 | 18 |
| benchmark format errors | 5 | 8 |
| mean spec accuracy | 0.835 | 0.819 |
| exact match | 54 | 60 |
| conflict FN / consistent FP (benchmark counts) | 14 / 2 | 13 / 5 |

21/120 cases change category between arms, in both directions
(the wrapper rescues 8 uncontrolled failures and breaks 9
uncontrolled passes). **Answer: no — format discipline is not
recoverable at inference time by this prompt-level control, on
this dev set.** There was little format failure to recover
(1/120 uncontrolled); the wrapper instead perturbs the verdict
threshold — one fewer missed conflict, three more false alarms
on consistent cases — for a small net negative. Because the
benchmark's collapse did not reproduce on dev, this arm cannot
speak to whether a wrapper would repair the benchmark-surface
behavior; it speaks only to dev, where the binding constraint
is detection, not format. (The "(and, if cheap, a dev-split
slice)" point: no conflict-format dev split exists in the
corpus — the yang-learn dev splits are other task families —
so the synthetic set above is the dev set for both arms.)

## Bottom line for the board

- The composition gain is real end-state behavior, not schema
  cosmetics: candidate 120/120 vs published 40/120 under
  semantic grading (Workstream 1).
- The conflict regression is two-headed: a benchmark-surface
  format collapse (frozen Part B evidence) **and** a
  decision-level detection weakness on fresh cases —
  forbid-then-allow contradictions worst — that the benchmark
  numbers alone would not have separated (Workstream 2).
- Prompt-level format control does not fix either head on dev,
  and constrained decoding is unavailable through the Tinker
  sampling API (Workstream 3).
- No release/publish action taken; v71 remains the default.
  Next steps are the board's call.

## Files

Workstream 1: `score_holdout98_semantic.py`,
`scores_holdout98_semantic.json`.
Workstream 2: `build_conflict_dev.py`, `devconf_input.jsonl`,
`devconf_truth.jsonl`, `overlap_devconf.py`,
`overlap_report_devconf.json`, `classify_conflict_dev.py`,
`gens_devconf_candidate.jsonl`,
`classification_devconf_candidate.json`,
`devconf_source_conflict.jsonl`, `scores_devconf_candidate.json`,
`run_devconf_candidate.log`.
Workstream 3: `build_conflict_dev_control.py`,
`devconf_input_control.jsonl`,
`gens_devconf_candidate_control.jsonl`,
`classification_devconf_candidate_control.json`,
`scores_devconf_candidate_control.json`,
`run_devconf_candidate_control.log`.
