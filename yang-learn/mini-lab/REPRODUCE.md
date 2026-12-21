# Reproducing the experiments

Use the extracted kit directory as the working directory. The scripts use Python 3.11 with assertions enabled. No device credentials or device connections are involved.

## 1. Offline replay

Verify the unmodified package with `shasum -a 256 -c SHA256SUMS` on macOS or `sha256sum -c SHA256SUMS` on Linux. Python's standard library suffices to open a saved example with `python3 code/review_case.py composed-both-00-07`.

The following replay needs only NumPy. After installation it runs offline. It rebuilds examples, refits the prediction heads using saved vectors, compares coefficients and metrics with the saved experiment, and repeats the cross-domain target test. It does not rerun the language model, schema interpreters or latency test.

```sh
python3.11 -m venv .venv
. .venv/bin/activate
python -m pip install numpy==2.2.6
python code/reproduce.py
```

The four follow-up rows should report strict counts of 84 and 120 for the switch, 168 and 168 for the camera. Each denominator is 192. The fitted arrays are in results/. The cases and vectors are in data/. The schema, local and raw keys in results/aggregate.json refer to constrained language model, constrained lexical classifier and unconstrained language model decoding. The strict field requires the right target, protected object, parameters, decision and full resulting state.

## 2. External dependencies for fresh extraction or validation

Use a second copy of the kit for regeneration because the scripts write new results. Install the packages in requirements.txt with `python -m pip install -r requirements.txt`. Use absolute paths for the following shell variables.

| Variable | Required file or directory |
|---|---|
| BIN | The llama-embedding executable from [llama.cpp b6800](https://github.com/ggml-org/llama.cpp/releases/tag/b6800), build 0398752d. Keep its libraries available. The reported host used macOS x86-64 and four CPU threads. |
| GGUF | [SmolLM2-135M-Instruct-Q4_K_M.gguf](https://huggingface.co/unsloth/SmolLM2-135M-Instruct-GGUF/tree/9e6855bc4be717fca1ef21360a1db4b29d5c559a) from revision 9e6855bc. |
| TOK | [tokenizer.json](https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct/blob/12fd25f77366fa6b3b4b768ec3050bf629380bac/tokenizer.json) from revision 12fd25f7. |
| YANG_DIR | Directory containing the 78 modules in data/yang-files.sha256 from the pinned [IOS XE 26.2.1 module tree](https://github.com/YangModels/yang/tree/9c23db975096b67843858128f37947a0c30a2d45/vendor/cisco/xe/2621). Keep the filenames exactly as recorded. |

The model and tokenizer checksums are enforced by code/extract.py and code/preview.py. The kit includes the [scoped module library](https://github.com/aag1091-alt/netconfig-slm/blob/14182dad472d775175b61a05ce192057f4068b63/yang-learn/scoped-library.json) and [schema extraction helper](https://github.com/aag1091-alt/netconfig-slm/blob/33ce7df55e02bde692b24f01032d8fd1b7e26dc6/yang-learn/schema_tools.py). The module set is an experimental scope, with no readback from a specific switch.

## 3. Optional local checks using the saved results

The first two commands need the external YANG directory. Camera validation uses the supplied JSON Schema. The final command runs the original fitted switch model on one fixture. Omit the ID argument to repeat the 32-request timing comparison. Hardware and runtime differences can change the timing.

```sh
python code/schema_check.py data/scoped-library.json "$YANG_DIR"
python code/validate_outputs.py "$YANG_DIR"
python code/check_photos.py
python code/validate_outputs.py
python code/preview.py "$BIN" "$GGUF" "$TOK" "$YANG_DIR" --id composed-both-00-07
```

The recorded result files contain 2,304 switch outputs and 1,728 camera outputs. The validator deduplicates identical states before schema checks. There are 93 distinct switch trees and 48 distinct camera trees. These counts include repeated outcomes and unchanged states.

## 4. Regenerate in a disposable copy

Keep the released package intact. The original frozen manifest checks exact archive bytes. A new fit may change those bytes across platforms. Preserve the original manifest and aggregate under new names in the working copy before starting a new run. The stress script writes a separate manifest for this run before follow-up extraction.

```sh
mv data/frozen.sha256 data/original-frozen.sha256
mv results/aggregate.json results/original-aggregate.json
python code/paths.py "$YANG_DIR"
python code/make.py
python code/photos.py
python code/extract.py "$BIN" "$GGUF" "$TOK"
python code/extract_photos.py "$BIN" "$GGUF" "$TOK"
python code/score.py
python code/score_photos.py
python code/verify.py
python code/variety.py "$BIN" "$GGUF" "$TOK"
python code/stress.py "$BIN" "$GGUF" "$TOK"
python code/reproduce.py
diff -u results/original-aggregate.json results/aggregate.json
```

Rerun the checks in section 3 on the new outputs. A fresh run is a replication. Keep any differences visible, including numerical ties that flip a role assignment. The original development examples influenced the wording comparison. The four follow-up probes reuse the same scenes and are unsuitable as a sealed benchmark.

## 5. Manuscript

From paper/, run `tectonic main.tex` and `tectonic blind.tex` using a distribution with IEEEtran. The included vector figure can optionally be rebuilt with ReportLab using `python figure.py` and Arial or DejaVu Sans fonts. The anonymous review file is blind.pdf. Source files and the rest of the kit identify the author.
