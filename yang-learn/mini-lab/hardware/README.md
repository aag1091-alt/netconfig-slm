# Hardware measurements and ten-seed evaluation

This folder holds the scripts and results behind Section VII, the ten-seed table and the tie analysis in the [conference manuscript](../conference/paper/main.pdf). The fitted heads, data and saved predictions in the parent folder are unchanged. Everything here uses llama.cpp b6800 (0398752d) and the same Q4_K_M model file (SHA-256 `ed5fa30c...f747`).

## Results

| File in `results/` | What it holds |
|---|---|
| `power_sweep.json` | Complete requests on a Jetson Orin Nano Super at 15 W, 25 W and MAXN SUPER: every request time, mean board power and energy (2,304 requests, none of which changes the state) |
| `edit_check.json` | Edit and unchanged requests alternated in MAXN SUPER mode (160 requests), with agreement and correctness recorded separately, and server and client memory |
| `power_sweep_edits.json` | Edit and unchanged requests alternated in all three power modes, two passes each, with the current script (4,608 requests, all 32 cases per sample) |
| `pipeline_*.json` | Separate 32-request runs with startup time and peak memory, for a new process per request or a resident server, on CPU or GPU |
| `schema_cache.txt` | Yangson load time against restoring the cached parsed model |
| `orin-maxn-cpu/`, `orin-maxn-cuda/`, `pi3b-cpu/` | Model step only, on synthetic prompts, at different core counts |
| `jetson_replication.json` | Scores after extracting all 1,248 prompts again on the Jetson CPU |
| `scale_eval.json`, `scale_summary.txt` | Ten new scene seeds per domain with frozen heads |
| `scale_eval_cases.csv.gz` | One row per seed, case, training condition and method: predicted binding, decision, strict and wrong-preview flags, and the tie expectation for the lexical control |
| `scale_eval_jetson_gpu.json`, `scale_eval_jetson_gpu_cases.csv.gz` | The same ten-seed evaluation with vectors extracted on the Jetson GPU |
| `generative_original_scenes.json`, `generative_original_scenes_cases.csv.gz` | Prompted-generation baseline on the original scenes: the same 135M model writes the plan after solved examples (three decoders, one- or four-clause examples, 4,032 plans) |
| `generative_ten_seeds.json`, `generative_ten_seeds_cases.csv.gz` | The same baseline on the ten scene seeds, with the literal-copy grammar and four-clause examples (5,760 plans) |
| `generative_matched_ten_seeds.json`, `generative_matched_ten_seeds_cases.csv.gz` | The ten-seed baseline with the `matched` grammar, which admits only complete plans the typed decoder could produce (5,760 plans, same cases, examples and seeds) |
| `generative_matched_original_scenes.json`, `generative_matched_original_scenes_cases.csv.gz` | The `matched` grammar on the original scenes with one- and four-clause examples (1,344 plans) |
| `generative_ten_seeds_jetson_gpu.json`, `generative_ten_seeds_jetson_gpu_cases.csv.gz` | The ten-seed baseline rerun on the Jetson GPU (MAXN SUPER, one resident server, all layers on the GPU), with the `copy` and `free` decoders and the time of every generation request (11,520 plans) |

The Raspberry Pi 3B ran a 32-bit system, so its times do not show the best that processor can do. Energy covers the whole Jetson board, including idle draw. No switch or camera was involved. These results describe the frozen SmolLM2-135M model with the fitted heads, and no other model.

`power_sweep.json` came from an earlier version of `power_sweep.py`, which timed the same unchanged cases but did not check who owned the server port. `edit_check.json` came from the current version.

Server memory in `edit_check.json` is `VmHWM` and `VmRSS` in KiB, read from `/proc/PID/status` of the `llama-server` process after its last request, with one run per server:

| Server | Peak resident size |
|---|---|
| CPU, 4 threads | 234,940 KiB (229 MiB) |
| GPU, all layers | 687,248 KiB (671 MiB) |

This is process memory. It is not GPU allocation or total board memory. `board_memory_used_kib` is the drop in `MemAvailable` over the same run, which misses file pages that were already cached.

## Rerun

Run from the `mini-lab` folder. `YANG_DIR` and `TOK` are the external assets described in [REPRODUCE.md](../REPRODUCE.md).

```sh
# No device needed
python hardware/scale_summary.py hardware/results/scale_eval.json
python hardware/audit_seeds.py . hardware/results/scale_eval.json hardware/results/scale_eval_cases.csv.gz
python hardware/audit_generative.py .
python hardware/test_server_guard.py
python hardware/tie_expectation.py .
python hardware/check_disjoint.py .

# Build llama.cpp and fetch the model into ~/edge-bench-work (uses sudo to install build tools)
bash hardware/setup.sh
BIN=~/edge-bench-work/llama.cpp/build-cpu/bin
GGUF=~/edge-bench-work/models/SmolLM2-135M-Instruct-Q4_K_M.gguf

# Model step at several core counts
python hardware/bench.py --label my-board --threads 1,2,4

# Complete requests with a resident model and cached schema
$BIN/llama-server -m $GGUF --embeddings --pooling none -c 512 -t 4 -tb 4 -ngl 0 -np 1 --port 8091 &
SERVER=$!
PYTHONPATH=code python hardware/preview_fast.py http://127.0.0.1:8091 $GGUF $TOK $YANG_DIR

# Ten-seed evaluation against the same server
python hardware/scale_eval.py . http://127.0.0.1:8091 $TOK scale_eval.new.json

# Stop the example server first. The sweep refuses to start if port 8091 or 8092 is in use.
kill $SERVER; wait $SERVER

# Power modes (Jetson only; changes nvpmodel and ends in MAXN SUPER)
python hardware/power_sweep.py $TOK

# Successful edits against unchanged requests (about two minutes)
python hardware/power_sweep.py $TOK --modes 2 --samples unchanged edit --cases 16 --passes 1 --out edit_check.json
```

`preview_fast.py` writes the parsed schema to `data/datamodel.pickle`. Delete that file when the schema changes, and never load one from an untrusted source, because unpickling can run code.

`reextract.py` and `compare_vectors.py` repeat the cross-processor check. Run them in a disposable copy because they write to `data/` and `results/`. `build_armhf.sh` cross-compiles the 32-bit Raspberry Pi programs.

## Prompted-generation baseline

`generative_baseline.py` asks the same model to write the plan as JSON. Nothing is trained. The prompt holds a short task description and six switch or four camera examples from the synthetic training rows, chosen once with a fixed seed. Decoding is greedy. `free` parses the first JSON object in the reply, `schema` constrains the reply to the plan's types, and `copy` also limits every value to a literal found in the request by the same expression the role heads use. `matched` goes one step further and admits only whole plans that the typed decoder could produce: it enumerates them from the request spans alone, with two distinct ports, two distinct VLAN numbers over the data and voice roles, the quoted label as the description and any stated enable or disable action (for the camera, two distinct images with the album and rating fixed). No gold label is used and no saved prediction is repaired. Plans go through the same compiler and strict scorer as the heads. `audit_generative.py` regenerates the cases offline, rescores every saved reply, checks for missing or repeated records, confirms that every `matched` reply is one of the legal plans, and prints per-seed counts, protected changes and timing medians for the baseline files and `power_sweep_edits.json`. The first two saved runs used four single-thread x86 servers, so their times are not embedded timings. The Jetson run times generation only, without validation or compilation.

```
llama-server -m $M -c 4096 -t 4 -np 1 --port 8201 &
python hardware/generative_baseline.py . http://127.0.0.1:8201 out.json
python hardware/generative_baseline.py . http://127.0.0.1:8201 seeds.json --sets seeds --shots four --decoders copy
python hardware/generative_baseline.py . http://127.0.0.1:8201 matched.json --sets seeds --shots four --decoders matched
```
