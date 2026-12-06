# Access-Port Workflow Test — Result

**Date:** 2026-12-05 · **Origin:** Muse Board #198 item 3 (Codex) — release
milestone for the config-preview demo; Avinash directed in chat: Codex works
on his behalf, do not block it.
**Overall: PASS at the schema level, end-to-end — with one concrete CLI-stage
gap and readback unavailable.** The published model proposed the change, the
resulting state validates, and the change is exactly the pre-registered diff.
The lab CLI renderer, however, cannot emit the voice-VLAN line, so a preview
built on it today would silently drop the voice VLAN; and no lab device is
reachable for readback.

## The test

- **Starting state S** (`state_S.json`, native YANG, populated): target
  `GigabitEthernet1/0/1` is an access port on data VLAN **20** with **no voice
  VLAN**; `GigabitEthernet1/0/2` is an already-correct access port (data 20,
  voice 40); `GigabitEthernet1/0/48` is an existing trunk (allowed "20,40",
  native 20). VLAN configuration entries exist only for **20 and 40** — the
  VLANs the request needs are missing and must be created.
- **Request** (`request.txt`): put Gi1/0/1 on data VLAN **10** with voice
  VLAN **30**, creating the VLAN entries; change nothing else.
- **Pre-registered expected diff** (`expected_diff.json`, committed in
  `5f326f87` BEFORE any model sampling, never edited afterwards): exactly
  **3 additions** (voice-VLAN leaf = 30 on Gi1/0/1; configuration entries 10
  and 30) and **1 modification** (access VLAN leaf 20 → 10); zero removals;
  the trunk, the already-correct port, and the existing entries survive
  byte-identical.

## Stage outcomes

### (a) MODEL EDIT — PASS

The published adapter `aag1091/netconfig-yang-inkling-2-mini` was sampled via
the Tinker free tier from its sampler checkpoint (same weights as the HF
adapter; renderer `tml_v0`; the yang-learn typed-edit training scaffold as
the prompt — `model_prompt.txt`). All three pre-registered attempts
(greedy; temp 0.7 ×2 seeds) stopped cleanly at 420 tokens and produced
**byte-identical** output, so the Δ is attempt 1 per the registered rule
(`delta_model.json`, raw text in `model_generations.jsonl`). The model
emitted exactly the 4 edits the workflow needs, in dependency order:

1. `add_entry` VLAN configuration entry `{"vlan-id": "10"}`
2. `add_entry` VLAN configuration entry `{"vlan-id": "30"}`
3. `set` Gi1/0/1 access VLAN **20 → 10** (correct `old`)
4. `set` Gi1/0/1 voice VLAN → **30**

Notable: all 5,975 typed-edit records in the training corpus are
single-edit; this 4-edit composition is a genuine generalization, not a
memorized shape. One cosmetic deviation from the gold edit shape: the
voice `set` omits the `old` field (gold carries `"old": null`); the
applier does not use `old`, and the resulting state is unaffected.

### (b) SCHEMA — PASS (preservation PASS, both arms)

Yangson verdicts (project's `yang-learn/validate_instances.py`, yangson
1.7.9, scoped library **UNMODIFIED**, B1 stands; verbatim in
`yangson_verdict.jsonl`):

| Instance | Verdict |
|---|---|
| `state_S.json` (starting state) | **valid** |
| `state_Sprime_model.json` (S + model Δ) | **valid** |
| `state_Sprime_reference.json` (S + reference Δ) | **valid** |
| `YL-IV-01-inst.json` (control) | **valid** |

Preservation (mechanical leaf diff vs the pre-registered expectation;
`comparison_model.json`, `comparison_reference.json`): **PASS for both
arms** — added 3, modified 1, removed 0, **zero mismatches**. The
model-arm S′ and the reference-arm S′ are byte-identical.

### (c) CLI RENDER — PARTIAL (representable subset exact; voice line not renderable)

The lab renderer (`src/plan/render.py`) operates on the plan-slice state
model, so the native states were translated mechanically into that model
(`plan_state_S.json`, `plan_state_Sprime.json`) and rendered with
`render_delta` (equivalent plan Δ) and `render_config` (full S′).
Mechanical checks (`cli_check.json`):

- Delta CLI is exactly: `vlan 10` / `vlan 30` /
  `interface GigabitEthernet1/0/1` / ` switchport access vlan 10`. ✔
- Full-config render diff (S → S′) is exactly the representable change:
  the two new VLAN blocks and the access-VLAN line 20 → 10; nothing else. ✔
- **By eye:** the rendered S′ config otherwise matches the target CLI
  equivalent line-for-line (trunk native/allowed and the untouched port
  render correctly).

**Gap:** ` switchport voice vlan 30` appears in **no** lab-rendered output.
`src/plan/state.py` has no voice-VLAN field and `render.py` emits no voice
line — the same gap also drops Gi1/0/2's existing voice VLAN 40 from its
rendered block, so this is a renderer limitation, not an error in this
change. **A config preview built on the lab renderer today would show an
incomplete configuration for any port with a voice VLAN.** That is the
concrete blocker this milestone surfaces for the demo's CLI stage.

### (d) READBACK — UNAVAILABLE

No lab device is reachable: Batfish on the Mac was probed today
(2026-12-05, ports 8888/9996/9997 — all unreachable), there is no CML
license, and no other lab target exists. Batfish would in any case be a
semantic check, not a device readback. This stage is marked unavailable,
not passed; nothing about device acceptance is claimed. As throughout
this project: **schema-valid ≠ device-accepted.**

## Δ format decision (recorded in target.json)

The Δ used is the **yang-learn typed-edit (edit_spec)** format — the only
Δ format the published adapter was trained to emit (the src/plan contract's
bulk label generation was held, per PLAN_CONTRACT §8), the only one that
applies to native YANG state for yangson validation, and the only one that
can express a voice VLAN at all: the src/plan contract (§2) has **no
voice-VLAN operation**, its state model has no voice field, and its
renderer has no voice line. Extending the plan contract + renderer with a
voice-VLAN operation is the natural follow-up this test points to.

## Package contents

`target.json` (design, Δ-format decision, sampling protocol) ·
`request.txt` · `state_S.json` · `expected_diff.json` (pre-registered) ·
`delta_reference.json` (hand-written reference Δ) · `sample_model.py`
(Tinker sampler) · `model_prompt.txt` · `model_generations.jsonl`
(all 3 attempts) · `delta_model.json` (the model's Δ) ·
`state_Sprime_model.json` · `state_Sprime_reference.json` ·
`yangson_verdict.jsonl` · `actual_diff_model.json` ·
`actual_diff_reference.json` · `comparison_model.json` ·
`comparison_reference.json` · `plan_state_S.json` ·
`plan_state_Sprime.json` · `rendered_delta_cli.txt` ·
`rendered_config_cli.txt` · `rendered_config_before_cli.txt` ·
`cli_check.json` · `run_workflow.py` (stages a–c; re-runs end-to-end)

Run note: the first full run of `run_workflow.py` was cut short by a
runtime restart after the diff stage; the remaining artifacts were
produced by the same code paths (the project validator invoked directly,
and `cli_stage` from the same module). No artifact was hand-edited.
