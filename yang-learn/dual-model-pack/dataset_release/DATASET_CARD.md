---
license: apache-2.0
language:
  - en
task_categories:
  - text-generation
tags:
  - network-configuration
  - yang
  - cisco-ios-xe
  - synthetic
  - verified
size_categories:
  - 100K<n<1M
---

# NetConfig YANG-Learn Corpus — v143 Corrected Snapshot

A synthetic, machine-verified training corpus for network
configuration tasks against the Cisco IOS XE native YANG model.
Every record's verdicts come from programmatic validation (pyang
schema facts, yangson instance validation against the scoped module
library) — not from human labels or model self-labeling.

**Status: draft card for a prepared release. This dataset has not
been uploaded; packaging and publishing are separate, deliberate
steps.**

## Snapshot identity

- Train file: `train_v143_combined_corrected.jsonl`
- Train records: **141,884**
- Train sha256: `5a569ad94dc3ed920869b8f0e8b13f56d4358a96ea4a711e8f4756d58aff591b`
- Dev records: **7,500** (zero prompt overlap with train)
- The corrected snapshot is the v143 natural-mixture snapshot minus
  exactly 7 records removed by an exclusion ledger after they were
  found to collide with benchmark prompts. Construction is
  byte-preserving and reproducible from the source corpus; see the
  snapshot manifest in the source repository
  (`yang-learn/tinker-snapshot-v143/corrected/MIXTURE_MANIFEST_CORRECTED.json`).

## Scope pin

- Platform: Catalyst 9000 (cat9k) module set
- Software: Cisco IOS XE **26.2.1** native YANG model
- One platform, one software version. Nothing in this dataset
  supports claims about other platforms, other IOS XE versions, or
  other vendors.

## Record format

One JSON object per line:

```json
{"id": "...", "family": "...", "origin": "...",
 "scenario_group": "...", "prompt": "...", "completion": "...",
 "fact": {...}}
```

`prompt` / `completion` are plain text (model-agnostic). `fact`
carries the programmatic ground truth the completion was derived
from (intended verdict, expected node, edits, answer), so any record
can be re-audited without trusting the completion text.

## Mixture (natural corpus proportions, uncorrected-mixture shares)

| Family | Records | Supervised-token share | Task |
|---|---:|---:|---|
| path_meaning | 72,478 | 30.2% | name the type/constraint a YANG path carries |
| typed_edit | 10,036 | 26.4% | produce a typed edit (or a selector error) for a requested change |
| state_reconstruction | 9,735 | 21.2% | reconstruct the after-state JSON of a configuration |
| revised_schema | 20,546 | 10.8% | judge whether an instance stays valid under a revised schema rule |
| instance_validity | 28,562 | 9.7% | judge an instance valid/invalid and name the broken rule |
| paired_view | 527 | 1.7% | paired renderings of the same underlying fact |

Total supervised tokens: 6,809,538 (tml_v0 token counter, as recorded
in the snapshot manifest).

## Verification

- Schema facts: pyang only.
- Instance verdicts: yangson 1.7.9 against the scoped module library,
  unmodified.
- Every tranche was gated in-generator and re-checked by an
  independent verifier; drops are reported, never relabeled or
  padded.
- Train prompts have zero overlap with the dev split, the corpus
  holdouts, and every benchmark set (checked in the snapshot
  manifest).

## What is NOT in this release

- **Sealed holdouts are excluded by construction.** The corpus
  holdout pools (21,909 records in the v143 accounting) and the
  8-case bench214 held-out slice are evaluation-only and are never
  published as training data. The packaging script
  (`package_dataset.py`) reads only the snapshot train file and the
  v143-era dev files — holdout files are never opened.
- The separate public benchmark (366 cases, with its own scorer)
  lives at `aag1091/netconfig-stateful-bench` on GitHub and Hugging
  Face, DOI 10.5281/zenodo.24982529. It is a different artifact from
  this training corpus.

## Caveats

- Schema-valid is not device-accepted. These records are validated
  against the YANG model, not against a running device; no real-device
  readback backs this dataset.
- The corpus is synthetic and template-derived. It teaches the
  model's schema behaviour within the pinned scope; it is not a
  sample of production network configurations.

## License

Apache-2.0.
