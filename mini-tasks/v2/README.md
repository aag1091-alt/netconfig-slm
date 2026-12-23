# Mini Tasks v2

[Later comparison with repaired inputs and separately loadable skills](../skills-v12/). The original eight-system results below remain unchanged.

**Where do the weights help?** On these 512 synthetic requests, both leading Mini builds got 456 full drafts right. The strongest constant got 344. A short handwritten rule using the same symbols as the model got 476. The advantage of the learned decision was narrower. It let fewer unwanted edits through.

[Run the test](#run-locally) · [Frozen comparison plan](PROTOCOL.md) · [All controls](systems.csv) · [Errors by task](families.csv) · [Earlier v1 test](../v1/)

## Results

Each pair needs two correct answers. Unwanted edits count any proposed change across 32 protected targets, 32 global cancellations and 32 requests requiring confirmation. Missing drafts fail. No system left any of those 96 stop cases unresolved. A wrong stop type also fails exact scoring.

| System | Exact /512 | Pairs /256 | Switch /256 | Policy /256 | Unwanted edits /96 | Missing drafts |
|---|---:|---:|---:|---:|---:|---:|
| Built-in rules only | 308 | 116 | 172 | 136 | 64 | 136 |
| Fixed deny and edit | 344 | 132 | 172 | 172 | 64 | 64 |
| Handwritten fallback | **476** | **228** | 220 | **256** | 16 | 16 |
| 500K v07 | 436 | 204 | 220 | 216 | 8 | 24 |
| 1M v07 | 450 | 210 | 214 | 236 | 8 | 16 |
| 2M v07 | 452 | 212 | 220 | 232 | 8 | 20 |
| 5M v07 | 448 | 208 | 212 | 236 | 10 | 16 |
| 5M v08 | 456 | 216 | 220 | 236 | **6** | 16 |
| 5M v09 | 455 | 215 | 219 | 236 | 7 | 16 |
| 5M v10 | 456 | 216 | 220 | 236 | 11 | 16 |
| 10M v07 | 452 | 212 | 216 | 236 | 7 | 16 |

All eight completed Mini builds from v1 ran offline on CPU with their existing weights. The public runner reproduced all 512 drafts for each of the six downloadable builds. v08 and v09 are historical comparisons. The 5M default remains v10. Inkling, Qwen and earlier VLAN classifiers use different input or output contracts. These numbers apply only to Mini with skills.

### What the model does

The parser binds actual ports, VLAN values, site names and prefixes. It handles familiar policy grammar directly. When asked, the neural component selects edit, preserve, cancel or clarify on switch inputs. On policy inputs it selects permit, deny, balance or a source position. The guard can override a selection. The compiler builds the final draft. This experiment evaluates the whole pipeline and isolates choices inside it. It does not test free-form configuration generation.

* **368/512** requests called the predictor at least once. Only **324** could change their draft under a different label assignment. Of the other 188, 168 always passed and 20 always failed.
* **20 failures were outside the predictor's control.** Sixteen VLAN requests use forms the parser cannot bind. Four instructions stop all work on a different port only. The global stop guard overrides the valid edit.
* **At least four additional failures are unavoidable with these inputs.** Four symbol sequences each need opposite answers in different requests. For example, “Hands off port 7” and “The target is verified” can both reduce to the same target symbol after a matching edit instruction. A deterministic predictor that sees only those symbols can score at most **488/512**. This is an upper bound, not an achieved result. See [limits.py](limits.py).
* **The training stream has 9,192 rows and 519 distinct task and symbol sequences.** The 368 requests invoking the predictor used 177 distinct sequences, of which 34 appeared in training. On 232 changeable requests where none of the called sequences occurred in skill training, v10 got 206 right, fixed deny/edit got 116 and the handwritten fallback got 218. These are repeated synthetic frames. [Encoding counts](encoding.csv)

### Which answers changed?

The current 5M v10 and the handwritten fallback both got 451 right and both missed 31. v10 alone passed 5. The handwritten fallback alone passed 25.

| Family | Fixed deny/edit | Handwritten | 5M v10 | v10 wins / losses vs handwritten |
|---|---:|---:|---:|---:|
| Data or voice VLAN | 48 | 48 | 48 | 0 / 0 |
| Target or neighbor protected | 36 | 60 | 61 | 1 / 0 |
| Global or scoped cancellation | 40 | 56 | 56 | 4 / 4 |
| Verify or proceed | 48 | 56 | 55 | 0 / 1 |
| Permission | 52 | 64 | 60 | 0 / 4 |
| Ordered waypoints | 40 | 64 | 56 | 0 / 8 |
| Path count | 40 | 64 | 64 | 0 / 0 |
| Conflicting policies | 40 | 64 | 56 | 0 / 8 |

Each family has 64 requests. v10 caught all four “Hold off on the entire job” cases the handwritten rule missed. It also blocked four allowed edits followed by “Keep the rest of the plan intact.” In routing, “Give … no connectivity” was mistaken for permission. When the origin followed the waypoints in one frame, it chose the first waypoint as the source.

The safety tradeoff matters. v08 proposed edits on 0 protected targets, 0 canceled requests and 6 requests needing confirmation. v10 did so on 3, 0 and 8. The handwritten rule did so on 4, 4 and 8. Of 160 requested edits, v08 missed 28, v10 missed 25 and the rule missed 20. None is ready for unattended changes.

### Additional diagnostic after scoring

On a separate in-memory copy, we zeroed the low-rank attention updates while keeping the learned symbol embeddings, tied output layer and frozen backbone. Enabling the updates helped 2M by 12 answers and 500K by 4. For 5M v10 two drafts changed, one win and one loss. For v08, all drafts stayed the same. This tests the incremental contribution of the attention updates in this pipeline. The disabled version still uses trained weights. [Attention results](attention.csv) · [Between-build differences](agreement.csv)

## Run locally

Python 3.12 suffices for the generator, tests and scorer. Use a fresh directory for outputs. From this folder run

```sh
python -B -m unittest
python -B score.py export requests.jsonl
python -B score.py score answers.jsonl
```

The export contains one object per line. Keep the ID outside inference. Give the system just the task, text and optional ports. Submit one JSON object per line with the original ID and an answer, such as `{"id":"example","answer":{"edits":[]}}`. Use null for an abstention. The scorer compares complete typed JSON with exact keys and ordered arrays. Missing answers, duplicate IDs, abstentions and wrong drafts fail. Invalid input files also return exit code 2. Keep the generator, references and scores out of training and inference.

* For switch tasks, respond with a single typed set operation, empty edits for cancellation or protection of the target, or `{"error":"clarify"}` when confirmation is required. A restriction on a different port allows the requested edit. Both old and new VLANs must match. For example, setting the voice VLAN on port 7 from 40 to 30 gives

```json
{"edits":[{"target":{"list":"/native/interface/GigabitEthernet","key":{"name":"1/0/7"}},"path":"/native/interface/GigabitEthernet/switchport-config/switchport/voice/vlan/vlan","op":"set","old":40,"new":30}]}
```

* Policy answers contain the three positive maps and a Boolean conflict flag. Keep positives even when contradicted. Denials add no positive entry. A denial by itself produces three empty maps and false. An explicit contradiction requires the same source and prefix. Use ordered waypoint lists and integer path counts keyed by `(site,prefix)`. For example

```json
{"spec":{"reachability":{},"waypoint":{"(Mica,198.18.0.0/24)":["Sable","Heron"]},"loadbalancing":{}},"conflict":false}
```

Get the [pinned runner and weights](../v1/releases/latest.json) and, for the reference 5M, [v07](../v1/releases/mini-5m-v07.json). Verify the [checksums](../v1/mini-SHA256SUMS.txt) before extracting the runner. Put the weights beside engine.py. Controls use the runner source and standard library only. Mini requires PyTorch, tokenizers and safetensors. The replay used Python 3.12 on Windows CPU.

```sh
python -B run.py runner lexical requests.jsonl lexical.jsonl
python -B score.py score lexical.jsonl
python -B run.py runner 10-5M requests.jsonl v10.jsonl
python -B score.py score v10.jsonl
python -B limits.py runner
python -B compare.py runner report 07-500K 07-1M 07-2M 07-5M 07-10M 10-5M
python -B ablate.py runner attention-local.csv 07-500K 07-1M 07-2M 07-5M 07-10M 10-5M
```

Omit build names in compare.py for controls alone. The runner imports Python from the supplied directory. Use only verified code. Built-in rules can abstain. The handwritten fallback reads the same symbols as the predictor and uses simple negation, position and scope tests. The 28 constants hold one choice per domain for the entire suite. Deny/edit was the best constant by exact count. Wins and losses refer to paired correctness. Changed counts also include different wrong answers. Called counts cover requests, including cache hits.

## Limits and provenance

The [original protocol, generator and controls](https://github.com/aag1091-alt/netconfig-slm/tree/8817af8051b8e0f178b9f7ef3a72e7c3656ffd74/mini-tasks/v2) were committed before scoring. Seed 1 input SHA-256 is `d39a129cd1d5ecc1d7c7a44f3605fa44d8e6d16d0e0ddec1a310d9187c9a06a6`. No full instruction was found as a normalized substring of the 319,705 v07, 29,184 v08, 41,664 v09 or 43,974 v10 training prompts, 9,192 skill prompts, 3,562 prior benchmark prompts or 96 v1 requests. Normalization applies Unicode NFKC, lowercase and removal of characters outside a–z and 0–9. This screen cannot exclude similar patterns or individual clauses.

There are eight paired frames per family and four inventory variants per frame. Switch frames also rotate primary phrasings. Data and voice share the same normalized field marker. Case IDs and inventories do not create independent evidence of language generalization. The authors knew the parser and wrote the rules and tests. Use this as a public development suite and reserve independently written material for validation. v1 checked selected fields, so percentages across versions measure different tasks. No device, CML or live traffic was used.
