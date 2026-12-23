# NetConfig Mini v12 · Loadable skills

The 5M build passed 508/512 complete drafts on [Mini Tasks v2](../v2/) and 252/256 pairs. Handwritten rules with the same new preprocessing passed 504/512 and 248 pairs. The model prevented eight unwanted edits and held back four permitted ones. All four misses used the same confirmation wording.

[Qwen and SmolLM2 results](CLOUD.md) · [Download a build](https://huggingface.co/aag1091/NetConfig-Mini-1M) · [Scores](mini-skills-v12.csv) · [Family breakdown](families.csv) · [All controls](systems.csv) · [Verified downloads](release.json)

## Run offline

Use Python 3.12 with PyTorch, tokenizers and safetensors. Choose one model archive and the v12 runner from the same release. Check file hashes against [the manifest](release.json). Extract both archives into the same empty folder named `runner`. The code and mini-index.json sit beside a folder such as `12-5M` that holds the base, its manifest and six separate adapters. From the [v2 folder](../v2/), with the runner there, run

```sh
python -B score.py export requests.jsonl
python -B run.py runner 5M requests.jsonl answers.jsonl
python -B score.py score answers.jsonl
python -B run.py runner lexical requests.jsonl lexical.jsonl
python -B score.py score lexical.jsonl
python -B compare.py runner results 5M
```

Or load a skill directly from inside the runner folder.

```python
from engine import Engine

engine = Engine("5M")
permission = engine.load_skill("permission")
waypoint = engine.load_skill("waypoint")
assert permission.base is waypoint.base
print(engine.draft({"task": "policy", "text": "Allow Estuary to reach 192.0.2.0/24."}))
engine.unload_skill("waypoint")
```

Only the base loads at startup. The decision layer loads adapters when required and caches repeated decisions. Switch requests test cancellation, protection and clarification in priority order. The policy binder selects paths, waypoint or permission from the count and site spans. VLAN fields and values come from the inventory and parser. Conflict resolution uses the deterministic compiler. No benchmark family, ID or gold answer is passed to inference. Missing required skills raise an error. All drafts require review.

## What improved?

| 5M comparison | Full drafts /512 | Pairs /256 |
|---|---:|---:|
| v10, original inputs | 456 | 216 |
| Original handwritten fallback | 476 | 228 |
| Handwritten fallback with repaired inputs | 504 | 248 |
| Retrained v12 with loadable skills | **508** | **252** |

After training, we also ran two diagnostics. Transferring the v10 decision weights to the repaired input vocabulary, with new symbol embeddings initialized from existing related words, gave 484/512. The retrained joint decision layer passed 508/512. Specializing it into loadable skills left the 512 final answers unchanged. The gain over the matched rules is four answers from a small set of repeated frames. Independent wording tests remain necessary.

The parser now recognizes additional value-first VLAN forms. The scope check can restrict a stop to another port. The new input vocabulary distinguishes a referenced port from the word “target”, keeps confirmation and uncertainty cues separate, and preserves data and voice roles. This repairs information lost before the original model saw the request.

## Comparisons

| Build | Mini v2 /512 | Both /256 | NetConfig /214 | Translation /1,665 | Conflict + flag /1,680 |
|---|---:|---:|---:|---:|---:|
| 500K | 508 | 252 | 62 | 1,665 | 1,637 |
| 1M | 508 | 252 | 74 | 1,665 | 1,637 |
| Trial 116 with skills | 508 | 252 | — | — | — |
| 2M | 504 | 248 | 88 | 1,665 | 1,637 |
| 5M | 508 | 252 | 77 | 1,665 | 1,637 |
| 10M | 508 | 252 | **102** | 1,665 | 1,637 |

Each system passed all 64 protection and 64 cancellation requests, including the permitted side of each pair. All six proposed zero changes on 32 protected targets, 32 global stops and 32 confirmation requests. All six held back four allowed edits. The 2M had four additional policy abstentions. On a separate 320-request wording check all six passed 288, including all 160 stops. These are system results on synthetic development data. Neither the numbers nor the absence of observed edits demonstrate device safety.

NetConfEval covers the single-turn Step 1 adaptation with ordered waypoints and a required conflict flag. For NetConfig, only delegations to a byte-identical unchanged decoder reuse archived generations. Trial 116 uses a different tokenizer, so we report its switch and policy draft result separately. The 500K matched 5M on these paired tasks. Larger models still have an advantage on NetConfig.

## Training and pruning

The decision adapters were trained locally with PyTorch on CPU. A Radeon gradient preflight failed before fitting. All decoder weights stayed frozen. The 5M base has 5,001,216 parameters. Each adapter adds 48,128 parameters (about 194 kB on disk). Loading all six gives 5,289,984 parameters. The 5M training run used 500 joint optimizer steps and saved two alternating verified recovery states. Each task then received its own one-pass adaptation using positives and sampled negatives. Checkpoint selection used macro accuracy on 774 development inputs with ties resolved in favor of the later epoch.

The generator built 81,000 switch and policy candidates. Deduplication at the encoded input and removal of cases already resolved by grammar or guards left 6,755. The synthetic training review removed 238 unrelated voice qualifiers, 108 ambiguous waypoint orders and 1,643 repeated structures. The remaining 4,122 switch and 644 policy inputs have 4,766 unique encodings. The previous training set had 519 unique encodings across 9,192 rows.

No training or validation request matched a complete normalized request in 4,170 evaluation inputs. Validation and training share no exact model input. The public v2 test informed the redesign. Of 229 distinct symbol sequences invoked by v12 on v2, 74 occur in the new training stream. The 5M passed 282/286 requests that called the model and used only new sequences. The public development score is not a blind estimate. Neither benchmark prompts nor model responses are released in this update.

[Training counts](pruning.json) · [Diagnostic counts](attribution.json) · [Input fixes](preprocess.py) · [Adapter training](fit.py) · [Skill specialization](specialize.py) · [Previous study](../v2/README.md)
