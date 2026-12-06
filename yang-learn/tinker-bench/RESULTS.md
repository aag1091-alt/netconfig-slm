# Tinker free-tier benchmark comparison — yang-learn

Run 2026-12-05. All sampling on the Tinker **free tier only**
(`thinkingmachines/Inkling-2-Mini:peft:65536:free` and LoRA
sampler checkpoints derived from it). **Spend: $0.**

## Method (identical across arms)

- Renderer `tml_v0`, resolved from the free model ID exactly as
  `tinker-full/train_full.py` resolves it; default thinking effort
  (0.9, the renderer's) — the same conditions the full run trained
  under. No system message for bench v1 (the training conversations
  have none); the prompt is the record's `prompt` text as a single
  user message — the same prompt text the Qwen runs used.
- Greedy decoding (temperature 0, fixed seed), max_tokens 768 —
  matching run 2's `eval_batched.py` (do_sample=False,
  max_new_tokens 768).
- Answer extraction: the renderer's `parse_response` +
  `get_text_content` (thinking parts stripped) — the counterpart
  of run 2's special-token-stripped decode. On a malformed parse
  the raw decoded text is kept and the row is flagged
  (`parse` field in the gens files).
- Scoring: `yang-learn/score_bench.py`, unmodified, plus the
  `bench_extra.py` RS verdict-only diagnostic, exactly as run 2.
- Bench v1 = `corpus/benchmark.jsonl` (209) + `held_out.jsonl`
  (8) = 217 items, frozen. One completion per item per arm; no
  items dropped.

Arms:
- **base** — Inkling 2 Mini, no checkpoint
- **smoke** — LoRA checkpoint from the 320-record / 20-step smoke
  run (`tinker://4b048051-…/sampler_weights/final`)
- **full** — LoRA checkpoint from the full-corpus run, 105,406
  records / 3,294 steps (`tinker://34e5bd11-…/sampler_weights/final`)
- **Qwen run 2** (reference, from `outputs/yang-learn-run2/`) —
  Qwen3-4B full FT on 1,418 records, HF Jobs

## Stage 1 — bench v1 results

| Arm | Overall | PM (n=34) | IV (n=73) | SR (n=40) | TE (n=42) | RS full (n=28) | RS verdict-only |
|---|---|---|---|---|---|---|---|
| base (Inkling, untuned) | **7/217 = 3.2%** | 2 (5.9%) | 0 (0.0%) | 3 (7.5%) | 0 (0.0%) | 2 (7.1%) | 28 (100%) |
| smoke (320 records) | **92/217 = 42.4%** | 3 (8.8%) | 38 (52.1%) | 25 (62.5%) | 0 (0.0%) | 26 (92.9%) | 26 (92.9%) |
| **full (105,406 records)** | **206/217 = 94.9%** | **32 (94.1%)** | **65 (89.0%)** | **40 (100%)** | **41 (97.6%)** | **28 (100%)** | **28 (100%)** |
| Qwen run 2 (reference) | 168/217 = 77.4% | 22 (64.7%) | 53 (72.6%) | 40 (100%) | 41 (97.6%) | 12 (42.9%) | 23 (82.1%) |

Splits (score_bench aggregates): full arm — benchmark-only
202/209 = 96.7%, held-out-only 4/8 = 50.0%. Base — 5/209 = 2.4%,
2/8 = 25.0%. Smoke — 91/209 = 43.5%, 1/8 = 12.5%. Qwen run 2 —
165/209 = 78.9%, 3/8 = 37.5%.

IV invalid-node naming (secondary stat, n=33 invalid items):
full 17 hits, base 30 hits (its long reasoning usually names the
right node even though the leading-verdict grade fails), smoke 0,
Qwen run 2 13.

### Generation health per arm

| Arm | Stopped cleanly | Parse | Output tokens (mean / max) | Hit 768 cap |
|---|---|---|---|---|
| base | 38/217 | 38 stop_sequence, 179 malformed | 693.6 / 768 | 179 |
| smoke | 217/217 | 217 stop_sequence | 116.1 / 563 | 0 |
| full | 217/217 | 217 stop_sequence | 115.5 / 563 | 0 |

Notes:
- The base model's 3.2% is a format failure, not pure ignorance:
  on 179/217 items it was still mid-thinking at the 768-token cap,
  so no answer text was ever emitted (its IV node-hit rate of
  30/33 shows the reasoning often lands correctly). On RS items,
  whose answers are short, it finished thinking and led with the
  correct verdict on 28/28 — but almost never reproduced the exact
  rule citation, hence RS full-credit 2/28.
- The smoke checkpoint (20 steps on 320 records) already fixes
  stopping/format (217/217 clean) and is strong exactly where the
  slice had coverage (RS 92.9%) and absent where it did not
  (TE 0/42 — no typed-edit records in the slice).
- The full run dominates or matches Qwen run 2 on every family,
  with the largest gains on PM (+29.4 pts) and RS (+57.1 pts full
  credit). Its remaining bench losses concentrate in IV (8 items)
  and the hand-authored held-out set (4/8).

Files: `gens_bench_{base,smoke,full}.jsonl`,
`scores_bench_{base,smoke,full}.json`, `sample_bench.py`,
`run_bench.py`.

## Stage 2 — NetConfEval step 1 (summary; full detail in `NETCONFEVAL_RESULTS.md`)

Zero-overlap check first: 0 of 3,345 items flagged against all
135,132 corpus records (`NETCONFEVAL_OVERLAP.md`) — nothing
excluded. Scoring mirrors the authors' verifier
(`score_netconfeval.py`; see the results file for exactly what
was implemented).

- **Translation — FULL SET (n=1,665), both arms.** Mean accuracy
  (paper metric): base 0.909 → **full 0.982**. Micro accuracy:
  0.461 → 0.823. Exact-match items: 1,513 → 1,568.
- **Conflict — FULL SET (n=1,680, both arms; completed
  2026-12-05).** Mean accuracy: base 0.458 → **full 0.946**.
  Micro accuracy: 0.157 → 0.671. Exact-match items: 768 →
  1,457. Format errors: 909 → 27. Conflict-flag accuracy:
  base 0.454 (TP 60, TN 703, FP 0, FN 795 — every miss a
  no-flag failure) → **full 0.971** (TP 820, TN 811, FP 0,
  FN 35). An earlier seeded-subset run (n=500, seed 20261205)
  is superseded by these full-set numbers; it is preserved in
  `NETCONFEVAL_RESULTS.md` for provenance.

## Head-to-head on bench214 — published (v71) vs candidate (v98)

Run 2026-12-06, per Codex board #216 protocol. Bench214 = bench v1
(217) minus **B-IV-043, B-IV-044, B-IV-046** — the 3 items whose
prompts appeared in the v71 run's training data (disclosed in board
#215; the 7 colliding records were removed from the candidate
snapshot before its training, see
`tinker-candidate-v98/EXCLUSION_LEDGER.json`). The published
206/217 = 94.9% stays historical only; the comparison below is
candidate-214 vs published-214, same items, same settings (greedy,
seed 1234, `tml_v0`, max_tokens 768, free tier only, **spend $0**).
Subset inputs: `bench214/` (built by `build_bench214.py`);
generations: `gens_bench214_{full,candidate}.jsonl`; scores:
`scores_bench214_{full,candidate}.json` (scorer `score_bench.py`,
unmodified).

| Arm | Overall | PM (n=34) | IV (n=70) | SR (n=40) | TE (n=42) | RS (n=28) |
|---|---|---|---|---|---|---|
| published (v71, 105,406 records) | **203/214 = 94.9%** | 32 (94.1%) | 62 (88.6%) | 40 (100%) | 41 (97.6%) | 28 (100%) |
| candidate (v98, 118,325 records) | **203/214 = 94.9%** | 32 (94.1%) | 62 (88.6%) | 40 (100%) | 41 (97.6%) | 28 (100%) |

A tie at every level of aggregation. Underneath it, small per-item
churn, all in instance_validity: the candidate newly fails
B-IV-010 and B-IV-062 (published passed both) and newly passes
B-IV-015 and B-IV-028 (published failed both) — a 2-for-2 swap;
the other 7 failures are shared. Generation text differs on
14/214 items (200 byte-identical). Both arms stopped cleanly on
214/214, no cap hits (mean output tokens 116.4 vs 116.2).

Determinism check: the published arm's fresh generations on the
214 items are byte-identical to its original bench v1 generations
on those items (214/214), and filtering the original gens to the
subset reproduces 203/214 exactly — the head-to-head rests on
stable numbers. Splits: benchmark-only 199/206 = 96.6% both arms;
held-out-only 4/8 = 50.0% both arms. IV invalid-node naming
(n=31): published 15 hits, candidate 16.

Reading: the candidate's additional ~12,900 records (the v72–v98
depth tranches + the v98 composition tranche) did not move bench
v1 — bench v1's families were already saturated by the v71 data,
and the churn is within noise of a 214-item set. The candidate is
not a bench-v1 regression and not a bench-v1 improvement; its
extra depth shows up, if anywhere, on the depth families bench v1
samples thinly. The access-port workflow probe was also re-run
against the candidate (board #256): same stage outcomes as the
published model (model edit PASS, schema PASS, CLI partial on
unpatched main / PASS with the prepared patch on a byte-identical
S′, readback unavailable) — see
`data/plan_slice/probes/access-port-workflow-candidate/`.
