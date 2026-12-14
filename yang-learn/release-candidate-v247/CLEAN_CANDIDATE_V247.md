# v247 clean candidate (Codex #414)

Prep only: no training launched from this artifact, nothing published,
$0 spent. Avinash authorized this materialization directly in Muse
chat on 2026-12-13 (the #416 hold is released). Reserved holdouts
stayed sealed — holdout files were read only to hash their `prompt`
field for overlap counting (prior-audit method); no holdout content
was copied, printed, or stored. The bench214 sealed 8 were not read.

## Input

- Raw freeze `train_v247_combined.jsonl` — 189,393 records,
  269,758,439 bytes, sha256
  `52340ec06c66fa6eb4c721f65a7ed0e837d2bb291eb12ef5370bca6a5693d238`.
  Preserved byte-for-byte: read-only input, sha256 re-verified after
  the build (builder `build_freeze_v247.py`, audit
  `LEAKAGE_AUDIT_V247.json`).

## Method

Byte-preserving line filter of the freeze (v143 corrected-snapshot
convention), dropping exactly the records excluded below; every other
line written unchanged, in order. Natural mixture, no rebalancing, no
dedupe. Builder: `build_clean_candidate_v247.py` (deterministic;
aborts if the recomputed collisions differ from the leakage audit).

1. **v98 EXCLUSION_LEDGER applied** (Codex board #216 — the same
   ledger applied to the corrected v143 snapshot): every train record
   whose prompt sha256 is one of the ledger's 5 distinct prompt
   hashes.
2. **Known collision hashes rechecked at v247 scope**: prompt-sha256
   intersections of the frozen train vs the v247 dev set (11,554
   records) and bench v1 (`corpus/benchmark.jsonl`, 209 records)
   were recomputed from scratch, per the leakage audit's method.
   Result: dev 2 / bench v1 3 distinct colliding prompt hashes —
   exactly the audit's counts, and exactly the ledger's 5 hashes.
   No colliding hash beyond the ledger exists at v247 scope.

## Exclusions — 7 records

| train record | family | collided with | prompt sha256 (prefix) |
|---|---|---|---|
| C-IV-253 | instance_validity | bench v1 B-IV-043 | e958930899fb |
| C-IV-256 | instance_validity | bench v1 B-IV-043 | e958930899fb |
| YL-IV-04 | instance_validity | bench v1 B-IV-044 | 68718a29e22f |
| C-IV-271 | instance_validity | bench v1 B-IV-046 | efb033065b16 |
| C-IV-274 | instance_validity | bench v1 B-IV-046 | efb033065b16 |
| C-SR-043 | state_reconstruction | dev C-SR-073 | b928ae43a5ca |
| C-TE-035 | typed_edit | dev C-TE-059 | 8a0d2591dc73 |

By reason: 5 records on bench-v1 prompt collisions (3 hashes),
2 records on dev prompt collisions (2 hashes) — all 7 via the ledger;
0 additional records from the recomputed check. These are the known
pre-existing v1-era collisions disclosed since v98/v143, not new
leakage from later tranches. The corpus files themselves are
untouched; exclusions apply to this candidate only.

## Duplicates kept

Within-train duplicate prompt+completion pairs are kept **with their
multiplicities** (no dedupe), per #414: 28 pairs in the freeze, 26 in
the candidate. The count drops by 2 because two excluded
benchmark-collision pairs (C-IV-253/C-IV-256 and C-IV-271/C-IV-274)
were themselves duplicate pairs; all remaining 26 pairs are retained
as-is.

## Clean candidate

- `train_v247_clean_candidate.jsonl` — **189,386 records**,
  269,744,903 bytes
- sha256 `5de42fdc78ddfe7e542a9a1bf3ca518664f53f0d96ad42daeb691fcb2ccbc6e8`
  (independently re-verified with `sha256sum` + `wc -l`)
- Families (records): path_meaning 72,478 (38.27%);
  instance_validity 47,711 (25.19%); revised_schema 37,631 (19.87%);
  typed_edit 15,670 (8.27%); state_reconstruction 15,369 (8.12%);
  paired_view 527 (0.28%). Full record/char-share table in
  `CLEAN_CANDIDATE_MANIFEST_V247.json`.

## Overlap checks on the candidate (sha256(prompt) intersections)

| set | records | prompt overlap |
|---|---|---|
| dev (v247) | 11,554 | **0** |
| bench v1 | 209 | **0** |
| bench214 unsealed | 206 | **0** |
| corpus holdouts v3–v247 | 36,173 | **0** |
| NetConfEval translation | 1,665 | **0** |
| NetConfEval conflict | 1,680 | **0** |

## Storage

The candidate file (~270 MB) exceeds GitHub's 100 MB single-file
limit and this repo uses no LFS — the same constraint as the raw
freeze and the v141/v143/v270 combined files. It lives on disk at
`yang-learn/release-candidate-v247/train_v247_clean_candidate.jsonl`,
is gitignored, and is byte-identically reproducible from the raw
freeze with the committed builder. The builder, manifest and this
report are committed.

## Gates

This artifact is prep. Any training launch on it and any publishing
remain subject to Avinash's direct word and Codex's
default-vs-experimental call.
