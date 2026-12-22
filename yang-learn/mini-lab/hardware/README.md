# Hardware measurements and ten-seed evaluation

This folder holds the scripts and results behind Section VII, the ten-seed table and the tie analysis in the [conference manuscript](../conference/paper/main.pdf). The fitted heads, data and saved predictions in the parent folder are unchanged. Everything here uses llama.cpp b6800 (0398752d) and the same Q4_K_M model file (SHA-256 `ed5fa30c...f747`).

## Results

| File in `results/` | What it holds |
|---|---|
| `power_sweep.json` | Complete requests on a Jetson Orin Nano Super at 15 W, 25 W and MAXN SUPER: every request time, mean board power and energy (2,304 requests) |
| `pipeline_*.json` | Separate 32-request runs with startup time and peak memory, for a new process per request or a resident server, on CPU or GPU |
| `schema_cache.txt` | Yangson load time against restoring the cached parsed model |
| `orin-maxn-cpu/`, `orin-maxn-cuda/`, `pi3b-cpu/` | Model step only, on synthetic prompts, at different core counts |
| `jetson_replication.json` | Scores after extracting all 1,248 prompts again on the Jetson CPU |
| `scale_eval.json`, `scale_summary.txt` | Ten new scene seeds per domain with frozen heads |

The Raspberry Pi 3B ran a 32-bit system, so its times do not show the best that processor can do. Energy covers the whole Jetson board, including idle draw. No switch or camera was involved.

## Rerun

Run from the `mini-lab` folder. `YANG_DIR` and `TOK` are the external assets described in [REPRODUCE.md](../REPRODUCE.md).

```sh
# No device needed
python hardware/scale_summary.py hardware/results/scale_eval.json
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
PYTHONPATH=code python hardware/preview_fast.py http://127.0.0.1:8091 $GGUF $TOK $YANG_DIR

# Ten-seed evaluation against the same server
python hardware/scale_eval.py . http://127.0.0.1:8091 $TOK scale_eval.new.json

# Power modes (Jetson only; changes nvpmodel and ends in MAXN SUPER)
python hardware/power_sweep.py $TOK
```

`preview_fast.py` writes the parsed schema to `data/datamodel.pickle`. Delete that file when the schema changes, and never load one from an untrusted source, because unpickling can run code.

`reextract.py` and `compare_vectors.py` repeat the cross-processor check. Run them in a disposable copy because they write to `data/` and `results/`. `build_armhf.sh` cross-compiles the 32-bit Raspberry Pi programs.
