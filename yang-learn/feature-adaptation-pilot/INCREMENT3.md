# Increment 3 — matched training pilot + dev comparison (2026-12-18)

## Training files (`train/build_train_files.py`)

Supervision = oracle outcomes on the pilot TRAIN split rendered as
chat completions (decision + typed edits / clarify question), one
arm per generation direction. Matched arms: exactly 64 records each
(divisible by batch 32, so both arms take identical step counts);
supervised-token totals swapped to within tolerance:
- bwd: 64 records, 6,588 supervised tokens (pool 82)
- fwd: 64 records, 6,679 supervised tokens (pool 79) — 1.4% apart

## Runs (Tinker FREE tier only, $0 spend)

Both runs: model `thinkingmachines/Inkling-2-Mini:peft:65536:free`,
LoRA r32/alpha32, batch 32, LR 5.4e-4 linear (cookbook get_lr),
tml_v0, max_length 4096, 6 epochs = **12 steps** each, final
checkpoint only (no periodics).
- bwd: session `5378f1b0-8c2b-5ee2-9505-6b5829e32d2c`, sampler
  `tinker://5378f1b0-8c2b-5ee2-9505-6b5829e32d2c:train:0/sampler_weights/final`,
  460,554 elapsed tokens.
- fwd: session `7d8fe5e8-a156-5ecd-bb88-24dba9c10ce0`, sampler
  `tinker://7d8fe5e8-a156-5ecd-bb88-24dba9c10ce0:train:0/sampler_weights/final`,
  470,088 elapsed tokens.
Pilot checkpoints are NOT published and do not change any default.

Credential-route note: invoking the tinker-smoke helper directly as
TINKER_CREDENTIAL_CMD from the cookbook training process returned
an empty credential on the first attempts (both arms, exit 1 before
step 0), while the identical helper succeeded from shell, plain
asyncio, and minimal-SDK repro contexts. Routing the SDK through
`train/cred_cmd_wrapper.py` (a subprocess hop that calls the same
helper and logs each fetch) worked reliably for both training runs
and all sampling. The wrapper is committed with the pilot code.

## Dev results (`train/DEV_RESULTS.md`, `train/scores_<arm>.jsonl`)

74 dev cases (lineage B, disjoint from train lineage A), greedy,
seed 1234, graded by the independent grader:

| arm | pass | decision acc | edit | clarify | no-op | pres. viol. |
|---|---|---|---|---|---|---|
| base (untuned) | 15/74 (20.3%) | 0.351 | 2/56 | 9/13 | 4/5 | 0 |
| v71 | 2/74 (2.7%) | 0.703 | 0/56 | 0/13 | 2/5 | 0 |
| pilot bwd | 72/74 (97.3%) | 0.973 | 56/56 | 11/13 | 5/5 | 0 |
| pilot fwd | 70/74 (94.6%) | 0.946 | 56/56 | 9/13 | 5/5 | 0 |

Failure classes: base — 47 unparseable, 7 bad_edit, 4 apply_error,
1 wrong_decision; v71 — 53 bad_edit, 17 wrong_decision,
2 unparseable; bwd — 2 wrong_decision; fwd — 4 wrong_decision.
Mean unnecessary edits on edit cases: 0.0 for every arm. Replan
no-op rate: 0.824 for both pilot arms.

## Honest reading

- A 64-record, 12-step, $0 fine-tune teaches this task contract
  (typed edits / clarify / no-op with preservation) to near-ceiling
  on held-out-lineage cases from the SAME two feature families and
  the same generator distribution. This is evidence the skill is
  cheaply teachable, NOT evidence of generalization to a feature
  family absent from training — no such family exists in this
  pilot, so the plan's central question (adaptation to an unseen
  feature given its requirements at inference time) remains open
  and needs a held-out-family design.
- v71's 2.7% is a contract mismatch, not a capability verdict: it
  picks "edit" 70% correctly but its corpus-trained output style
  does not produce this pilot's exact expected states (53 bad_edit).
- bwd vs fwd: the 2-case gap is entirely in clarify cases
  (11/13 vs 9/13, n=13) — not a meaningful difference at this size.
- Base's clarify/no-op "passes" (9/13, 4/5) come with 47/74
  unparseable outputs overall; it cannot do the edit task (2/56).
