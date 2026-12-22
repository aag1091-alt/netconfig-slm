---
language: en
tags:
- pytorch
- network-configuration
- synthetic-data
- edge-ai
---

# NetConfig Mini 1M

Trial 116 is a small causal transformer trained on synthetic VLAN requests.
It previews a plan for a four-port simulation. It has no network access or
device interface. Use it for research on constrained inference only.
This is a separate model from Inkling 2 Mini and the frozen SmolLM2 study.

## Run the benchmark

Use Python 3.10+ with NumPy and PyTorch. Windows reference environment
uses Python 3.12.10, torch 2.4.1+cpu and NumPy 2.2.6.
On Jetson use an existing CUDA-enabled PyTorch environment matching the board's JetPack.
Check CUDA availability before benchmarking. Keep the board's existing PyTorch build.
Download the whole repository including the actual mini.npz file.
From the directory containing this README run the following.

```sh
sha256sum -c SHA256SUMS
python3 -c "import torch, numpy; print(torch.__version__, numpy.__version__, torch.cuda.is_available())"
python3 benchmark.py --smoke --out results/smoke.json
python3 benchmark.py --device cpu --threads 4 --passes 3 --out results/cpu.json
python3 benchmark.py --device cuda --threads 4 --passes 3 --out results/cuda.json
```

The runner refuses to overwrite results or silently fall back to CPU.
Use new filenames for each board mode. If matching a previous four-core run,
prefix commands with `taskset -c 0-3` where those cores are available.
Record board, JetPack, power mode, cooling, clock policy and other load.
If available, capture timestamped tegrastats samples at 100 ms during the
timed window and separately at idle. Report rail, sampling interval and
mean power for each window. Share only anonymized summaries and timing JSON.

## Interpret results

Each process loads FP32 weights, measures one first request, warms up on
eight requests, then runs batch-one greedy decoding in fixed order.
Latency includes feature extraction, tokenization, input transfers, full
prefix recomputation at every step and decoding to plan text. CUDA synchronizes
at request boundaries. There is no KV cache. Model load, imports, checksums,
output hashing, schema checks and device operations are outside request timing.
The report pools per-request times across passes, uses nearest-rank p95 and
computes throughput from summed request times. Peak Linux RSS covers the
process lifetime. CUDA allocator peaks overlap shared memory on Jetson.
Do not add these numbers together or compare directly with end-to-end
validation times from other pipelines.

The smoke test checks eight cases. The full test hashes all 192 outputs
per pass against the Windows reference. Exit code 2 with a saved report
indicates a parity mismatch. A mismatch can reflect numerical differences.
Parity measures reproduction of known outputs on reused development cases.
It cannot establish accuracy on unseen instructions or safe deployment.
Keep these public prompts out of training and future blind tests.

## Model and example

The 1,036,336 parameters include tied embeddings, five layers with four
attention heads each, width 128 and feed-forward width 496. Context is 256
tokens with a 510-entry vocabulary. The NPZ stores numeric tensors only.
Use the supplied custom PyTorch loader and fixed feature encoder.

```python
import json
from benchmark import ROOT, load, predict, verify
from features import parse

verify()
model = load("cpu")
prompt = json.loads((ROOT / "inputs.json").read_text(encoding="utf8"))[0]
plan = predict(prompt, *model)
print(plan)
print(parse(plan, prompt))
```

Input lines contain a placeholder heading, request, simulated port state
and voice replacement permission. The encoder aliases port and VLAN values,
tags clauses and supplies state after ten generated tokens. The model emits
a compact alias plan or an ask response. The parser resolves aliases and
encodes proposed operations as bits (1 data, 2 voice, 4 trunk). A standalone
ask can be read directly from the plan string. Parsing is not a safety check.
Unfamiliar phrasing, negation, protected ports or different topologies can
produce incorrect plans or encoding errors. Never execute predictions.
This release omits training state, evaluation labels and private run logs.
