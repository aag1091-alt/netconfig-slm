# Corpus v98 plan — COMPOSITION tranche 1 (cross-family, access-port family)

First cross-family composition tranche, per Muse Board #176/#210
coordination (Codex) and the passed access-port probes
(`data/plan_slice/probes/access-port-preservation/`,
`data/plan_slice/probes/access-port-workflow/`, Dec 5, 2026). The
hourly loop's depth tranches continue in parallel; this plan file is
the v98 slot marker. Corpus v1–v97 files are FROZEN — this tranche
only adds new files. Method is the established one, unchanged:
facts ONLY via pyang (`schema_tools.py`), verdicts ONLY via yangson
1.7.9 against the scoped library (`scoped-library.json`)
UNMODIFIED — blocker B1 stands. Drops are reported, never relabeled
or padded. $0 spend, no training.

Baseline at plan time: train 117,916 / dev 5,702 / holdouts 14,835
(through v97); strict coverage 75,111 raw / 39,775 normalized
(97.5% of the 77,026-path goal).

## 1. What a composition record is

Family `typed_edit`, task_form `edit_spec` — the same scaffold,
prompt and completion format as every earlier TE record — except the
completion carries a MULTI-EDIT typed change (2–4 edits) against a
non-trivial populated starting state, instead of the single edit of
all 5,975 earlier TE records. The composition family is the
access-port workflow the probes proved end-to-end:

- `add_entry` on `/native/vlan/configuration-entry`
  (key `vlan-id`, string) — create a missing VLAN entry;
- `set` on
  `/native/interface/GigabitEthernet/switchport-config/switchport/access/vlan/vlan`
  — the target port's data (access) VLAN;
- `set` on
  `/native/interface/GigabitEthernet/switchport-config/switchport/voice/vlan/vlan`
  — the target port's voice VLAN.

All three paths are arbitrated facts: the workflow probe's
pre-registered expected diff records the pyang basis for the two
set paths (leaf, union incl. uint16 1..4094, no when/must), and the
generator re-derives the three paths + module revisions from the
pyang wide load at runtime and asserts their presence — a path the
facts do not carry aborts the build (plan-time NO-GO), it is never
assumed. The starting state S uses the probe's raw-JSON encoding
(mode case `Cisco-IOS-XE-switch:access`/`trunk` presence leaves,
access/voice VLANs as nested `Cisco-IOS-XE-switch:vlan`
container+leaf, VLAN definitions as `configuration-entry` entries
keyed by `vlan-id` as a string) and always contains bystanders that
must survive untouched: an already-correct access port and an
existing trunk, plus the configuration entries their VLANs imply.

Correctness per record, all mechanical:
1. S and the resulting S′ both validate `valid` with yangson
   against the scoped library (unmodified);
2. the record's edits are applied by the generator's applier to a
   deep copy of S to produce S′ — S′ is never hand-written;
3. the flattened leaf diff S→S′ (the probes' path convention: JSON
   keys joined by `/`, list entries keyed by their key leaf in
   brackets, `{}` counts as a leaf) EQUALS exactly the intended
   diff derived from the edit set — added/removed/modified leaves
   beyond the edit set, or a missing intended leaf, is a
   preservation failure: the record is DROPPED and counted, never
   repaired or relabeled.

Mode changes (trunk→access etc.) are OUT of scope: no proven `set`
op exists for the mode presence leaves, so every target port starts
already in access mode. Any composition shape that cannot be
verified by 1–3 is dropped and reported, not shipped.

## 2. Composition shapes (edit count 2–4)

The request always targets ONE port: give it data VLAN D and (in
voice shapes) voice VLAN V. Which pieces are already present in S
varies by shape:

| shape | edits | what's missing in S |
|---|---|---|
| C4  | add D entry, add V entry, set access, set voice | both entries; port has wrong/no access VLAN, no voice |
| C3a | add V entry, set access, set voice | voice entry only |
| C3b | add D entry, set access, set voice | data entry only |
| C3c | add D entry, add V entry, set voice | both entries; access already = D |
| C2a | set access, set voice | nothing (both entries exist) |
| C2b | add V entry, set voice | voice entry; access already = D, data entry exists |
| C2c | add D entry, set access | data entry; data-only request (no voice) |
| C2d | set access, set voice (old voice = wrong value) | nothing; port carries a wrong voice VLAN |

Sub-variation, drawn deterministically (seeded) per record: target
port starts with a wrong access VLAN value or with no access VLAN
leaf (`old: null`); bystander set (1–3 extra interfaces: the
already-correct access port, the trunk with varying allowed/native
VLANs, optionally a second access port on other VLANs); the set of
pre-existing configuration entries; instruction phrasing (3 template
variants whose clauses track exactly the edits required — an entry
is only mentioned as to-create when the shape creates it).

## 3. Reservations (holdout first)

Holdout-v98 is generated BEFORE any train/dev record, from a
disjoint parameter space, and is never reused for train:

- target interfaces: holdout `1/0/23`, `1/0/24` ONLY; train/dev
  targets come from `1/0/1`–`1/0/12`, `1/0/25`, `1/0/26`;
- data/voice VLAN ids: holdout draws from 901–999; train/dev from
  10–899;
- bystander VLANs likewise band-separated (holdout 901–999,
  train/dev 10–899).

On top of the parameter separation, every v98 prompt (holdout,
train, dev) is deduped in-generator against EVERY earlier split,
holdout (v3–v97) and the frozen benchmark v1 (209 prompts), and the
finished holdout is re-checked by independent fresh code
(`verify_v98.py`) before the tranche is finalized. Zero overlap is
a hard gate, not an aspiration.

## 4. Sizing

Holdout: ~120 records across all 8 shapes. Train/dev pool: the 8
shapes × seeded variants, target ≈330–420 train + ≈30 dev after
dedupe and drops. If the verifiable design supports less, ship what
verifies and say so plainly in the build log — a smaller verified
batch beats a padded one. IDs: train/dev `V98-TE-NNNN`,
holdout `V98-HTE-NNN`; splits `train` / `dev` / `held_out_v98`;
origins `template_composition_v98` / `template_composition_v98_holdout`;
scenario groups `comp98:<shape>:v<n>`. Before/after instance files
under `corpus/instances_v98/comp98/` (holdout under
`comp98_holdout/`), referenced from each record's `fact`.

## 5. Artifacts and verification

- `gen_corpus_v98.py` (generator; holdout part first, batch-guarded
  like v97), parts under `corpus/parts_v98/`;
- `corpus/train_v98_additions.jsonl`, `corpus/dev_v98_additions.jsonl`,
  `corpus/holdout_v98.jsonl`;
- `corpus/BUILD_V98_LOG.md`, `corpus/manifest_v98_addendum.json`;
- `verify_v98.py` — INDEPENDENT checker (fresh code, not the
  generator): reloads the three output files; asserts zero prompt
  overlap vs all prior splits/holdouts/benchmark; re-applies every
  record's `fact.edits` to its before-instance and compares to the
  after-instance byte-for-byte (canonical JSON); recomputes the
  leaf diff and checks it equals the intended diff; re-runs yangson
  on every after-instance (and spot before-instances). 0 errors
  required to finalize.
- Coverage: the three leaf paths are already evidenced by earlier
  tranches, so strict coverage is expected FLAT (75,111 raw /
  39,775 normalized); the dashboard is still refreshed the standard
  way (`coverage/regen.sh` + `publish_gh_pages.sh --push`) and the
  aggregate commit follows the finalize commit.
- Direct-to-main commits, NEVER a Co-Authored-By trailer.
