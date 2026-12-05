# Access-Port Preservation Probe — Result

**Date:** 2026-12-05 · **Origin:** Muse Board #191 (Codex), backed by Avinash in chat
**Outcome: PASS** — the composition validates, and the change touches exactly the
pre-registered leaves and nothing else.

## Target

One access port with a data VLAN and a voice VLAN, in the pinned IOS XE 26.2.1 /
Catalyst 9300 native YANG tree (bundle `bundles/xe-2621`):

- Interface `GigabitEthernet1/0/1` (list key `name = "1/0/1"`), switchport mode **access**
- Access (data) VLAN **10**, voice VLAN **30**
- CLI equivalent: `vlan 10` / `vlan 30` / `interface GigabitEthernet1/0/1` /
  `switchport mode access` / `switchport access vlan 10` / `switchport voice vlan 30`

**Base state S** (`state_S.json`): the interface entry present with only its key
leaf — no `switchport-config`, no `/native/vlan` subtree. Chosen over
"interface absent" so every added leaf is attributable to the composition
itself, not to interface creation. **S′** (`state_Sprime.json`) adds the
switchport composition plus the configuration entries for VLANs 10 and 30.

## Pre-registered expectation

`expected_diff.json` was hand-written from the schema (pyang facts via
`yang-learn/schema_tools.py`; `Cisco-IOS-XE-switch.yang` in the bundle) **before
any yangson run**, and was not edited afterwards: exactly **5 leaf additions**
(mode-access presence, access-vlan leaf = 10, voice-vlan leaf = 30, and the two
`configuration-entry` key leaves), **zero removals, zero modifications**, the
interface key leaf unchanged.

## Yangson verdict (scoped library, UNMODIFIED)

Produced by the project's own `yang-learn/validate_instances.py` (yangson 1.7.9,
`yang-learn/scoped-library.json`, module-set-id `netconfig-scoped-cat9k-2621`);
verbatim output in `yangson_verdict.jsonl`:

| Instance | Verdict |
|---|---|
| `YL-IV-01-inst.json` (control — project's known access-port instance) | **valid** |
| `state_S.json` (base) | **valid** |
| `state_Sprime.json` (data+voice composition) | **valid** |

## Diff comparison (preservation)

Mechanical leaf-by-leaf diff of the authored JSON states (`run_probe.py`;
full output in `actual_diff.json`, comparison in `comparison.json`):

- Added: **5** — exactly the 5 pre-registered leaves, values matching.
- Removed: **0** · Modified: **0** · Mismatches: **none**.
- **Preservation: PASS** — actual diff == expected diff, zero unintended leaf changes.

## Scope notes (what this does and does not show)

- The diff is computed over the authored JSON states; yangson's verdict is on
  S′ as authored. No defaults materialization is counted as a change.
- This is schema-level validation only: **schema-valid ≠ device-accepted**.
  No CLI was rendered, no Batfish run, no device readback — those remain
  separate checks, as does any holdout reservation before scale-up.
- The scoped library was used exactly as committed (blocker B1 stands);
  no library, state, or expectation was adjusted after the run.

## Package contents

`target.json` (target + base-state rationale) · `state_S.json` ·
`state_Sprime.json` · `expected_diff.json` (pre-registered) ·
`yangson_verdict.jsonl` · `actual_diff.json` · `comparison.json` ·
`run_probe.py` (re-runs the diff/comparison; exit 0 iff PASS)
