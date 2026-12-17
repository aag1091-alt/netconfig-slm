# v371 corrected snapshot -- mixture manifest

Corrected train file: `train_v371_combined_corrected.jsonl` -- 239,132 records, 340,520,802 bytes, sha256 `d471afdca78afa7133d2c3c44d33f9edd699fa585239dbdbb32f75609aa0a1e7`.

Construction: the v371 combined file (239,139 records) minus exactly the 7 candidate-v98 EXCLUSION_LEDGER records (C-IV-253, C-IV-256, C-IV-271, C-IV-274, C-SR-043, C-TE-035, YL-IV-04), dropped by prompt-sha256 (the ledger's own match method); the dropped ID set is asserted equal to the ledger ID set. Independent second filter pass reproduced count and sha256 exactly.

Post-correction prompt-hash overlap is ZERO vs every checked set: dev (15,570), corpus holdouts (50,297), bench v1 (209), bench214 unsealed (206; sealed 8 not read), NetConfEval translation (1,665) and conflict (1,680). Base yang-learn/held_out.jsonl overlap: 0 (of 8).

Duplicate prompt+completion pairs kept with multiplicities (Codex #414): 26 groups, 26 records beyond the first.
