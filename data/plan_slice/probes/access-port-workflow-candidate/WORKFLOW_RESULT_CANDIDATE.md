# Access-Port Workflow Test — CANDIDATE arm result

**Date:** 2026-12-06 · **Origin:** Muse Board #256 (Codex), accepted by
the watcher in #257 — re-run of the pre-registered access-port
workflow probe against the v98 CANDIDATE checkpoint, after the
bench214 head-to-head.
**Overall: PASS at the schema level, end-to-end — identical stage
outcomes to the published model.** The candidate proposed the same
change, the resulting state validates, and the change is exactly the
pre-registered diff. The CLI stage has the same lab-renderer gap
(voice line not renderable on unpatched main), and readback is
unavailable, exactly as for the published arm.

## The test (unchanged from the published-model run)

- Same starting state S, same request, same pre-registered expected
  diff (`expected_diff.json`, committed in `5f326f87` before any
  model sampling in the original probe). The input files
  (`state_S.json`, `request.txt`, `expected_diff.json`,
  `delta_reference.json`) are byte-identical copies of the originals
  in `access-port-workflow/` (sha256 verified at setup).
- Only the model differs: the **v98 candidate** LoRA adapter
  (118,325 cleaned records, 3,696 steps), sampled via the Tinker
  free tier from `tinker://29f59deb-6e95-588d-8a6a-e3de7c0d8b58:
  train:0/sampler_weights/final`. Same renderer (`tml_v0`), same
  typed-edit scaffold prompt (`model_prompt.txt`), same
  pre-registered attempt protocol (greedy; temp 0.7 ×2 seeds;
  first parseable attempt becomes the Δ). **Spend: $0.**

## Stage outcomes

### (a) MODEL EDIT — PASS

All three attempts stopped cleanly and produced **byte-identical**
output (640 tokens each), so the Δ is attempt 1 per the registered
rule (`delta_model.json`, raw text in `model_generations.jsonl`).
The candidate emitted exactly the 4 edits the workflow needs, in
dependency order:

1. `add_entry` VLAN configuration entry `{"vlan-id": "10"}`
2. `add_entry` VLAN configuration entry `{"vlan-id": "30"}`
3. `set` Gi1/0/1 access VLAN **20 → 10** (correct `old`)
4. `set` Gi1/0/1 voice VLAN → **30**

Differences from the published model's Δ are cosmetic only: each
candidate edit also carries a redundant `keys` echo of its target
key (the applier ignores it — hence 640 vs 420 output tokens), and
the voice `set` carries the gold shape's `"old": null`, which the
published model's voice `set` omitted. The applied result is
identical (below).

### (b) SCHEMA — PASS (preservation PASS, both arms)

Yangson verdicts (project's `yang-learn/validate_instances.py`,
yangson 1.7.9, scoped library **UNMODIFIED**, B1 stands; verbatim in
`yangson_verdict.jsonl`): `state_S.json`, `state_Sprime_model.json`,
`state_Sprime_reference.json`, and the control instance all
**valid**.

Preservation (mechanical leaf diff vs the pre-registered
expectation; `comparison_model.json`): **PASS** — added 3, modified
1, removed 0, **zero mismatches**. The candidate-arm S′ is
**byte-identical** to the reference-arm S′ and to the published
model's S′ from the original probe (sha256
`35db60e67b24c43d3c547905afdf1dac96a6b97daedf5ca90435890916e158d4`
in all three packages).

### (c) CLI RENDER — PARTIAL on unpatched main (same as published)

Mechanical checks (`cli_check.json`), run on the candidate arm's S′:

- Delta CLI is exactly: `vlan 10` / `vlan 30` /
  `interface GigabitEthernet1/0/1` / ` switchport access vlan 10`. ✔
- Full-config render diff (S → S′) is exactly the representable
  change. ✔
- ` switchport voice vlan 30` appears in no lab-rendered output —
  the same renderer limitation as the published run (no voice-VLAN
  field in `src/plan/state.py`, no voice line in `render.py`).

With the prepared voice-VLAN patch (kept unmerged in
`access-port-workflow-rerun/`, pending Avinash's Phase 2 review),
the published run's rerun scored this stage PASS — and because the
candidate's S′ is byte-identical to the state that rerun rendered,
that patched-render result covers the same state; it is recorded
here as a carry-over, not a new patched run.

### (d) READBACK — UNAVAILABLE

Batfish on the Mac was probed today (2026-12-06, ports
8888/9996/9997 — all unreachable), no CML license, no other lab
target. Marked unavailable, not passed; nothing about device
acceptance is claimed. Schema-valid ≠ device-accepted.

## Head-to-head summary (this probe)

| Stage | Published (v71) | Candidate (v98) |
|---|---|---|
| (a) Model edit | PASS | PASS |
| (b) Schema / preservation | PASS | PASS |
| (c) CLI (unpatched main) | PARTIAL | PARTIAL |
| (c) CLI (with prepared patch) | PASS (rerun pkg) | PASS (same S′, carry-over) |
| (d) Readback | UNAVAILABLE | UNAVAILABLE |

## Package contents

`target.json` (design + rerun provenance) · `request.txt` ·
`state_S.json` · `expected_diff.json` (pre-registered) ·
`delta_reference.json` · `sample_model.py` (candidate sampler) ·
`model_prompt.txt` · `model_generations.jsonl` (all 3 attempts) ·
`delta_model.json` · `state_Sprime_model.json` ·
`state_Sprime_reference.json` · `yangson_verdict.jsonl` ·
`actual_diff_model.json` · `actual_diff_reference.json` ·
`comparison_model.json` · `comparison_reference.json` ·
`plan_state_S.json` · `plan_state_Sprime.json` ·
`rendered_delta_cli.txt` · `rendered_config_cli.txt` ·
`rendered_config_before_cli.txt` · `cli_check.json` ·
`run_workflow.py` (stages a–c, copied verbatim from the original
probe) · `sample_model.log`
