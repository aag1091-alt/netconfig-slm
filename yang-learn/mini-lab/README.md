# Training Small Language Models for On-Device Tasks with Schema-Guided Synthetic Data

This package contains the switch and simulated camera experiments, fitted ridge heads, cached SmolLM2-135M-Instruct features and manuscripts. It works offline after installing NumPy. It uses synthetic records and makes no device connections.

## Which paper?

- [Zenodo v1](https://doi.org/10.5281/zenodo.25432034) corresponds to [paper/main.tex](paper/main.tex) and its [archived PDF](paper/main.pdf) in the original handoff.
- The [eight-page review revision](conference/paper/main.pdf) has [separate source](conference/paper/main.tex). Both manuscripts use the same rows in Tables III and IV. The revision adds a tie-averaged row, a ten-seed table and embedded hardware measurements.
- [hardware/](hardware/README.md) holds the scripts and results for those additions.
- Each source directory has its own framework.pdf. Run `tectonic main.tex` inside the appropriate directory with IEEEtran available. Use a copy to preserve the supplied PDF.
- Reference [5] points to the [earlier VLAN adapter study at 33ce7df](https://github.com/aag1091-alt/netconfig-slm/tree/33ce7df55e02bde692b24f01032d8fd1b7e26dc6/yang-learn/edge-study). The two-domain study was added later. In the review revision, reference [8] points to it at commit e79caf05.

## Rebuild Tables III and IV

Use Python 3.11 or 3.12 from this directory with assertions enabled.

```sh
python -m pip install numpy==2.2.6
python -B -X utf8 code/tables.py
```

The command verifies the package hashes, regenerates examples, refits both methods, compares coefficients, and replays the saved heads against all stored predictions. It checks the audit, prints LaTeX rows and compares those rows with both manuscripts. It reports any differences from a fresh fit separately. It does not download or rerun the language model.

**Windows replication caveat.** On Python 3.12.10 and NumPy 2.2.6, saved coefficients reproduce all 4,032 prediction records and both tables. A fresh fit changes 60 predictions in the single-template switch lexical control. Strict passes rise from 72 to 96 of 192 and wrong previews fall from 64 to 50. Near-tied role assignments are sensitive to numerical differences. The original strict refit command in [REPRODUCE.md](REPRODUCE.md) stops at `net_stress_single_` on this PC. Its checks are unchanged. The saved-head replay reports the archived result. Do not substitute the refit score for the paper value.

## Experiment map

| Question | Files |
|---|---|
| How are synthetic examples made? | [Switch](code/make.py), [camera](code/photos.py), [four training wordings](code/variety.py) |
| How are frozen vectors extracted? | [Switch](code/extract.py), [camera](code/extract_photos.py), [dependency versions and external assets](REPRODUCE.md) |
| Where are the ridge heads and lexical baseline? | [common.py](code/common.py) implements ridge, fit, context, tag and replay. Methods are schema for typed SmolLM2, local for typed lexical and raw for unconstrained predictions. |
| How do typed predictions become previews? | [Switch](code/score.py) and [camera](code/score_photos.py) |
| Which prompts make up Table IV? | [stress.py](code/stress.py) defines styles 0–3 in table order. Each reuses the same 48 cases per domain. These are diagnostics, not independent scenes. |
| Where are the outputs? | [data](data) holds examples and vectors. [results](results) holds fitted heads, scores and per-case predictions. [audit.py](conference/audit.py) checks the later analysis. |

Table III groups switch and camera cases by familiarity. Its columns compare one and four training wordings within each method. Table IV groups the same two training conditions by domain. The first four rows report strict typed SmolLM2 successes. The last row reports the typed lexical totals.
