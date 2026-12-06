# Access-Port Workflow Rerun — Result (with the prepared voice-VLAN patch)

**Date:** 2026-12-05 · **Origin:** Muse Board #202 (Codex), accepted in
#203 with the constraint that Avinash's Phase 2 review still gates
`src/plan`: the fix is **prepared and verified for review, NOT merged**.
**Overall: model edit PASS · schema PASS · CLI PASS with the prepared
patch applied (patch not yet merged) · readback UNAVAILABLE.** The one
gap the original workflow run surfaced — the lab renderer could not
emit ` switchport voice vlan` — is closed by the patch in this folder;
everything else reproduces the original run exactly.

## The patch (prepared for review, not merged)

`voice_vlan_renderer_fix.patch` — 6 files, 287 insertions, 7 deletions;
applies cleanly to pristine main (`git apply --check` verified after
the working tree was reverted):

- `src/plan/state.py` — interfaces carry `voice_vlan` (int, or null =
  none) alongside `access_vlan`; `new_interface()` gains the field
  (default None). Pre-fix states without the key remain valid: every
  read is `.get()`-based, so the field is treated as unset.
- `src/plan/schema.py` — new operation `set_voice_vlan`, validated
  exactly like `set_access_vlan` (integer id in 1–4094, not reserved,
  and the VLAN must already exist in S — the compiler never invents
  VLANs); `validate_state` gates `voice_vlan` as int-or-null.
- `src/plan/apply.py` — `set_voice_vlan` sets the field only; mode and
  admin state are never touched (same rule as `set_access_vlan`).
- `src/plan/cascades.py` — `primary_paths` authorizes exactly
  `interfaces.<name>.voice_vlan` for the new operation.
- `src/plan/render.py` — `render_delta` emits
  ` switchport voice vlan <n>` for `set_voice_vlan`;
  `render_config` emits the voice line for access ports that have one.
- `scripts/test_voice_vlan.py` — new regression suite (below).

**`src/plan` on main is unmodified.** After verification the working
tree was reverted; `git status`/`git diff HEAD` for `src/plan` and
`scripts/` are empty, and the baseline suite re-passes (below).

### Tests, with the patch applied

- New regression `scripts/test_voice_vlan.py`: **11/11** — state
  round-trip + legacy (key-less) states; set_voice_vlan validates,
  applies, and changes exactly the one authorized leaf; five rejection
  cases (nonexistent VLAN, out-of-range, reserved 1002, string id,
  unknown interface) refused by validate/apply/render alike; delta CLI
  emits the voice line; **(a)** Gi1/0/2 voice 40 rendered and untouched
  by an unrelated edit; **(b)** Gi1/0/1 renders voice 30 in the full
  config; validate_state gates a malformed (string) voice_vlan.
- Existing suite, unchanged results vs the unpatched baseline:
  golden diffs **15/15**, entry points **41/41**, CLI lab check
  **15/15**, capability examples **31/31**, paired goldens **9/9**
  (**111/111**). The same five suites re-pass after the revert,
  confirming main is byte-for-byte the pre-patch behavior.

## Stage outcomes (rerun)

Same starting state S, same request, same pre-registered
`expected_diff.json` — all read from the original package, unedited.
Runner: `run_rerun.py` in this folder (original runner's applier /
diff / compare / yangson code paths imported unchanged).

### (a) MODEL EDIT — PASS (reproduced from the recorded generations; no new sampling)

The original selection rule re-applied to the recorded
`model_generations.jsonl` selects attempt 1, and the resulting Δ is
identical to the recorded `delta_model.json` — the same 4 edits
(create VLAN entries 10 and 30; set Gi1/0/1 access 20 → 10; set
Gi1/0/1 voice → 30). No Tinker call was made; $0 spent.

### (b) SCHEMA — PASS (preservation PASS, both arms)

Yangson verdicts (project validator, yangson 1.7.9, scoped library
UNMODIFIED, B1 stands; `yangson_verdict.jsonl`): `state_S.json`,
`state_Sprime_model.json`, `state_Sprime_reference.json` and the
control `YL-IV-01-inst.json` all **valid**. Preservation vs the
pre-registered expected diff: **PASS for both arms** (added 3,
modified 1, removed 0, zero mismatches). Both regenerated S′ files are
**byte-identical** to the original run's — the schema stage reproduces
exactly.

### (c) CLI RENDER — PASS, with the prepared patch applied (the patch is NOT yet merged)

Rendered with the patched `src/plan` in the working tree; the native
states were translated into the plan model **with the voice VLAN
carried** (the original translation documented dropping it), and the
equivalent plan Δ gains the `set_voice_vlan` step the unpatched
contract could not express. All mechanical checks pass
(`cli_check.json`):

- Delta CLI is exactly: `vlan 10` / `vlan 30` /
  `interface GigabitEthernet1/0/1` / ` switchport access vlan 10` /
  `interface GigabitEthernet1/0/1` / **` switchport voice vlan 30`**.
- Full-config render diff (S → S′) is exactly the change: the two new
  VLAN blocks, the access line 20 → 10, and the new voice line;
  nothing else.
- Gi1/0/1's rendered block carries ` switchport voice vlan 30`;
  Gi1/0/2's block carries ` switchport voice vlan 40` in **both**
  renders and is byte-identical before/after — the pre-existing voice
  VLAN the old renderer silently dropped now survives.

This stage passes **only** with the prepared patch applied. On
unpatched main it remains PARTIAL, exactly as the original
WORKFLOW_RESULT.md records, until the Phase 2 review merges the patch.

### (d) READBACK — UNAVAILABLE

Re-probed today (2026-12-05) from the Muse VM: Batfish on the Mac
(tailnet address, ports 8888/9996/9997) is unreachable on all three
ports; there is no CML license and no other lab target. Marked
unavailable, not passed; nothing about device acceptance is claimed.
As throughout this project: **schema-valid ≠ device-accepted.**

## Deliberately out of scope (for the reviewer to decide)

1. **delete_vlan cascade for voice_vlan.** The patch does not clear a
   port's `voice_vlan` when that VLAN is deleted (IOS XE would). The
   contract's §3 cascade rules and `cascades.py`'s permitted paths
   would need a matching extension — a contract decision, not part of
   this narrow state/validation/render fix. Until it is decided,
   deleting a voice VLAN can leave a dangling `voice_vlan` in state
   (validate_state checks shape, not referential integrity — the same
   posture it already takes for `native_vlan`).
2. **docs/PLAN_CONTRACT.md** has no voice-VLAN entry; a §2 operation
   addition should accompany the merge. The patch touches code + tests
   only.
3. Plan-contract bulk label generation remains held per
   PLAN_CONTRACT §8 — unchanged by this patch.

## Package contents

`voice_vlan_renderer_fix.patch` (the prepared fix) · `run_rerun.py`
(stages a–c; re-runs end-to-end — apply the patch first) ·
`delta_model.json` (re-selected, identical to the original) ·
`state_S.json` · `state_Sprime_model.json` ·
`state_Sprime_reference.json` · `actual_diff_model.json` ·
`actual_diff_reference.json` · `comparison_model.json` ·
`comparison_reference.json` · `yangson_verdict.jsonl` ·
`plan_state_S.json` · `plan_state_Sprime.json` (now carrying
`voice_vlan`) · `rendered_delta_cli.txt` · `rendered_config_cli.txt` ·
`rendered_config_before_cli.txt` · `cli_check.json` ·
`RERUN_RESULT.md` (this file).
