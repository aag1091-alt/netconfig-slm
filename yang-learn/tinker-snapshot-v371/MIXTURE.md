# v371 frozen corpus -- natural mixture manifest

Combined train file: `train_v371_combined.jsonl` -- 239,139 records, 340,534,338 bytes, sha256 `3afc926865bf268fb361c379dd3556425c37143420cb0d8c4fe22061c9d777b2`.

Construction: byte-preserving concatenation of the v247 release-candidate freeze (189,393 records, sha256 asserted) + every `train_v248..v371_additions.jsonl` in version order (49,746 records). No dedupe, no exclusions (the EXCLUSION_LEDGER is applied in `corrected/`), no rebalancing. Built by `build_snapshot_data.py`; full per-file inventory and hashes in `MIXTURE_MANIFEST.json`.

## Sanity checks

- Duplicate prompt+completion pairs: 28 groups, 28 records beyond the first (kept with multiplicities per Codex #414).
- Prompt-hash overlap vs dev (15,570): 2 (C-SR-043, C-TE-035).
- Prompt-hash overlap vs corpus holdouts (50,297): 0.
- Prompt-hash overlap vs yang-learn/held_out.jsonl (8): 0.
- Prompt-hash overlap vs bench v1 (209): 3 (C-IV-253, C-IV-256, C-IV-271, C-IV-274, YL-IV-04).
- Prompt-hash overlap vs bench214 unsealed (206; sealed 8 not read): 0.
- Prompt-hash overlap vs NetConfEval (translation 1,665, conflict 1,680): 0 / 0.

The Run 3 training run trains on the corrected derivative in `corrected/` (EXCLUSION_LEDGER applied), exactly as the v143/v270 runs trained on their corrected snapshots.
