# Dev baselines for the format-only vs rule-and-format experiment

Executed with `EXPERIMENT_PLAN.md` under board #278/#279.
**No training launched.** Both existing checkpoints sampled on
both pinned dev sets, $0 free Tinker tier (no payment/billing
error in any run log; the sampler aborts on payment errors).

Protocol: greedy, seed 1234, tml_v0 renderer, max_tokens 768 —
identical to prior benches. The tasking named the checkpoints by
their `weights/final` URIs; the sampling API rejects `weights/`
paths ("Sampling requires a sampler weights checkpoint"), so
sampling used the same checkpoints' `sampler_weights/final`
form, the exact paths every prior bench (bench214, holdout98,
NetConfEval) sampled. Reserved holdouts were not read.

Artifacts in `baselines/`: `inputs/` (dev prompts, gold
verified line-aligned against the batch meta files),
`run_sample_dev.py` (launcher), `gens_*.jsonl` (208
generations), `score_confdev.py` / `score_reqdev.py`,
`scores_*.json` (per-case grades), `run_*.log`.

## Conflict-order dev (52 cases; gold 24 conflict / 28 none)

| Checkpoint | Envelope | Verdict acc | Verdict acc (envelope-ok) | Full exact |
|---|---|---|---|---|
| v71 published | 52/52 (100%) | 31/52 (59.6%) | 59.6% | 10/52 (19.2%) |
| v98 candidate | 51/52 (98.1%) | 44/52 (84.6%) | 86.3% | 30/52 (57.7%) |

Failure classes — v71: verdict_wrong 21, detail_wrong 21, clean
10. Candidate: clean 30, detail_wrong 14, verdict_wrong 7,
unparseable 1.

Reading:

- **Neither checkpoint ever misses a true conflict** (0 false
  negatives for both). All verdict errors are false positives
  on no-conflict cases: v71 flags 21 of 28 gold-false cases,
  the candidate 7 of 28. The skill gap is calibration on
  near-miss non-conflicts (dev families CO-5/CO-9 are held-out
  rule families; neither checkpoint trained on conflict-order
  data).
- **Detail accuracy is the second gap**: with the verdict right,
  v71 still gets the contradiction list wrong on 21 cases and
  the candidate on 14 (wrong pair, winner, or overlap class).
- The candidate's single unparseable output is the bare verdict
  `No conflicts.` (ST1-DE-0052, gold = no conflict): the
  NetConfEval bare-verdict mode, semantically right, format
  dead — 1/52 here vs 357/1,680 on the benchmark surface.

## Requirements-reconciliation dev (52; gold delta 32 / no-op 8 / clarify 12)

| Checkpoint | Outcome-class acc | Full correctness |
|---|---|---|
| v71 published | 38/52 (73.1%) | 8/52 (15.4%) |
| v98 candidate | 43/52 (82.7%) | 20/52 (38.5%) |

Per gold class:

| Gold class | v71 class → full | Candidate class → full |
|---|---|---|
| delta (32) | 18/32 → **0/32** | 23/32 → **0/32** |
| no-op (8) | 8/8 → 8/8 | 8/8 → 8/8 |
| clarify (12) | 12/12 → **0/12** | 12/12 → **12/12** |

Failure categories — v71: apply_error 18, unparseable 12,
clarify_wrong_detail 12, wrong_class 2. Candidate: apply_error
23, wrong_class 6, unparseable 3.

Reading:

- **Delta is 0/32 for both checkpoints, and the cause is path
  dialect, not reconciliation reasoning.** v71 emits corpus
  `/native/...` string paths without list-key selectors
  (27/52 of its outputs contain `/native`); the candidate emits
  the v98 typed-edit dialect — `path` as a segment list
  (`["/", "/ip", "/access-list", ...]`) or single-element
  `/native` lists (21/52 contain `/native`). The reconcile
  dialect wants a plain string path with `[key]` selectors
  (`ip/access-list/extended[branch-acl]/rule[10]/action`). In
  the sampled failures the *content* — which entries to create,
  which leaves to set, to what values — is aimed correctly;
  the edits cannot be applied in the stated form.
- **Clarify splits the checkpoints**: the candidate names the
  gold detail leaf exactly on 12/12 (it learned the reconcile
  clarify form from the v98 composition data); v71 gets the
  outcome and reason right on 12/12 but the detail wrong on all
  12, again the `/native` dialect.
- No-op is saturated (8/8 both) — not a target.
- Degenerate outputs persist at low rate: v71 produced 12
  unparseable on delta cases, one literally
  `<|content_model_end_sampling|>` (empty generation); the
  candidate 3.

## Which failures the next run should target

1. **Reconcile delta dialect** (both checkpoints, 0/32): string
   paths with `[key]` selectors, entries created before their
   leaves. This is exactly what the rule-and-format arm's 180
   verified reconcile train records teach and what a
   corpus-derived format-only arm (segment-list / `/native`
   dialects) does *not* — so the two-arm contrast is genuinely
   informative on the biggest failure mass.
2. **Conflict calibration + witness detail**: false positives
   on near-miss non-conflicts (v71 21, candidate 7) and
   contradiction-list detail errors (21 / 14). The
   conflict-order train families carry matched
   order-swap / action-flip / prefix-disjoint contrasts built
   for exactly this.
3. **Bare-verdict / degenerate relapse**: rare on dev (1 + 3
   cases) but the dominant NetConfEval failure mode; the
   format-only arm is the control that shows whether envelope
   data alone suppresses it.

Per the plan's decision rule, the proposal criterion is met:
the arms' base checkpoint (v71) fails ≥20% in arm-separable
classes on both dev sets (conflict verdict 40.4% wrong;
requirements full correctness 84.6% failing, delta 100%
failing), and both checkpoints fail the delta class outright.
Whether to propose the run is the board's call; a launch still
needs Avinash's word.
