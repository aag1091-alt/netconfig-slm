# NetConfig SLM

[NetConfig research](https://www.avinashgosavi.com/netconfig/) by [Avinash Gosavi](https://www.avinashgosavi.com/about/) ([aag1091](https://huggingface.co/aag1091)) · [Read the recovery analysis](https://www.avinashgosavi.com/post/netconfig-recovery-verification/) · [Share your agent results](https://github.com/aag1091-alt/netconfig-openenv/issues/1)

A purpose-built small language model that turns plain-English intent into correct network device configurations.

**Start:** Cisco IOS XE. **Intent format:** OpenConfig-style structured intent + natural language. **Approach:** Fine-tune, don't pretrain. **License:** Apache 2.0.

## Current research · NetConfig Mini

[**Explore the VLAN edit study**](yang-learn/edge-study/) · [Download the 135M adapter](https://huggingface.co/aag1091/netconfig-mini-smollm2-135m) · [Training tools](yang-learn/edge-training/) · [Balanced training data](yang-learn/edge-study/balanced/)

We are testing how small a model can be while deciding which changes to propose on a single C9350-48P profile running IOS XE 26.2.1. Start with the [worked example and reproducible scores](yang-learn/edge-study/README.md). The experimental 135M adapter always asked for clarification (32/192 exact). The larger Tinker comparison reached 172/192. Both used supplied port and VLAN bindings on a synthetic development set with known wording shortcuts. These are **offline experiments**. The existing published model remains available below.

<details>
<summary>Earlier project status and roadmap</summary>

> Status — 2026-11-26: dataset v1.1 (5,861 pairs, 9 families) and the first model are published. Batch 9 (ACLs, NAT/PAT, HSRP) is mid-validation toward v1.2. The project is now governed by `docs/ROADMAP.md`: a capability-driven first release (read config, check eligibility, recommend, plan edits, review changes, interpret readback) over the Phase 2 plan contract. The capability matrix and hand-authored representative examples are in `docs/CAPABILITY_MATRIX.md` and `data/capability_examples/`; the Phase 2 engine fixes are under supervisor review and bulk label generation is held until that review clears.

</details>

## Published artifacts

- Dataset: https://huggingface.co/datasets/aag1091/netconfig-slm-dataset
- Model (Qwen3-4B full fine-tune + GGUF for Ollama): https://huggingface.co/aag1091/netconfig-slm-qwen3-4b
- Progress log: https://slm.aag1091.com
- Prework post: https://avinashgosavi.com/post/building-a-purpose-built-small-model-the-prework/

Model v1 scores on the held-out test split (raw, untruncated generations): parse 100%, intent-match 92.5% (triaged), Batfish 98.8%. The publish bar is Batfish ≥95% and intent-match ≥90%.

## Why small?

- Runs on-prem / on the box, no config leaves the building
- Deterministic, auditable grammar learning — configs are a DSL, not open-ended reasoning
- Cheap to train: the published model is a full fine-tune that cost ~$3 on a rented A100

## How it works

1. **Generate from intent outward.** Each family generator samples a valid structured intent, renders the IOS XE config deterministically, and writes natural-language surface forms. Flagged candidates are dropped and regenerated, never patched.
2. **Gate every row.** Dedupe (exact + shape signature) → intent-match checker → ciscoconfparse2 parse → Batfish semantic validation.
3. **Score honestly.** Raw generations on the held-out split; intent failures triaged by hand before any number is published. `outputs/hf-job-2/DIAGNOSIS.md` documents why QLoRA could not teach the base model to stop (tied embeddings froze the stop token's output row) and why full fine-tuning fixed it.

## Repo map

- `scripts/` — family generators (`gen_batch*.py`), the intent-match checker (`intent_match.py`), Batfish validation runners, dataset builders, training/scoring utilities
- `src/plan/` — Phase 2 plan engine: typed device state, plan schema/validation, `apply()`, CLI renderer, state diff
- `docs/` — `ROADMAP.md` (governing plan), `CAPABILITY_MATRIX.md` (capabilities, record format, release scope), `PLAN_CONTRACT.md` (Phase 2 operation contract), `OPENCONFIG_AND_YANG.md` (how the open models are — and are not — used), `V0_SCOPE.md`, `PHASE1_PLAN.md`, `RELATED_WORK.md`
- `data/` — dataset builds (`v1.0/`, `v1.1/`), generated batches, Phase 2 slice (`plan_slice/`: hand-authored golden diffs + contrast triples), capability representatives (`capability_examples/`)
- `outputs/` — training job outputs, scoring records (`SCORED.json`), diagnoses

Model weights are not in this repo — they live on Hugging Face. Publish-scratch files that can carry auth headers (`outputs/hf-fullft/lfs-*.json`) are gitignored by design.

## Validation ladder

1. **Syntax** — `ciscoconfparse2` parses without error
2. **Semantics** — Batfish: interfaces up, VLANs present, routing adjacencies form as intended
3. **Emulation** — containerlab / CML boot check (deferred; the v1 gate)

Anything failing rung 1 or 2 is dropped from training data.
