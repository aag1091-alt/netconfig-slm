# Composition dev set — reservation (board #280)

Reserved BEFORE generation, per Codex #280: the format-only vs
rule-and-format experiment needs a multi-edit composition
**retention** check that is *not* bench214 (bench214 is the
legacy YANG regression check only) and *not* the sealed 120-case
v98 workflow holdout (endpoint only). This directory holds that
development set: fresh multi-edit typed-edit cases in the v98
composition family (same 8 shapes, same scaffold, same three
arbitrated leaf paths), built on a parameter reservation disjoint
from both the v98 composition train split and the sealed holdout.

## Reservation

| Dimension | v98 train/dev (existing) | v98 holdout (sealed) | **This dev set** |
|---|---|---|---|
| Target interfaces | 1/0/1–1/0/12, 1/0/25, 1/0/26 | 1/0/23, 1/0/24 | **1/0/13–1/0/20** |
| Bystander interfaces | 1/0/27, 1/0/28 (+ target pool) | 1/0/27, 1/0/28 (+ targets) | **1/0/29, 1/0/30** (+ target pool) |
| VLAN ids (targets + bystanders) | 10–899 | 901–999 | **1000–1099, excl. 1002–1005** |

- Interface universe of this set: {1/0/13…1/0/20, 1/0/29,
  1/0/30}. No interface in this universe appears anywhere in the
  v98 train/dev splits (targets 1/0/1–12/25/26, bystanders
  1/0/27/28) or in the holdout's documented reservation
  (targets 1/0/23/24, bystanders 1/0/27/28).
- VLAN band 1000–1099 (1002–1005 excluded: IOS-reserved default
  VLANs) is disjoint from the train band (10–899) and the
  holdout band (901–999) by range arithmetic.
- Ids: `CDEV-NNN`; origin `template_composition_dev`; split
  `dev`; scenario groups `compdev:<shape>:v<n>`; seed 9817
  (v98 used 9801/9802).

## How disjointness is established

- **vs the train split (programmatic):** the builder dedupes
  every dev prompt against every prompt in
  `corpus/train_v98_additions.jsonl` and
  `corpus/dev_v98_additions.jsonl` (and every other corpus
  split), and the independent verifier re-checks prompt
  disjointness plus parameter disjointness (interface names and
  VLAN ids extracted from the train/dev splits' stored
  instances must not intersect this set's reservation).
- **vs the sealed holdout (by construction, holdout never
  read):** `corpus/holdout_v98.jsonl` is not opened by the
  builder, the verifier, or the baseline scorer. Disjointness
  follows from the documented holdout reservation
  (CORPUS_V98_PLAN.md §3; gen_corpus_v98.py constants):
  holdout targets are 1/0/23 and 1/0/24 only, its bystanders
  1/0/27/28, and every VLAN id it uses is in 901–999. This
  set's interfaces and VLAN band intersect none of those, and
  every prompt embeds its target interface name and band VLAN
  ids in the state JSON — so no dev prompt can equal a holdout
  prompt, and no dev case shares a target interface or VLAN id
  with a holdout case.

## Gold standard

Gold after-states are produced by the project's deterministic
applier (the v98 generator's applier conventions), never
hand-written; a record ships only if (1) the flattened leaf
diff S→S′ equals exactly the intended diff derived from the
edit set (preservation), and (2) S and S′ both validate
`valid` with yangson 1.7.9 against the scoped library,
unmodified. The independent verifier
(`verify_composition_dev.py`, fresh code) re-derives all of it.

## Role in the experiment

Pinned retention set for EXPERIMENT_PLAN.md: both matched arms
(and the two existing checkpoints, as baselines) are scored on
resulting state + preservation (the FOLLOWUP_ANALYSIS
Workstream-1 semantic method). It is a development set — used
freely for arm comparison — and is *not* an endpoint: the
sealed holdout remains the endpoint, read once, after adoption
criteria are met on dev.
