# Build log — corpus v98 (COMPOSITION tranche 1, cross-family access-port)

Plan: `yang-learn/CORPUS_V98_PLAN.md` (committed first, `ac577f20`).
Generator: `gen_corpus_v98.py`. Verifier: `verify_v98.py`
(independent fresh code). Date: 2026-12-05. $0 spend, no training.

## What was built

The first cross-family composition tranche: family `typed_edit`,
task_form `edit_spec`, the standard TE scaffold — except each
completion is a MULTI-EDIT typed change (2–4 edits) against a
populated starting state, composing the access-port family proven
by the Dec 5, 2026 probes (`data/plan_slice/probes/
access-port-preservation/`, `access-port-workflow/`):

- `add_entry` on `/native/vlan/configuration-entry` (create a
  missing VLAN entry),
- `set` on the target port's access (data) VLAN leaf
  `/native/interface/GigabitEthernet/switchport-config/switchport/access/vlan/vlan`,
- `set` on its voice VLAN leaf
  `.../switchport/voice/vlan/vlan`.

Every starting state carries bystanders that must survive untouched
(an already-correct access port, an existing trunk, optionally a
second access port). Eight shapes vary which pieces are already
present vs missing (plan §2): C4 (both entries missing, 4 edits),
C3a/C3b/C3c (3 edits), C2a/C2b/C2c/C2d (2 edits; C2c is data-only,
C2d starts from a wrong voice VLAN, C3c/C2b start with the access
VLAN already correct). The three leaf paths, their defining modules
(Cisco-IOS-XE-switch ×2, Cisco-IOS-XE-vlan) and revisions were read
from the pyang wide load at runtime and asserted before generation.

Per-record correctness, all mechanical: S′ produced by applying the
record's edits to S (probe applier conventions); yangson (1.7.9,
scoped library UNMODIFIED, B1 stands) validates S and S′; the
flattened leaf diff S→S′ must equal exactly the intended diff
derived from the edit set (preservation gate in-generator).

## Batches

| batch | commit | result |
|---|---|---|
| 1 — holdout first | `b9ed83e9` | 120 records (8 shapes × 15), reservations only: targets 1/0/23 / 1/0/24, VLAN ids 901–999 |
| 2 — train pool | `3c926020` | 448 records (8 shapes × 56) → train 416 / dev 32 (4 per shape to dev) |
| coverage | `43cb3324`, gh-pages `6758bcda` | generator aggregated through v98, dashboard republished |

## Counts

- train +416 → corpus train **118,332** (was 117,916)
- dev +32 → corpus dev **5,734** (was 5,702)
- holdout +120 → corpus holdouts **14,955** (was 14,835)
- by edit count (train+dev pool): 4 edits ×56, 3 edits ×168,
  2 edits ×224; holdout: 4 ×15, 3 ×45, 2 ×60.

## Drops

**None.** 568 of 568 generated candidates shipped: 0
preservation-mismatch drops, 0 prompt duplicates (against 138,764
prior prompts), 0 yangson drops. No record was relabeled or padded.

## Independent verification (`verify_v98.py`, fresh code)

- zero prompt overlap: all 568 v98 prompts disjoint from every
  earlier split, holdouts v3–v97 and the frozen benchmark v1, and
  pairwise within v98;
- reservation audit clean (holdout targets/VLAN band; train/dev
  never enter it);
- an independently written applier reproduces every stored
  after-instance from its before-instance + `fact.edits` (568/568);
- an independently written leaf flattener recomputes every S→S′
  diff and finds it exactly equal to the intended diff (568/568,
  removed always empty);
- yangson re-run on all 1,136 before/after instances: **0
  non-valid, 0 errors total**.

(First verifier run reported 472 applier errors — a bug in the
verifier's own key resolution for not-yet-existing containers, not
in the data; the generator's probe-proven applier and yangson had
already accepted those records. The verifier was fixed and the full
run is clean; the incident is recorded here rather than silently
absorbed.)

## Coverage

Flat, as planned: all three leaf paths were already evidenced by
v1-era records, so strict coverage (v3_coverage accounting) is
75,111 raw / 39,775 normalized (97.5% of the 77,026-path goal)
before and after. The coverage dashboard was still refreshed
through v98 (`coverage/regen.sh` + `publish_gh_pages.sh --push`).

## Blockers / scope notes

Unchanged: B1 (scoped yangson library unmodified — BGP/RIP/ip/ipv6
etc. stay unarbitrable), VRF_DEF_MUST, NO_RENDERER. Mode changes
(trunk→access) remain out of composition scope: no proven `set` op
exists for the mode presence leaves. Schema-valid ≠ device-accepted
applies to every record, as always.
