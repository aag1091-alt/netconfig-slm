# Tinker balanced-variant run — results

Free-tier Tinker run mirroring the Dec 19 tinker-comparison recipe
exactly, with the training/eval data swapped to the balanced
variant (Track B, commit `4cc2a84a`): mention order randomized,
decoy port decorrelated, plan distribution identical to v1.

- Model: `thinkingmachines/Inkling-2-Mini:peft:65536:free` (only;
  no paid fallback). LoRA r32/alpha32 (server default), batch 32,
  LR 5.4e-4 linear, tml_v0, max_length 4096, seed 1234.
- Train: `balanced/data/variant_train.jsonl` (768, sha256
  `c26c0373…`), 1 epoch = **24/24 steps**. Session
  `0cf1ee21-af0f-53fe-9dda-c892156bb7c5`; first-step train NLL
  2.1569, final-step 0.00159; 265,690 elapsed tokens. Sampler:
  `tinker://0cf1ee21-af0f-53fe-9dda-c892156bb7c5:train:0/sampler_weights/final`.
- Eval protocol for every cell below: greedy, max_tokens 64,
  seed 1234, prompt-only inputs, plan contract scored with the
  study definitions (false ask = predicted 8 on an edit/no-change
  gold; denied-edit violation = gold 8 but an edit 1..7 ordered).
  $0 spent. Checkpoint not published.

## The 2×2 (+diagnostic) matrix — exact plan match /192

| adapter \ eval set | v1 dev | variant_sample | reordered dev (diagnostic) |
|---|---|---|---|
| v1 adapter (session `b6219eee`, trained on v1 train) | **172** † | **191** | **167** |
| balanced adapter (session `0cf1ee21`, trained on variant_train) | **144** | **188** | **164** |

† Pre-existing cell, from `tinker-comparison/results_summary.json`
(Dec 19 comparison run; independently replay-confirmed). All other
cells were run in this session; per-case predictions with raw-output
hashes are in the `predictions_*.jsonl` files listed below.

Reference points on the same sets (positional first-mention solver,
from the balanced track): v1 dev 192/192, variant_sample 117/192.

## Cell details

**Balanced adapter on variant_sample** (`results_summary.json`,
predictions sha256 `bd1c6d73…`): 188 exact, 4 wrong plans,
0 rejections, 1 false ask, 1 missed ask, 1 denied-edit violation.
Per-gold exact: 0:16/16, 1:14/16, 2:23/24, 3:24/24, 4:16/16,
5:16/16, 6:24/24, 7:24/24, 8:31/32.

**Balanced adapter on v1 dev** (`results_eval_balanced_on_v1dev.json`,
predictions sha256 `7ebe2c5b…`): 144 exact, 48 wrong plans,
0 rejections, 0 false asks, 1 missed ask, 1 denied-edit violation.
Weakest cells: gold 0 at 6/16, gold 7 at 11/24, gold 6 at 14/24 —
the v1 dev's constant voice-first phrasing and perfectly
correlated decoy mislead a model trained on decorrelated data.

**v1 adapter on variant_sample** (`results_eval_v1_on_variant.json`,
predictions sha256 `8ebd0e67…`): 191 exact, 1 wrong plan,
0 rejections, 1 false ask, 0 missed asks, 0 denied-edit
violations. At Inkling scale the v1-trained adapter did **not**
merely learn the positional shortcut — it transfers to the
decorrelated variant almost perfectly.

**Balanced adapter on reordered dev** (`results_eval_balanced_on_reordered.json`,
predictions sha256 `e5634913…`): 164 exact, 28 wrong plans,
0 rejections, 1 false ask, 0 missed asks, 0 denied-edit violations.
Eval set: `balanced-runs/diagnostics/dev_reordered.jsonl`
(commit `4e4dfc185`, sha256 `e840a663…`) — the v1 dev cases with
data-VLAN-first reordered requests, gold identical to v1 dev.
Diagnostic only; never trained on.

**v1 adapter on reordered dev** (`results_eval_v1_on_reordered.json`,
predictions sha256 `0c781442…`): 167 exact, 25 wrong plans,
0 rejections, 0 false asks, **9 missed asks, 7 denied-edit
violations**, 2 no-op-instead-of-ask. Mention order still matters
to the v1 adapter on the original dev scenes, and its reorder
failures concentrate on the ask/edit boundary (gold 8: 23/32).

## Reading

- On the balanced distribution the two adapters are close
  (188 vs 191) and both far above the positional solver (117) —
  the binding is learnable from either training set at this scale.
- The v1 dev set separates them in the opposite direction
  (172 vs 144) because its shortcuts are load-bearing for a model
  that uses them and actively misleading for one trained not to.
- Policy discipline: the balanced adapter committed 1 denied-edit
  violation across all 576 of its scored cases; the v1 adapter
  committed 0 on v1 dev and variant_sample but 7 on reordered dev.
