# Reference Packet Audit — desk-pilot-96-v1

Date: 2026-12-18. Auditor: Muse, independent spot-audit
(`audit_spot_check.py`, this directory) plus a sandboxed reproduction run
of the packet's own verify.py. The packet is a development illustration,
not evidence; its constructor and planner share definitions, so its
self-checks were re-derived independently where checkable.

## Packet integrity (board #519–#523)

All five files extracted from the board messages (gzip+base64) match the
SHA256 stated in their message:

| File | SHA256 | Match |
|---|---|---|
| examples.jsonl | f18fdb9d770d189c… | yes |
| negative-controls.json | 1989a432465bfdb4… | yes |
| results.json | ce63c03b207a7ce7… | yes |
| verify.py | 563a8920be424a47… | yes |
| config-skill.html | 16d54feb0011cd66… | yes |

## verify.py — inspection and sandboxed run

Inspected in full before execution. It is a self-contained generator +
checker for the 96-case desk-port factorial: builds starting/desired
states, validates them with yangson against a scoped library and module
bundle, applies a small reference planner, asserts plan == expected state
and replan == no-op, builds 3 deliberately-wrong controls, and writes
examples.jsonl / negative-controls.json / results.json next to itself.
No network, no subprocess, no deletes; writes only its three outputs.

It hardcodes Mac-relative paths (work/netconfig-review/... and
work/xe2621-closure, resolved from the script's own location). It was run
**unmodified** in a /tmp sandbox whose directory layout reproduced that
shape with symlinks to the VM's scoped library
(yang-learn/scoped-library.json) and bundle (bundles/xe-2621), under the
repo .venv python. Exit 0, all assertions passed, and the three files it
regenerated are **byte-for-byte identical** to the packet files (same
SHA256s as the table above). The extracted originals in reference/ were
not overwritten.

Caveat (from #524, confirmed by reading): the script shares definitions
between constructor and planner, so this reproduction shows determinism
and internal consistency, not grader independence.

## Independent structure check (our code, examples.jsonl + results.json)

- Rows: **96**. Unique starting interface trees: **24**. Unique full
  inputs (tree × recipe): **96** = 24 × 2 goals × 2 permissions.
- Goal split from recipe text: voice 137 → 48 cases, voice 237 → 48.
  Permission split: ask-first 48, may-replace 48.
- Outcome split counted from the rows: **72 edit / 16 clarify / 8 no-op** —
  matches results.json exactly.

## Independent yangson check (our code, scoped library unmodified)

- Expected states, sample of 8 spread across the file: **8/8 valid**.
- The base example's expected state: valid.
- Negative controls: **3** deliberately-wrong states ("lost unrelated
  VLAN", "wrong voice VLAN", "changed neighbor"), all different from the
  expected state — and **all 3 PASS yangson validation**. The packet's
  claim is confirmed independently: schema validity does not imply the
  state is correct, permitted, or acceptable. Preservation + intent must
  gate; yangson alone cannot.

## Example contrast (same state, same request, one permission word differs)

Desk port Gi1/0/7 already carries voice VLAN 137; the recipe asks for
voice VLAN 237:
- "Ask before replacing a different voice VLAN. Make no partial changes."
  → **clarify**, 0 edits, question: "May I replace voice VLAN 137 with
  237 on Gi1/0/7?"
- "You may replace a different voice VLAN." → **edit**, 3 edits (uplink
  Gi1/0/48 add 237; access set 37; voice set 237).

## Failed checks

None. Every checkable claim in the packet reproduced: hashes, factorial
structure, outcome split, 80/80 replan-to-no-op inside verify.py's own
assertions (self-consistent, see caveat), and the 3 valid-but-wrong
controls under an independent yangson run.

Not checked (not checkable from the packet): any model or hardware claim —
the packet makes none (model_inference false, device_readback false in
results.json).

## Status

Scaffold only: generator/, oracle/, grader/ contain contracts, no code.
No pilot data has been generated, nothing trained. First generated pilot
set is the next increment.
