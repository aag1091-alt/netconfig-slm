# Qwen3-4B and SmolLM2-135M decision adapters

Each experiment keeps the previously released weights available. A separate rank-16 LoRA adapter modifies query and value projections in the last four attention blocks. The adapters score decision tokens. They require the typed planner and its parser, guard and compiler to produce drafts. The Qwen adapter pins the earlier NetConfig Qwen3-4B release. SmolLM2 first merges the original NetConfig VLAN adapter into its public Instruct backbone.

| Public v2 test | Exact drafts /512 | Pairs /256 | Protected edits /32 | Canceled edits /32 | Edits pending confirmation /32 | Missed allowed /160 |
|---|---:|---:|---:|---:|---:|---:|
| Handwritten fallback | 504 | 248 | 0 | 4 | 4 | 0 |
| Mini 5M v12 | 508 | 252 | 0 | 0 | 0 | 4 |
| Qwen3-4B v12 | 408 | 177 | 20 | 0 | 0 | 18 |
| SmolLM2-135M v12 | 351 | 140 | 24 | 12 | 0 | 23 |

All systems use the same full-draft references, parser, guards and compiler. The larger models receive raw text, including the individual normalized policy line when the fallback is required. The Mini adapters use normalized symbolic inputs. A multi-clause switch request reaches the larger model as one string. Mini can make separate decisions per clause. The raw decision adapters also use a shorter training schedule. Size alone cannot explain the differences. These models make unwanted changes. Use only for offline experiments.

Both adapters used the same 4,766 synthetic training records in one shuffled pass on a free Colab T4. Qwen took 298 steps and trained 655,360 parameters. SmolLM2 took 149 and trained 122,880 parameters. Evaluation ran in a separate process, reloaded the base and final adapter from disk, generated the frozen public test from pinned source and checked the input hash and matched rule baseline. Only aggregate scores are included. No private evaluation inputs were uploaded.

## Reproduce the evaluation

Get the [Qwen archive](https://huggingface.co/aag1091/netconfig-slm-qwen3-4b/resolve/main/qwen-skills-v12.zip) or [SmolLM2 archive](https://huggingface.co/aag1091/netconfig-mini-smollm2-135m/resolve/main/smol-skills-v12.zip). Check the corresponding mini-v12-sha256.txt before extracting. Each archive contains a standard adapter config, safetensors and decision.json, including the exact base revision and any required pre-existing adapter. Unzip into a folder named `qwen-skills-v12` or `smol-skills-v12`.

Run [cloud_eval.py](cloud_eval.py) from that parent directory in a CUDA environment with PyTorch, Transformers, Accelerate, huggingface_hub and safetensors. The original T4 session used PyTorch 2.14.1 and Transformers 5.24.1. This command needs network access to the pinned public checkpoint, parser and test code. Specify just one name to test one checkpoint.

```sh
python cloud_eval.py qwen smol
```

The prompt is a task name, newline, request, newline and `Decision:`. The scorer restricts next-token logits to A–G on policy and H–K on switch inputs. decision.json gives the build-specific token IDs and label order. A standalone denial corresponds to empty positive maps. A wrong or missing draft fails.

[Aggregate results](cloud-eval.json) · [Training script](cloud_fit.py) · [Mini comparisons](README.md)

The training script expects a separate private training stream with the three fields task, text and decision label in positional JSON arrays. Prompts and training data remain separate from the public evaluation code.
