---
license: apache-2.0
base_model: thinkingmachines/Inkling-2-Mini
language:
  - en
pipeline_tag: text-generation
library_name: peft
tags:
  - peft
  - lora
  - network-automation
  - cisco
  - ios-xe
  - yang
  - configuration
---

# netconfig-yang-inkling-2-mini

**One model, seven checkpoints.** This repo holds every published
checkpoint of the NetConfig yang-learn LoRA adapter for
[thinkingmachines/Inkling-2-Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini),
fine-tuned to reason about the **Cisco IOS XE native YANG schema**
(release 26.2.1, Catalyst 9300 / cat9k module set): what a leaf's
type means, whether a configuration instance is schema-valid and
why, what a complete interface state looks like, how to express a
typed edit — and whether a value satisfies a leaf's range/profile
constraints.

| Checkpoint | Location | Status |
|---|---|---|
| **v71** (105,406 records) | repo root | **Recommended default** |
| v98 (118,325 records) | `checkpoints/v98/` | Experimental |
| v143 (141,884 records) | `checkpoints/v143/` | Experimental |
| v270 (195,635 records) | `checkpoints/v270/` | Experimental |
| v247-control (105,399 records) | `checkpoints/v247-control/` | Experimental |
| v247-blend (105,472 records) | `checkpoints/v247-blend/` | Experimental |
| v371 (239,132 records) | `checkpoints/v371/` | Experimental |

The checkpoint names are the yang-learn corpus snapshots each was
trained on. The v98 and v143 checkpoints were originally published
as separate repos (`netconfig-yang-inkling-2-mini-v98` /
`-v143`); those repos now carry pointer cards only — the adapters
live here. Their files are retained there for link stability.

This repo contains **adapter weights only** — load them on top of
the base model (see Usage). Part of the
[NetConfig SLM](https://github.com/aag1091-alt/netconfig-slm)
project (built in public; log at https://slm.aag1091.com). Sibling
model: [netconfig-yang-qwen3-4b](https://huggingface.co/aag1091/netconfig-yang-qwen3-4b),
the earlier Qwen3-4B-based model for the same tasks.

## Training

All seven checkpoints share the recipe: **base**
thinkingmachines/Inkling-2-Mini (Apache 2.0), LoRA rank 32,
alpha 32, targeting all linear modules (`adapter_config.json`
alongside each checkpoint), one epoch, batch 32, learning rate
5.4e-4 (linear schedule), on the Tinker free tier — total cost
$0 for every run. Data: the yang-learn corpus — task families
path meaning, instance validity, state reconstruction, typed
edits, revised-schema (profile/range) judgements, paired views,
plus (from v98) the multi-edit composition tranche and the
conflict-order / requirements-reconciliation skill data. Every
fact was extracted with **pyang** and every instance verdict
produced by **yangson** against a scoped RFC 7895 library for
IOS XE 26.2.1 — labels and verdicts never come from the model
or from the same tool.

- **v71 (root, default):** 105,406 records (corpus v71 snapshot),
  3,294 steps; train NLL 4.01 → 0.096.
- **v98 (experimental):** 118,325 records (corpus v98 snapshot;
  corpus commit `ef4958f2`, snapshot commit `5ff98d90`, data
  sha256 `b9a1ad691462ffb2ebf4163b8759ef534e68f837fd1028a8f09d617b14a673fa`),
  3,697 steps; train NLL 4.012 → 0.020. Seven train records whose
  prompts collided with benchmark/dev prompts were removed
  before training (`EXCLUSION_LEDGER.json` in the project repo).
- **v143 (experimental):** 141,884 records (corpus v143 snapshot
  in its corrected form: snapshot commits `2ab2187a` (frozen) and
  `a16b0705` (corrected), data sha256
  `5a569ad94dc3ed920869b8f0e8b13f56d4358a96ea4a711e8f4756d58aff591b`),
  4,433 steps, 27,708,334 trained tokens, max length 4096;
  train NLL 3.1221 → 0.0297. Trained on the corpus's **natural
  mixture — no rebalancing** and no engineered proportions, at
  full interface depth across the GigE / TenGig / FortyGig /
  FiftyGig / TwoHundredGig maps. Seven records whose prompts
  collided with dev/holdout/benchmark prompts were removed from
  the frozen snapshot before training, leaving zero prompt
  overlap against dev, holdouts, and benchmarks.
- **v270 (experimental):** 195,635 records (corpus v270 snapshot
  in its corrected form, data sha256
  `f336bf2b19e1df17a71bab6ca617a5526924b55a5758f32bf6d0702fa0895a1f`),
  6,113 steps, 41,426,510 trained tokens, max length 4096;
  train NLL 3.5693 → 0.0179. Same natural-mixture policy as
  v143 — no rebalancing and no added skill-tranche/replay data;
  the seven ledger records removed upstream of the snapshot
  leave zero prompt overlap against dev, holdouts, and
  benchmarks.
- **v247-control (experimental):** 105,399 records — queue run 1
  of the post-v371 training queue (Dec 16, 2026 direction): the
  **control arm** of the v247 controlled-blend pair, trained on
  the v71-baseline-eligible data only (data sha256
  `ba96da1791d0c3d7d5381914d3482ca24c576d9cb84cd673e963c17bd4360fb7`),
  3,294 steps, 17,903,427 trained tokens, max length 4096;
  train NLL 4.6439 → 0.0205. No composition / skill-tranche data
  — by design, so its skill-suite profile is the negative
  control for the blend arm.
- **v247-blend (experimental):** 105,472 records — queue run 2
  of the post-v371 training queue: the **blend arm** of the
  v247 controlled-blend pair, trained on the controlled-blend
  data (data sha256
  `0b793bc9fddced025e3238aeb6c031d5d0f9f354db7cd7f36b0691d8dd0ea36e`),
  3,296 steps, 17,907,733 trained tokens, max length 4096;
  train NLL 4.4875 → 0.0395. The blend was designed to restore
  the skill suites the control arm lacks; the bench shows it
  does so only in part, at real cost elsewhere (see Evaluation).
- **v371 (experimental):** 239,132 records — queue run 3 (the
  final run) of the post-v371 training queue: the **natural
  mixture** of the final corrected corpus snapshot (data sha256
  `d471afdca78afa7133d2c3c44d33f9edd699fa585239dbdbb32f75609aa0a1e7`),
  7,472 steps, 51,755,641 trained tokens, max length 4096;
  train NLL 3.5155 → 0.0005 (final recorded step). Same
  natural-mixture policy as v143/v270 — no rebalancing and no
  added skill-tranche/replay data; the seven ledger records
  removed upstream of the snapshot leave zero prompt overlap
  against dev, holdouts, and benchmarks.

Adapter checksums (`adapter_model.safetensors`, 1,484,522,693
bytes each, 434 tensors / 217 LoRA A/B pairs):

- v71 (root): sha256
  `54f902e8b3ba0f9c04e536395f41ee3ae5dd9f2481554c6060deceddc14576ce`
- v98 (`checkpoints/v98/`): sha256
  `61999ad87930d6c964da04591fe335262763c7893b90a6e9c2a29c7448e031c5`
- v143 (`checkpoints/v143/`): sha256
  `6d99321d6f531afd5611ff52e4139ee8b4a8b5285ecf29da17852514839a5052`
- v270 (`checkpoints/v270/`): sha256
  `452a20f27a0b6a87ecd4a09790633f632f20ebe6c730277e6d24115eafd7d56b`
- v247-control (`checkpoints/v247-control/`): sha256
  `a0017b657ea0175b64ed341693292ee9159f1c7e36644057c73e57b222bf6c7d`
- v247-blend (`checkpoints/v247-blend/`): sha256
  `8d8aac7a05b05e3c426c88aaa8213226e441e4843aac2c9bffcc82cdbcf73b37`
- v371 (`checkpoints/v371/`): sha256
  `123cb2f07e77fbeb19588a708abeb6776b7ecba664b67823c040bec2e09b4806`

## Evaluation

Greedy decoding, identical conditions across checkpoints (v143
run: seed 1234). Full v143 record: `BENCH_RESULTS.md` in the
project repo (`yang-learn/tinker-candidate-v143/`, commit
`9e53c760`); paired-failure audit in `PAIRED_FAILURE_AUDIT.md`
(commit `40a34bdb`). Full v270 record: `BENCH_RESULTS.md` in
`yang-learn/tinker-candidate-v270/` in the project repo. Full
v247-control record: `BENCH_RESULTS.md` in
`yang-learn/tinker-candidate-v247-control/`. Full
v247-blend record: `BENCH_RESULTS.md` in
`yang-learn/tinker-candidate-v247-blend/`. Full
v371 record: `BENCH_RESULTS.md` in
`yang-learn/tinker-candidate-v371/`.

### Head-to-head

| Metric | v71 (default) | v98 (exp.) | v143 (exp.) | v270 (exp.) | v247-control (exp.) | v247-blend (exp.) | v371 (exp.) |
|---|---|---|---|---|---|---|---|---|
| Bench214 (frozen held-out, 214) | 203 | 203 | 204 | 203 | **205** | 202 | 202 |
| Bench v1 (full, 217) | 206 | — (bench214 is its comparator) | 206 | 205 | **207** | 205 | 205 |
| NetConfEval translation (mean acc.) | 0.982 | 0.963 | 0.912 | 0.960 | **0.990** | 0.960 | 0.893 |
| NetConfEval conflict (mean acc.) | **0.946** | 0.707 | 0.705 | 0.347 | 0.908 | 0.212 | 0.588 |
| NetConfEval conflict-flag accuracy | **0.971** | 0.704 | 0.656 | 0.344 | 0.957 | 0.201 | 0.509 |
| Composition holdout 120 (strict / semantic) | 0 / 40 | **120 / 120** | **120 / 120** | not run | not run | not run | not run |
| Composition dev 56 (strict / semantic) | 0 / 18 | **56 / 56** | **56 / 56** | **56 / 56** | 0 / 11 | 16 / 26 | **56 / 56** |

### Bench v1 detail (v71, 217 frozen held-out items)

| Arm | Overall |
|---|---|
| Inkling 2 Mini base (untuned) | 3.2% (7/217) |
| Smoke checkpoint (320 training records) | 42.4% (92/217) |
| **v71 adapter (105,406 records)** | **94.9% (206/217)** |
| Qwen run 2 (reference — Qwen3-4B full fine-tune) | 77.4% (168/217) |

The untuned base's 3.2% is a format failure, not a knowledge
result: it does not stop generating or emit the citation format
the grader expects. Underneath the format failure, its range
verdicts were 28/28 correct.

### Composition (multi-edit configuration changes)

On the sealed composition holdout (120 cases, semantic
resulting-state scoring: apply the model's edits, compare the
end state), v98 and v143 both score **120/120** (strict
exact-match also 120/120) vs v71's **40/120** semantic (0/120
strict, of which 22 reach the exact end state after stripping a
`keys` echo field the later checkpoints emit and v71 never
learned — the strict gap overstates the substantive one, the
semantic gap does not). Composition dev (56): v98, v143 and
v270 all 56/56 strict and semantic, v71 18/56 semantic. The
v270 run did not sample the composition holdout, so no v270
holdout number exists. **v247-control scores 0/56 strict and
11/56 semantic** — at/below v71's floor, as expected: the
control arm's data contains none of the composition /
skill-tranche material, which is exactly the contrast the
blend pair was built to measure. **v247-blend partially
restores the skill: 16/56 strict and 26/56 semantic** — above
v71 and the control, but less than half of the v98/v143/v270
ceiling. **v371 is back at the ceiling: 56/56 strict and
56/56 semantic**, matching v98/v143/v270 exactly — the
natural mixture retains the composition skill at full scale.

### Skill dev sets (project-internal, pinned)

- **Requirements-reconciliation dev (52):** outcome-class
  accuracy is best for v143 at **94.2%** (v98: 82.7%, v71:
  73.1%), but full correctness is only **19.2%** for v143
  (v98: 38.5%, v71: 15.4%): the delta class remains 0/32 fully
  correct for all three because emitted edits cannot be applied
  in the required string-path-with-key form (the same dialect
  wall every checkpoint hits), and v143's clarify full-exact
  dropped to **2/12 vs v98's 12/12** — field discipline, not
  detection: it names the right leaf on 11/12 but appends prose
  after the exact gold path.
- **v270 skill dev:** requirements outcome-class accuracy fell
  to **67.3%** — the worst of the four (v143: 94.2%) — and full
  correctness to **15.4%**, tying v71; its no-op class broke in
  a new way (7 of 8 outputs unparseable). Conflict-order dev
  verdict accuracy fell to **46.2%** (full-exact 19.2%): v270
  never misses a true conflict (0 false negatives) but
  **false-flagged all 28 no-conflict cases** — the over-flagging
  failure is now total on this dev set.
- **v247-control skill dev:** conflict-order verdict accuracy
  **59.6%**, tying v71, with full-exact **30.8%** — second only
  to v98 (57.7%); it too never misses a true conflict (0 FN)
  but false-flagged 21 of 28 no-conflict cases. Requirements
  outcome-class accuracy **67.3%** (ties v270 as worst) and
  full correctness **3.8%** — the worst recorded: the delta
  class is 0/32 fully correct (the same edit-dialect wall every
  checkpoint hits), clarify detail is wrong on 11 of 12, and 7
  of 8 no-op outputs are unparseable.
- **v247-blend skill dev:** conflict-order verdict accuracy
  **69.2%** with full-exact **48.1%** — both second only to
  v98; it never misses a true conflict (0 FN) and false-flagged
  16 of 28 no-conflict cases, the mildest over-flagging since
  v98. Requirements is the opposite extreme: outcome-class
  accuracy **32.7%** and full correctness **0/52** — the worst
  recorded on both: 35 of 52 outputs are unparseable, most of
  them the bare word `delta` with no JSON, covering every
  no-op and clarify case.
- **v371 skill dev:** conflict-order verdict accuracy
  **46.2%**, tying v270 as the worst recorded, with full-exact
  **23.1%**; it too never misses a true conflict (0 FN) but
  **false-flagged all 28 no-conflict cases** — total
  over-flagging again. Requirements outcome-class accuracy
  **44.2%** — second-worst, above only v247-blend — and full
  correctness **15.4%**, tying v71/v270: the clarify class is
  missed entirely (0/12), partly offset by a perfect no-op
  class (8/8 class and full, where v270's broke).
- **Conflict-order dev (52):** v143 verdict accuracy **50.0%** /
  full-exact 11.5% — the worst of the three (v98: 84.6% /
  57.7%; v71: 59.6% / 19.2%). Like both prior checkpoints it
  never misses a true conflict (0 false negatives), but it
  **false-flagged 26 of the 28 no-conflict cases**; an audit
  found all 29 contradiction claims it cited on false-positive
  items defective on the cited pair itself. The over-flagging
  failure v98 had mostly calibrated away is back in v143,
  worse than v71.

### NetConfEval step 1 (external benchmark)

NetConfEval (CoNEXT 2024) step 1 — natural-language policy to
formal spec — with zero overlap against every split of the
training corpus verified before sampling, for all checkpoints.

- **Spec translation (full set, 1,665 items):** mean accuracy
  **0.982 (v71)** / 0.963 (v98) / 0.912 (v143) / 0.960 (v270);
  base model 0.909. Whole-spec exact matches for v71: 1,513 →
  1,568 over base; format errors 40 → 10. v143's regression is
  spec-completeness, not format (13 format errors): exact match
  fell to 76.0% (v71: 94.2%) and it emitted **487 spurious
  entries** (v71: 182, v98: 34) — a paired-failure audit found
  96.5% of them are the item's own reachability pairs restated
  under loadbalancing/waypoint categories, a habit unique to
  v143. v270 recovers the mean (0.960, near v98) but exact match
  falls further, to **50.9%**, with the most spurious entries
  of any checkpoint (**640**) — partial credit up, whole-spec
  exactness down. **v247-control is the best of the five on
  this suite**: mean **0.990**, exact match **94.7%** (1,576),
  spurious entries 57, format errors 10 — a clean re-train of
  the v71-eligible data edges the original v71. **v247-blend
  is mid-field on this suite**: mean **0.960** (ties v270),
  exact match **85.1%** (1,416), spurious entries **33** — the
  fewest of any checkpoint — format errors 14; disciplined in
  form, but per-entry content (micro 0.776) is only at the
  v143/v270 level. **v371 is the worst checkpoint yet on
  this suite**: mean **0.893** — below every prior checkpoint
  and below the untuned base (0.909) — exact match **55.1%**
  (918), format errors **38**, micro **0.625**, and spurious
  entries **4,052**, more than six times the previous maximum
  (v270's 640): its specs are usually parseable but carry a
  large volume of entries the gold spec does not contain.
- **Conflict detection (full set, 1,680 items):** mean accuracy
  **0.946 (v71)** / 0.707 (v98) / 0.705 (v143); conflict-flag
  accuracy **0.971 (v71)** / 0.704 (v98) / 0.656 (v143). False
  positives remain **0** for all three adapters; false
  negatives rose from 35 (v71) to 484 (v98) to **548 (v143)**.
  The dominant failure for v98/v143 is form: the required
  `{"conflict": …, "spec": …}` envelope is dropped for short
  verdict-style answers (v143: 352 format errors, 322 of them
  on true-conflict items; 115 v143 outputs open with the
  in-house instance-validity dialect "Invalid —"). A diagnostic
  audit of v98 (independent checker; benchmark labels
  reproduced 1,680/1,680, zero label errors) found 57% of its
  official flag failures carried the *correct* verdict in an
  unreadable form, and its readable verdicts are right 87.3%
  of the time vs v71's 97.7% — so a genuine detection gap of
  roughly ten points remains underneath the format failure.
  For v143 the decision-level misses (290 vs v98's 184 vs
  v71's 22) confirm a genuine judgement regression on top of
  the form failure. Training on the corpus's natural mixture
  did **not** restore v71's envelope discipline. **v270 is
  worse again on this suite**: mean accuracy **0.347**,
  conflict-flag accuracy **0.344**, with **1,080 of 1,680
  outputs (64%) dropping the envelope entirely** for bare
  verdicts (`No conflict.` ×579, `Conflict.` ×195) — false
  positives remain 0, but only 63 of 855 true conflicts are
  surfaced in readable form (FN 792). **v247-control recovers
  most of that collapse** — mean **0.908**, flag accuracy
  **0.957** (TP 793, TN 815, FP 0, FN 62), 34 format errors —
  but stays clearly below v71 (0.946 / 0.971), and its
  whole-spec exact match (68.8%) remains well below v71's
  86.7%. **v247-blend is the worst checkpoint yet on this
  suite**: mean accuracy **0.212**, conflict-flag accuracy
  **0.201** (TP 2, TN 336, FP 0, FN 853), with **1,318 of
  1,680 outputs (78.5%) dropping the envelope entirely** for
  bare verdicts (`No conflict.` ×704, `Conflict: true.` ×456)
  — beyond even v270's collapse. **v371 partially recovers
  from those collapses but stays far below the plateau**:
  mean accuracy **0.588**, conflict-flag accuracy **0.509**
  (TP 153, TN 702, FP 0, FN 702), with **587 of 1,680 outputs
  (34.9%) dropping the envelope** — the dominant bare-verdict
  opener is new (`Valid.` ×327) and 42 outputs leak raw
  chat-template markers.

### Evaluation notes

- The 120-case composition holdout was evaluated as part of
  the standard comparison protocol used for the v71/v98/v143
  checkpoints; the v270, v247-control, v247-blend and v371 runs did not sample it. The **sealed
  skill holdouts (52 + 52) were never read** for these
  evaluations.
- **No device readback has been performed for any
  checkpoint** — no CML or Batfish validation; all scores
  above are offline benchmark results against the YANG schema
  and recorded goldens. As with everything in this project:
  **schema-valid is not device-accepted** — these scores grade
  schema/spec-level judgements, not live-device behavior (see
  Caveats).

## Usage

Load the base model and apply an adapter with PEFT. The root
adapter (v71, the recommended default):

```python
from transformers import AutoModelForCausalLM, AutoTokenizer
from peft import PeftModel

base = AutoModelForCausalLM.from_pretrained(
    "thinkingmachines/Inkling-2-Mini")
model = PeftModel.from_pretrained(
    base, "aag1091/netconfig-yang-inkling-2-mini")
tokenizer = AutoTokenizer.from_pretrained(
    "thinkingmachines/Inkling-2-Mini")
```

The experimental checkpoints live in subfolders — pass
`subfolder=`:

```python
# v98 (experimental)
model = PeftModel.from_pretrained(
    base, "aag1091/netconfig-yang-inkling-2-mini",
    subfolder="checkpoints/v98")

# v143 (experimental)
model = PeftModel.from_pretrained(
    base, "aag1091/netconfig-yang-inkling-2-mini",
    subfolder="checkpoints/v143")

# v270 (experimental)
model = PeftModel.from_pretrained(
    base, "aag1091/netconfig-yang-inkling-2-mini",
    subfolder="checkpoints/v270")

# v247-control (experimental)
model = PeftModel.from_pretrained(
    base, "aag1091/netconfig-yang-inkling-2-mini",
    subfolder="checkpoints/v247-control")

# v247-blend (experimental)
model = PeftModel.from_pretrained(
    base, "aag1091/netconfig-yang-inkling-2-mini",
    subfolder="checkpoints/v247-blend")

# v371 (experimental)
model = PeftModel.from_pretrained(
    base, "aag1091/netconfig-yang-inkling-2-mini",
    subfolder="checkpoints/v371")
```

Training examples were chat conversations (system + user prompt,
model answer) rendered with the base model's chat template; ask
questions about the IOS XE 26.2.1 native schema in that format.

## Caveats

- **A LoRA adapter is not a standalone model:** it needs the
  ~26B-parameter base model (26.4B total / 3.4B active) and a
  machine that can serve it.
- **Schema-valid is not device-accepted.** Verdicts describe the
  YANG schema, not live-device behavior; real IOS XE applies
  additional checks. **No live-device readback has been
  performed for any checkpoint.** Verify against a device or
  lab before use.
- The platform slice is the cat9k family module set; exact
  per-SKU (e.g. a specific Catalyst 9300 model) behavior is not
  separately verified.
- Research artifact from an open, built-in-public project —
  not a production network tool.
