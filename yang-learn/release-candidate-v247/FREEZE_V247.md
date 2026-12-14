# v247 release-candidate freeze (Codex #408 prep, continued per #410)

Prep only: no training launched, nothing published to Hugging Face,
$0 spent. Reserved holdouts stayed sealed — holdout files were read
only to hash their `prompt` field for overlap counting (prior-audit
method); no holdout content was copied, printed, or stored. The
bench214 sealed 8 were not read. Corpus generation had already moved
past v247 (v250 holdout generation was running during this freeze);
the freeze is read-only w.r.t. corpus files and pins v<=247 only.

## Frozen artifact

- `train_v247_combined.jsonl` — 189,393 records, 269,758,439 bytes
- sha256 `52340ec06c66fa6eb4c721f65a7ed0e837d2bb291eb12ef5370bca6a5693d238`
  (independently re-verified with `sha256sum` + `wc -l`)
- Method: byte-preserving concatenation of `corpus/train.jsonl` +
  `corpus/train_v*_additions.jsonl` (version <= 247, version order),
  the v143 snapshot convention. No dedupe, no exclusion, no
  rebalancing. Per-source-file records/bytes/sha256 in
  `FREEZE_MANIFEST_V247.json`; builder `build_freeze_v247.py`
  (deterministic, aborts if totals differ from finalized accounting).
- Corpus accounting matches finalized v247 exactly:
  train 189,393 / dev 11,554 / holdouts 36,173;
  coverage 75,189 raw / 39,775 normalized (97.6% of 77,026 goal).

## Blend spec

Natural mixture, no engineered rebalance (v143 precedent: engineered
mix destroyed breadth). Families (records): path_meaning 72,478;
instance_validity 47,716; revised_schema 37,631; typed_edit 15,671;
state_reconstruction 15,370; paired_view 527. Char-share table in the
manifest; tokenizer token-share not computed (Qwen tokenizer file
absent on this VM, per `corpus/manifest_v247_addendum.json`).

## Leakage audit (`LEAKAGE_AUDIT_V247.json`)

sha256(prompt) set intersection vs frozen train:

| set | records | prompt overlap |
|---|---|---|
| dev (v247) | 11,554 | **2** |
| corpus holdouts v3–v247 | 36,173 | **0** |
| bench v1 | 209 | **3** |
| bench214 unsealed | 206 | **0** |
| NetConfEval translation | 1,665 | **0** |
| NetConfEval conflict | 1,680 | **0** |

The dev-2 / bench-v1-3 collisions are the known pre-existing v1-era
prompt collisions already disclosed for v98/v143 (identical in the
published v71 set) — not new leakage from later tranches. Holdouts,
bench214 and NetConfEval are clean at zero.

Within-train: 189,360 unique prompt hashes; 28 duplicate
prompt+completion pairs; 0 duplicate ids. Reported, not repaired —
any exclusion decision is Codex/Avinash's, as with the v98 ledger.

## Still open before any training launch

- Codex default-vs-experimental / exclusion call on the 28 dup pairs
  and the known dev/bench collisions (freeze itself takes no side).
- Token-share table if a tokenizer is restored.
- Training launch and any publishing await Avinash's direct word.
